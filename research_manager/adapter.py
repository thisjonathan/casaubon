"""Local CLI capability gate. Never load a project's Codex configuration."""

import os
import re
import shutil
import subprocess
from pathlib import Path

from .store import PACKAGE, Conflict, git, sha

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
    return {
        "executable": cli,
        "version": version[0] if version else None,
        "missing_flags": [k for k in FLAGS if k not in text],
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


def argv(adapter, tree, purpose, write, output):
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
        "--sandbox",
        "workspace-write" if write else "read-only",
    ]
    for feature in DISABLE:
        args.extend(["--disable", feature])
    for setting in (
        'approval_policy="never"',
        'web_search="disabled"',
        "mcp_servers={}",
        "sandbox_workspace_write.network_access=false",
        "sandbox_workspace_write.exclude_tmpdir_env_var=true",
        "sandbox_workspace_write.exclude_slash_tmp=true",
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
