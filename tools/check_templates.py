# /// script
# dependencies = ["pyyaml"]
# ///
"""Validate the Markdown resources used by the analysis and installed skills."""

import json
import os
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing. Run this with uv, which installs it: uv run tools/check_templates.py")


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "skills"
CHANGE = PLUGIN / "skills" / "change" / "SKILL.md"
STEPS = CHANGE.parent / "steps"
DOCUMENTS = CHANGE.parent / "templates"
SETTINGS = DOCUMENTS / "theory-settings.md"
GENERATED = {"working.md", "sketchbook.md"}
TEMPLATE_VERSION = re.compile(r"Working Theory document template (\d+\.\d+\.\d+)")
CATALOG_VERSION = re.compile(r"^\*\*Template catalog (\d+\.\d+\.\d+)\*\*", re.MULTILINE)
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
# A skill-relative path in backticks, optionally followed by › "Section" citations.
RESOURCE_PATH = re.compile(r"`(\.\.?/[^\s`\"')]+)`(?:[ \t]*›([^`;\n]*))?")
SECTION = re.compile(r"[\"“]([^\"”\n]+)[\"”]")


def fail(path, message):
    raise SystemExit(f"{path.relative_to(ROOT)}: {message}")


def version(text):
    return tuple(int(n) for n in text.split("."))


def catalog_version(path):
    match = CATALOG_VERSION.search(path.read_text(encoding="utf-8"))
    if not match:
        fail(path, "missing the '**Template catalog X.Y.Z**' line")
    return match[1]


def check_skills():
    available = {p.stem for p in STEPS.glob("*.md")}
    analyze = PLUGIN / "skills" / "analyze" / "SKILL.md"
    analysis = {p.stem for p in (analyze.parent / "steps").glob("*.md")}
    # The routing skills name every step.
    for source, available in ((CHANGE, available), (analyze, analysis)):
        listed = set(re.findall(r"\]\([./\w-]*\bsteps/([\w-]+)\.md(?:#[^)]*)?\)", source.read_text(encoding="utf-8")))
        if listed - available:
            fail(source, "missing steps: " + ", ".join(sorted(listed - available)))
        if available - listed:
            fail(source, "unlisted steps: " + ", ".join(sorted(available - listed)))

    for path in sorted((PLUGIN / "skills").glob("*/steps/*.md")):
        if path.read_text(encoding="utf-8").startswith("---"):
            fail(path, "a step has no frontmatter, so that clients don't list it as a separate skill")
    for path in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
        frontmatter = re.match(r"\A---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.DOTALL)
        if not frontmatter:
            fail(path, "missing skill frontmatter")
        meta = yaml.safe_load(frontmatter[1]) or {}
        if meta.get("name") != path.parent.name:
            fail(path, f"frontmatter name {meta.get('name')!r} doesn't match the folder name")
        if not meta.get("description"):
            fail(path, "missing description")
        if len(meta["description"]) > 1024:
            fail(path, "description is longer than the 1024 characters that Agent Skills allow")

    for path in sorted(STEPS.glob("*.md")):
        content = path.read_text(encoding="utf-8")
        line = next((s for s in content.splitlines() if s.startswith("**Document templates:**")), "")
        names = re.findall(r"`([\w-]+\.md)`", line)
        if not names:
            fail(path, "missing document template list")
        for name in names:
            if not (DOCUMENTS / name).is_file():
                fail(path, f"missing document template {name}")


def check_document_versions():
    catalog = DOCUMENTS / "README.md"
    catalog_at = catalog_version(catalog)
    for path in sorted(DOCUMENTS.glob("*.md")):
        if path.name in {"README.md", SETTINGS.name} or path.name in GENERATED:
            continue
        match = TEMPLATE_VERSION.search(path.read_text(encoding="utf-8").split("\n", 1)[0])
        if not match:
            fail(path, "first line lacks the 'Working Theory document template <version>' comment")
        if version(match[1]) > version(catalog_at):
            fail(path, f"document template {match[1]} is newer than the document catalog {catalog_at} in {catalog.relative_to(ROOT)}")


def labels(path):
    """Headings and bold labels of a Markdown file, as skills cite them in › "Section"."""
    text = re.sub(r"^```.*?^```", "", path.read_text(encoding="utf-8"), flags=re.DOTALL | re.MULTILINE)
    found = re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.MULTILINE) + re.findall(r"\*\*([^*\n]+)\*\*", text)
    return {re.sub(r"[*_`]", "", label).strip().rstrip(".:").strip() for label in found}


def check_skill_resources():
    """Every resource and cited section exists. Paths in steps are relative to their SKILL.md too."""
    skills = PLUGIN / "skills"
    for path in sorted([*skills.glob("*/SKILL.md"), *skills.glob("*/steps/*.md")]):
        base = path.parent.parent if path.parent.name == "steps" else path.parent
        text = path.read_text(encoding="utf-8")
        for match in RESOURCE_PATH.finditer(text):
            target = match[1]
            if re.search(r"[<>*?\[\]{}]", target):
                continue  # a placeholder or glob, not a fixed path
            resolved = Path(os.path.normpath(base / target))
            line = text.count("\n", 0, match.start()) + 1
            if (resolved != PLUGIN and PLUGIN not in resolved.parents) or not resolved.exists():
                fail(path, f"line {line}: {target} doesn't resolve to a file or folder in skills/")
            if match[2] and resolved.is_file():
                missing = [s for s in SECTION.findall(match[2]) if s.rstrip(".:") not in labels(resolved)]
                if missing:
                    fail(path, f"line {line}: {target} has no heading or bold label " + ", ".join(f'"{s}"' for s in missing))


