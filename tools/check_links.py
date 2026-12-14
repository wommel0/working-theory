"""Check that relative Markdown links, images and their #anchors resolve.

Covers every Markdown file in the repository outside hidden folders: inline links
and images, reference definitions and references to undefined labels. A target
must stay inside the repository, match the file name's case exactly (GitHub is
case-sensitive) and, in a git checkout, not be gitignored. Anchors follow GitHub's
heading slugs (ATX and setext), including the -1, -2 suffixes for repeated
headings. External links (with a scheme) and links inside code or frontmatter are
not checked.

Usage:
    python3 -I tools/check_links.py
"""

import os
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python3 -I leaves the script folder off sys.path
from mdlinks import inside, is_relative, line_of, links, mask_code, resolve, split_target  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ATX = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$")
SETEXT = re.compile(r"^ {0,3}(?:=+|-+)[ \t]*$")
NOT_PARAGRAPH = re.compile(r"^ {0,3}(?:#|>|[-*+][ \t]|\d{1,9}[.)][ \t]|\||<)")


def markdown_files():
    return sorted(
        p for p in ROOT.rglob("*.md")
        if not any(part.startswith(".") for part in p.relative_to(ROOT).parts[:-1])
    )


def slug(heading):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip().lower())
    text = re.sub(r"<[^>]+>", "", text)
    return "".join("-" if ch == " " else ch for ch in text if ch.isalnum() or ch in "-_ ")


def headings(original, masked):
    lines, plain = original.split("\n"), masked.split("\n")
    for i, line in enumerate(plain):
        if ATX.match(line):
            yield ATX.match(lines[i])[1]
        elif i and line.strip() and SETEXT.match(lines[i]) and plain[i - 1].strip() and not NOT_PARAGRAPH.match(lines[i - 1]) \
                and not SETEXT.match(lines[i - 1]) and len(lines[i - 1]) - len(lines[i - 1].lstrip()) < 4:
            yield lines[i - 1]


@lru_cache(maxsize=None)
def anchors(path):
    text = path.read_text(encoding="utf-8")
    masked = mask_code(text)
    seen, found = {}, set()
    for heading in headings(text, masked):
        base = slug(heading)
        count = seen.get(base, -1) + 1
        seen[base] = count
        found.add(base if count == 0 else f"{base}-{count}")
    found.update(re.findall(r'<a\s+(?:name|id)="([^"]+)"', masked))
    return found


def case_mismatch(path):
    """Return the first path component whose case differs from the directory listing."""
    current = ROOT
    for part in Path(path).relative_to(ROOT).parts:
        if part not in os.listdir(current):
            return part
        current = current / part
    return None


def problems(path, checked):
    text = path.read_text(encoding="utf-8")
    for start, end, kind, _, target in links(text):
        where = f"{path.relative_to(ROOT)}:{line_of(text, start)}"
        if target is None:
            yield f"{where}: undefined reference {text[start:end]}"
        if kind == "reference" or not is_relative(target):
            continue  # a reference's target is checked at its definition
        resolved = resolve(path, target)
        anchor = split_target(target)[1]
        if not inside(resolved, ROOT):
            yield f"{where}: {target} points outside the repository"
            continue
        if not os.path.exists(resolved):
            yield f"{where}: missing file {target}"
            continue
        wrong = case_mismatch(resolved)
        if wrong:
            yield f"{where}: {target} differs in case from the file name on disk ({wrong})"
            continue
        checked.setdefault(resolved, where)
        resolved = Path(resolved)
        if resolved.is_dir():
            resolved = resolved / "README.md"
        if anchor and kind != "image" and resolved.suffix == ".md" and resolved.is_file() and anchor not in anchors(resolved):
            yield f"{where}: missing anchor {target}"


def ignored(checked):
    """Targets git ignores (they won't exist in a clone); empty outside a git checkout."""
    try:
        result = subprocess.run(
            ["git", "-C", str(ROOT), "check-ignore", "--stdin", "-z"],
            input="\0".join(checked), capture_output=True, text=True,
        )
    except OSError:
        return []
    if result.returncode not in (0, 1):
        return []
    return [f"{checked[p]}: {Path(p).relative_to(ROOT)} is ignored by git" for p in result.stdout.split("\0") if p in checked]


def main():
    checked = {}
    issues = [issue for path in markdown_files() for issue in problems(path, checked)]
    issues += ignored(checked)
    if issues:
        print("Broken relative links:")
        for issue in issues:
            print(f"  {issue}")
        sys.exit(1)
    print("Relative links, images and anchors resolve.")


if __name__ == "__main__":
    main()
