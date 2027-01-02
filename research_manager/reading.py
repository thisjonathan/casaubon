"""Where a visitor following a local Markdown link starts reading."""

import posixpath
import re
from collections import defaultdict
from urllib.parse import unquote

from . import evidence


def pages(tree, oid):
    """Read tracked Markdown from the pinned checkout before the worker starts."""
    return {
        name: evidence.safe_read(tree, name).decode()
        for name in evidence.tracked(tree, oid)
        if name.lower().endswith((".md", ".markdown", ".mdown"))
    }


def _prose(text):
    """Keep line numbers but skip the repository's fenced examples and displays."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if line.strip() == fence:
                fence = None
        elif match := re.match(r"^ *(`{3,}|~{3,}|\$\$)", line):
            if match[1] != "$$" or line.strip() == "$$" or not line.rstrip().endswith("$$"):
                fence = match[1]
        else:
            yield number, line


def _anchors(text):
    """Locate ordinary ATX headings and the explicit aliases in the studies."""
    lines = {}
    for number, line in _prose(text):
        for alias in re.findall(r"""<a\s+(?:id|name)=["']([^"']+)["']""", line):
            lines[alias] = number
        title = re.match(r"^#{1,6} +(.+)", line)
        if title:
            words = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title[1].strip())
            stem = re.sub(r"[^\w -]", "", words.lower()).replace(" ", "-")
            slug = stem
            count = 0
            while slug in lines:
                count += 1
                slug = f"{stem}-{count}"
            lines[slug] = number
    return lines


def incoming(pages):
    """Index inline links, including same-page jumps. Never follow a URL."""
    routes = {path: defaultdict(set) for path in pages}
    for source, body in pages.items():
        for _, line in _prose(body):
            for href in re.findall(r"\]\(([^)\n]+)\)", line):
                target, _, fragment = href.partition("#")
                path = posixpath.normpath(posixpath.join(
                    posixpath.dirname(source), unquote(target)
                )) if target else source
                if path in routes:
                    routes[path][unquote(fragment)].add(source)
    return routes


def destinations(text, routes):
    """Give the critic locations, without the linking prose or author’s rationale."""
    anchors = _anchors(text)
    result = []
    for fragment in sorted(routes):
        if not fragment:
            continue  # The opening is always part of a first reading.
        span = re.fullmatch(r"L([1-9]\d*)(?:-L[1-9]\d*)?", fragment)
        number = int(span[1]) if span else anchors.get(fragment)
        # An unfamiliar anchor still deserves inspection. Never silently drop it.
        result.append({"fragment": fragment, "line": number})
    return result
