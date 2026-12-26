"""Shared markdown link helpers (standard library only)."""
import re
from pathlib import Path
from urllib.parse import unquote

_FENCE = re.compile(r"^\s*(```|~~~)")
_INLINE_CODE = re.compile(r"`[^`\n]*`")
_LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
_EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
_HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)(?:\s+#+\s*)?$")
_MD_LINK = re.compile(r"!?\[([^\]]*)\]\([^)]*\)")
_HTML_TAG = re.compile(r"<[^>]+>")
_HTML_ID = re.compile(r"""<[^>]+?\b(?:id|name)=["']([^"']+)["']""", re.I)


def relative_links(text):
    """Yield (line_number, target) for each relative link, fragment or image, skipping code."""
    in_fence = False
    for n, line in enumerate(text.splitlines(), 1):
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in _LINK.finditer(_INLINE_CODE.sub("", line)):
            target = m.group(1)
            if _EXTERNAL.match(target):
                continue
            yield n, target


def resolve(source, target):
    """Resolve a link target (fragment and query dropped) against the linking file."""
    path = re.split(r"[#?]", target, maxsplit=1)[0]
    return (Path(source).parent / path).resolve() if path else Path(source).resolve()


def _heading_slug(heading):
    text = _HTML_TAG.sub("", _MD_LINK.sub(r"\1", heading)).replace("`", "").strip().lower()
    return re.sub(r"[^\w\s-]", "", text).replace(" ", "-")


def heading_anchors(text):
    """Return lowercased GitHub-style heading slugs and explicit HTML id/name anchors in `text`."""
    heading_seen, html_ids = set(), set()
    in_fence = False
    for line in text.splitlines():
        if _FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in _HTML_ID.finditer(_INLINE_CODE.sub("", line)):
            html_ids.add(m.group(1).lower())
        m = _HEADING.match(line)
        if not m:
            continue
        base = _heading_slug(m.group(1))
        if not base:
            continue
        candidate, suffix = base, 1
        while candidate in heading_seen:
            candidate = f"{base}-{suffix}"
            suffix += 1
        heading_seen.add(candidate)
    return heading_seen | html_ids


def broken_links(source):
    """Return [(line, target)] for relative links in `source` whose file or markdown #fragment does not resolve."""
    source_path = Path(source).resolve()
    text = source_path.read_text(encoding="utf-8")
    anchor_cache = {}
    broken = []
    for n, target in relative_links(text):
        dest = resolve(source_path, target)
        if not dest.exists():
            broken.append((n, target))
            continue
        _, sep, fragment = target.partition("#")
        if sep and fragment and dest.is_file() and dest.suffix.lower() == ".md":
            if dest not in anchor_cache:
                dest_text = text if dest == source_path else dest.read_text(encoding="utf-8")
                anchor_cache[dest] = heading_anchors(dest_text)
            if unquote(fragment).lower() not in anchor_cache[dest]:
                broken.append((n, target))
    return broken
