"""Regenerate the two proof modules or check them for drift."""
import argparse
from contextlib import contextmanager
import os
from pathlib import Path
import shutil
import stat
import tempfile

from . import catalog
from .registry import AGDA
from .certify import kernel, sessions
from .dialogue import examples, validate


@contextmanager
def _staging():
    # Keep the original diagnostic visible even if the filesystem becomes
    # read-only during publication and also prevents removal of the stage.
    directory = Path(tempfile.mkdtemp(dir=AGDA, prefix=".make-cases-"))
    failure = None
    try:
        yield directory
    except (OSError, KeyboardInterrupt) as error:
        failure = error
        raise
    finally:
        try:
            shutil.rmtree(directory)
        except OSError as cleanup:
            message = f"Staging cleanup failed at {directory}"
            if isinstance(failure, KeyboardInterrupt):
                # Keep the rollback diagnostic when cleanup also fails.
                if failure.__cause__ is not None:
                    cleanup.__cause__ = failure.__cause__
                diagnostic = OSError(message)
                diagnostic.__cause__ = cleanup
                raise failure from diagnostic
            prefix = f"{failure}. " if failure is not None else ""
            raise OSError(f"{prefix}{message}: {cleanup}") from cleanup


def _prepare(path, data, mode):
    if path.write_bytes(data) != len(data):
        raise OSError(f"short write to {path}")
    if mode is not None:
        path.chmod(mode)


def _publish(files, modes):
    changes = {}
    for path, text in files.items():
        old = path.read_bytes() if modes[path] is not None else None
        new = text.encode("utf-8")
        if old != new:
            changes[path] = (old, new)
    if not changes:
        return

    with _staging() as stage:
        for path, (_, new) in changes.items():
            _prepare(stage / path.name, new, modes[path])

        # Only the first of two replacements can need undoing.
        first = next(iter(changes))
        original = changes[first][0]
        backup = stage / "original"
        if len(changes) == 2 and original is not None:
            _prepare(backup, original, modes[first])

        def restore_first():
            if original is None:
                first.unlink()
            else:
                os.replace(backup, first)

        try:
            for path in changes:
                os.replace(stage / path.name, path)
        except KeyboardInterrupt as interrupt:
            # A rename can succeed before Python observes its return. Only
            # undo the first when its staged source is gone and the second remains.
            if len(changes) == 2:
                second = next(reversed(changes))
                try:
                    if not (stage / first.name).exists() and (stage / second.name).exists():
                        restore_first()
                except OSError as recovery:
                    diagnostic = OSError(
                        f"Could not restore {first.name} after interruption. "
                        f"The {first.name} and {second.name} pair may be inconsistent"
                    )
                    diagnostic.__cause__ = recovery
                    raise interrupt from diagnostic
            raise
        except OSError as error:
            message = f"Could not replace {path.name}: {error}"
            if path != first:
                try:
                    restore_first()
                except OSError as recovery:
                    raise OSError(
                        f"{message}. Could not restore {first.name}: {recovery}. "
                        "The pair may be inconsistent"
                    ) from recovery
            raise OSError(message) from error


def _first_differing_line(actual: bytes, expected: bytes) -> int:
    """Count LF bytes in the common prefix, including when one file ends early."""
    offset = next((i for i, (a, b) in enumerate(zip(actual, expected)) if a != b),
                  min(len(actual), len(expected)))
    return 1 + expected.count(b"\n", 0, offset)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    validate()
    catalog.load()
    cases = examples()
    files = {AGDA / "Councils.agda": kernel(), AGDA / "Sessions.agda": sessions(cases)}
    modes = {}
    for path in files:
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            modes[path] = None
            continue
        if stat.S_ISLNK(mode):
            raise OSError(f"Refusing symlink destination: {path}")
        if not stat.S_ISREG(mode):
            raise OSError(f"Expected a regular file: {path}")
        modes[path] = stat.S_IMODE(mode)
    if args.check:
        for path, text in files.items():
            actual = path.read_bytes()
            expected = text.encode("utf-8")
            if actual != expected:
                line = _first_differing_line(actual, expected)
                raise SystemExit(
                    f"{path.name} is stale at line {line}. Run python3 -m casaubon generate"
                )
    else:
        _publish(files, modes)
    print(f"{len(cases)} judgments from the example dialogues.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error)) from None
