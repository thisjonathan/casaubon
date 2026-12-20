"""Local CLI capability gate. Never load a project's Codex configuration."""

import os
import re
import shutil
import subprocess
from pathlib import Path

from .store import PACKAGE, Conflict, encode, git, sha

FLAGS = (
    "--sandbox",
    "read-only",
    "workspace-write",
    "--output-schema",
    "--output-last-message",
    "--json",
    "--ignore-user-config",
    "--ignore-rules",
    "--strict-config",
    "--ephemeral",
)
DISABLE = (
    "apps",
    "plugins",
    "hooks",
    "multi_agent",
    "multi_agent_v2",
    "in_app_browser",
    "skill_mcp_dependency_install",
    "standalone_web_search",
)


def probe(*argv):
    try:
        result = subprocess.run(
            argv, timeout=8, capture_output=True, text=True, stdin=subprocess.DEVNULL, check=False
        )
        if not result.returncode:
            return result.stdout + result.stderr
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ""


def capabilities():
    cli = shutil.which("codex")
    version = re.search(r"codex-cli [\d.]+", probe("codex", "--version"))
    text = probe("codex", "exec", "--help")
    missing = [k for k in FLAGS if k not in text]
    if "--permission-profile" not in probe("codex", "sandbox", "--help"):
        missing.append("--permission-profile")
    return {
        "executable": cli,
        "version": version[0] if version else None,
        "missing_flags": missing,
        "auth": bool(probe("codex", "login", "status")),
    }


def preflight(s, c):
    cap = capabilities()
    if not cap["version"] or cap["missing_flags"] or not cap["auth"]:
        raise Conflict("Codex version, isolation flags or login unavailable. Run doctor.")
    if any(
        Path(p).exists()
        for p in (
            "/etc/codex/requirements.toml",
            "/etc/codex/managed_config.toml",
            "/Library/Managed Preferences/com.openai.codex.plist",
        )
    ):
        raise Conflict("managed Codex policy requires separate isolation review")
    if any(var in os.environ for var in ("CODEX_REMOTE", "CODEX_PROFILE", "CODEX_SANDBOX")):
        raise Conflict("cannot attest remote, profile or nested sandbox overrides")
    if git(s.root, "ls-tree", c["base_oid"], "--", ".codex", ".agents"):
        raise Conflict("project agent configuration requires isolation review")
    return dict(worker="codex", **cap, binary_hash=sha(Path(cap["executable"]).read_bytes()))


def sandbox_settings(tree, scratch, *, implement=False, artifacts=False, browser=False):
    """Reopen just this attempt inside otherwise inaccessible manager state."""
    state = tree.parent.parent
    if (
        tree.parent != state / "trees"
        or scratch != state / "scratch" / tree.name
        or tree.resolve() != tree
        or scratch.resolve() != scratch
        or not scratch.is_dir()
        or any(ch in str(state) for ch in "*?[]{}")
    ):
        raise Conflict("invalid sandbox paths")
    access = {
        ":root": "read",
        str(state): "deny",
        str(tree): "write" if implement else "read",
        str(scratch): "write",
    }
    if implement:
        for path in (".git", ".agents", ".codex", ".aws"):
            access[str(tree / path)] = "read"
    elif artifacts:
        access[str(tree / ".rmgr-scratch")] = "write"
    if browser:
        access[str(state / "evidence" / tree.name / "browser")] = "read"
    # One inline TOML table preserves literal path keys, including dots and spaces.
    fs = ", ".join(f"{encode(k)}={encode(v)}" for k, v in access.items())
    return [
        'default_permissions="rmgr"',
        "permissions.rmgr.network.enabled=false",
        "permissions.rmgr.filesystem={" + fs + "}",
        *(
            f"shell_environment_policy.set.{var}={encode(str(scratch))}"
            for var in ("RMGR_SCRATCH", "TMPDIR", "TMP", "TEMP")
        ),
    ]


def argv(adapter, tree, purpose, write, output, *, scratch=None, artifacts=False, browser=False):
    cli = adapter["executable"]
    if sha(Path(cli).read_bytes()) != adapter["binary_hash"]:
        raise Conflict("Codex executable changed")
    if any((p / ".codex/config.toml").exists() for p in [tree, *tree.parents] if p != Path.home()):
        raise Conflict("unexpected Codex project configuration")
    args = [
        cli,
        "exec",
        "--strict-config",
        "--ignore-user-config",
        "--ignore-rules",
        "--ephemeral",
    ]
    if scratch is None:
        # Connectivity checks have no scratch or source access for writing.
        args.extend(["--sandbox", "read-only"])
    else:
        if purpose != "work" and (write or artifacts):
            raise Conflict("only authors can write sources or evidence")
        for setting in sandbox_settings(
            tree, scratch, implement=write, artifacts=artifacts, browser=browser
        ):
            args.extend(["-c", setting])
    if purpose == "historian":
        args.extend(["--disable", "shell_tool", "--disable", "unified_exec"])
    for feature in DISABLE:
        args.extend(["--disable", feature])
    for setting in (
        'approval_policy="never"',
        'web_search="disabled"',
        "mcp_servers={}",
        'shell_environment_policy.inherit="core"',
        'shell_environment_policy.set.PYTHONDONTWRITEBYTECODE="1"',
    ):
        args.extend(["-c", setting])
    return args + [
        "--json",
        "--output-schema",
        str(PACKAGE / "schemas" / (purpose + ".json")),
        "--output-last-message",
        str(output),
        "-",
    ]
