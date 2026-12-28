"""Exclusive publication for the reading desk and dialogue replay."""

from contextlib import contextmanager
import os
from secrets import token_hex


def _same_file(path, created):
    try:
        return os.path.samestat(created, path.lstat())
    except FileNotFoundError:
        return False


@contextmanager
def _finish(action, label):
    """Preserve an earlier write error if closing or cleanup also fails."""
    failure = None
    try:
        yield
    except (OSError, ValueError) as error:
        failure = error
        raise
    finally:
        try:
            action()
        except (OSError, ValueError) as error:
            if failure is None:
                raise
            raise OSError(f"{failure} ({label} failed: {error})") from error


def publish_new(path, page):
    """Publish complete UTF-8 HTML without replacing an existing destination."""
    target = path.absolute()
    stage = target.parent / f".casaubon-{token_hex(16)}.tmp"
    stream = stage.open("x", encoding="utf-8", newline="\n")
    created = None

    def cleanup():
        # Never remove the destination or recurse into a staging directory.
        if created is not None and _same_file(stage, created):
            stage.unlink()

    with _finish(cleanup, "cleanup"):
        with _finish(stream.close, "close"):
            created = os.fstat(stream.fileno())
            written = stream.write(page)
            if written != len(page):
                raise OSError(f"short write ({written} of {len(page)} characters)")
        if not _same_file(stage, created):
            raise OSError("temporary file changed before publication")
        os.link(stage, target)