def check_document_users():
    """Each document template's "for ..." header names exactly the steps that list it."""
    users = {}
    for path in STEPS.glob("*.md"):
        line = next((s for s in path.read_text(encoding="utf-8").splitlines() if s.startswith("**Document templates:**")), "")
        for name in re.findall(r"`([\w-]+\.md)`", line):
            users.setdefault(name, set()).add(path.stem)
    for path in sorted(DOCUMENTS.glob("*.md")):
        if path.name in {"README.md", SETTINGS.name}:
            continue
        header = path.read_text(encoding="utf-8").split("\n", 1)[0]
        match = re.search(r"· for (.+?) ·", header)
        if not match or "all skills" in match[1]:
            continue
        named = set(re.findall(r"\b(?:(?:proof|sketch)-[a-z-]+|openspec)\b", re.sub(r"\(.*?\)", "", match[1])))
        if named != users.get(path.name, set()):
            fail(path, f"header names {sorted(named)}, but the steps listing it are {sorted(users.get(path.name, set()))}")


def check_settings_template():
    """The skills look for the marker and the on/off line."""
    lines = SETTINGS.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "<!-- theory-settings: v1 -->":
        fail(SETTINGS, "first line must be the theory-settings: v1 marker")
    if "**Skills:** on" not in lines:
        fail(SETTINGS, "missing the '**Skills:** on' line")
    for path in (PLUGIN / "skills").glob("*/SKILL.md"):
        if path.parent.name != "analyze" and "`Skills: off`" not in path.read_text(encoding="utf-8"):
            fail(path, "doesn't say what to do with `Skills: off`")


def check_self_contained():
    """Skills are installed one by one, so they may only read their own folder (analyze also reads change)."""
    skills = PLUGIN / "skills"
    for path in sorted(skills.rglob("*.md")):
        skill = path.relative_to(skills).parts[0]
        allowed = (skills / skill, skills / "change") if skill == "analyze" else (skills / skill,)
        for target in re.findall(r"\]\((\.\.?/[^)#\s]+)", path.read_text(encoding="utf-8")):
            resolved = Path(os.path.normpath(path.parent / target))
            if not any(resolved == a or a in resolved.parents for a in allowed):
                fail(path, f"{target} leaves the skill folder")


def check_plugin_versions():
    plugin_path = PLUGIN / ".claude-plugin" / "plugin.json"
    plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
    if not isinstance(plugin.get("version"), str) or not SEMVER.match(plugin["version"]):
        fail(plugin_path, f"version must be X.Y.Z, found {plugin.get('version')!r}")
    marketplace_path = ROOT / ".claude-plugin" / "marketplace.json"
    marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
    entries = [p for p in marketplace.get("plugins", []) if p.get("name") == plugin.get("name")]
    if len(entries) != 1:
        fail(marketplace_path, f"needs exactly one entry for plugin {plugin.get('name')!r}, found {len(entries)}")
    if entries[0].get("version") != plugin["version"]:
        fail(marketplace_path, f"lists {plugin['name']} {entries[0].get('version')!r}, plugin.json has {plugin['version']}")
    if "license" in plugin and entries[0].get("license", plugin["license"]) != plugin["license"]:
        fail(marketplace_path, f"lists license {entries[0]['license']!r}, plugin.json has {plugin['license']!r}")


def check_permission_manifest():
    script = DOCUMENTS / "ai-check-script.md"
    block = re.search(r"^```yaml\n(.*?)\n```$", script.read_text(encoding="utf-8"), re.MULTILINE | re.DOTALL)
    if not block:
        fail(script, "missing YAML permission manifest")
    try:
        manifest = yaml.safe_load(block[1]) or {}
    except yaml.YAMLError as exc:
        fail(script, f"invalid permission manifest\n{exc}")
    scope = manifest.get("data_scope") or {}
    if not scope.get("writable") or not scope.get("read_only_fixtures"):
        fail(script, "expected writable scope and read-only fixtures")


def check_record_layouts():
    """Keep the supplied examples, PR prompt and source templates in reading order."""
    proof = ROOT / "theory" / "proof"
    working = ["Intent", "Scope", "Current state", "Evidence", "Decision"]
    sketch = ["Question", "Observation", "Decision", "Uncertainty"]
    records = [
        proof / "templates" / "working.md",
        DOCUMENTS / "pr-description.md",
        *sorted((proof / "examples").glob("*.md")),
        *sorted((ROOT / "examples" / "shipping-hub" / "workings").glob("*.md")),
    ]
    for path in records + [ROOT / "theory" / "sketch" / "templates" / "sketchbook.md"]:
        content = path.read_text(encoding="utf-8")
        expected = sketch if path.name == "sketchbook.md" else working
        headings = re.findall(r"^## (.+)$", content, re.MULTILINE)
        if headings != expected:
            fail(path, f"expected {expected}, found {headings}")
        if path.parent.name in {"examples", "workings"}:
            header = content.split("## Intent", 1)[0]
            for field in ("ID", "Status", "Components", "Owner", "Updated"):
                if not re.search(rf"(?:^|· ){field}: [^·\s]", header, re.MULTILINE):
                    fail(path, f"missing {field} in example header")


def main():
    check_skills()
    check_document_versions()
    check_document_users()
    check_settings_template()
    check_self_contained()
    check_skill_resources()
    check_plugin_versions()
    check_permission_manifest()
    check_record_layouts()
    print("Skills and steps, document versions, references and users, settings template,"
          " skill resources and cited sections, plugin versions, permission manifest and record layouts passed.")


if __name__ == "__main__":
    main()
