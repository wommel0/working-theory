"""Markdown link parsing shared by check_links.py and bundle_theory.py.

Finds inline links and images, reference definitions and reference uses outside
code (fenced, indented and inline) and outside YAML frontmatter. Offsets refer to
the original text, so callers can report line numbers or rewrite in place.
"""

import os
import re
from urllib.parse import unquote

SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.IGNORECASE)
FENCE = re.compile(r"^([ \t]*)(`{3,}|~{3,})(.*)$")
LIST_ITEM = re.compile(r"^ {0,3}(?:[-*+]|\d{1,9}[.)])(?:[ \t]|$)")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)((?:(?!\n[ \t]*\n).)+?)(?<!`)\1(?!`)", re.DOTALL)
LABEL = r"((?:[^\[\]\n]|\[[^\[\]\n]*\])*)"
DEST = r"(?:<([^<>\n]*)>|([^\s<>()]+(?:\([^\s()]*\)[^\s<>()]*)*))"
TITLE = r"""(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?"""
INLINE = re.compile(rf"(!?)\[{LABEL}\]\([ \t]*{DEST}{TITLE}[ \t]*\)")
DEFINITION = re.compile(rf"^ {{0,3}}\[([^\[\]\n]+)\]:[ \t]*{DEST}{TITLE}[ \t]*$", re.MULTILINE)
REFERENCE = re.compile(rf"(!?)\[{LABEL}\]\[([^\[\]\n]*)\]")
SHORTCUT = re.compile(rf"(?<![\]\\])(!?)\[{LABEL}\](?![\[(:])")


def _blank(text):
    return re.sub(r"[^\n]", " ", text)


def mask_code(text):
    """Return text with frontmatter and code blanked to spaces; length and newlines are kept."""
    lines = text.split("\n")
    out, fence, after_blank, in_list, indented = [], None, True, False, False
    if lines and lines[0] == "---":
        end = next((i for i in range(1, len(lines)) if lines[i] in ("---", "...")), None)
        if end:
            out, lines = [" " * len(s) for s in lines[: end + 1]], lines[end + 1:]
    for line in lines:
        if fence:
            out.append(" " * len(line))
            close = FENCE.match(line)
            if close and close[2][0] == fence[0] and len(close[2]) >= len(fence) and not close[3].strip():
                fence = None
            continue
        indent = len(line.expandtabs(4)) - len(line.expandtabs(4).lstrip())
        if not line.strip():
            out.append(line)
            after_blank = True
            continue
        opener = FENCE.match(line)
        if opener and (indent < 4 or in_list) and not (opener[2][0] == "`" and "`" in opener[3]):
            fence, indented = opener[2], False
            out.append(" " * len(line))
            after_blank = False
            continue
        if indent >= 4 and (indented or after_blank) and not in_list:
            indented = True
            out.append(" " * len(line))
            continue
        indented = False
        if LIST_ITEM.match(line):
            in_list = True
        elif indent == 0 and after_blank:
            in_list = False
        out.append(line)
        after_blank = False
    return CODE_SPAN.sub(lambda m: _blank(m[0]), "\n".join(out))


def norm(label):
    return " ".join(label.lower().split())


def links(text):
    """Yield (start, end, kind, label, target) for links and images outside code.

    kind is "link", "image", "definition" or "reference"; a reference's target is
    the definition's target, or None if the label isn't defined.
    """
    masked = mask_code(text)
    defined = {}
    for m in DEFINITION.finditer(masked):
        defined.setdefault(norm(m[1]), m[2] if m[2] is not None else m[3])
        yield m.start(), m.end(), "definition", m[1], defined[norm(m[1])]
    taken = []
    for m in INLINE.finditer(masked):
        taken.append((m.start(), m.end()))
        yield m.start(), m.end(), "image" if m[1] else "link", m[2], m[3] if m[3] is not None else m[4]
    for m in REFERENCE.finditer(masked):
        if not any(a <= m.start() < b for a, b in taken):
            taken.append((m.start(), m.end()))
            yield m.start(), m.end(), "reference", m[2], defined.get(norm(m[3] or m[2]))
    for m in SHORTCUT.finditer(masked):
        if norm(m[2]) in defined and not any(a <= m.start() < b for a, b in taken):
            yield m.start(), m.end(), "reference", m[2], defined[norm(m[2])]


def is_relative(target):
    return bool(target) and not SCHEME.match(target)


def split_target(target):
    """Return (decoded path, anchor) of a relative target."""
    path, _, anchor = target.partition("#")
    return unquote(path), unquote(anchor)


def resolve(source, target):
    """Lexically resolve a relative target against the Markdown file that contains it."""
    path = split_target(target)[0]
    return os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(source)), path)) if path else os.path.abspath(source)


def inside(path, root):
    root = os.path.abspath(root)
    return path == root or path.startswith(root + os.sep)


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


def reduce_links(text, keep):
    """Replace links and images whose target fails keep(target) by their text; drop such definitions."""
    edits = []
    for start, end, kind, label, target in links(text):
        if target is None or keep(target):
            continue
        if kind == "definition":
            end += text[end:end + 1] == "\n"
            label = ""
        edits.append((start, end, label))
    for start, end, label in sorted(edits, reverse=True):
        text = text[:start] + label + text[end:]
    return text
