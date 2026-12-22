"""Install a local selection of Working Theory skills in the current project.

Run it from the project root (the folder with .git); --force installs elsewhere.
"""

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TEMPLATES = ROOT / "templates"
DOCS = Path("docs/working-theory")
SETTINGS = DOCS / "theory-settings.md"
SETTINGS_MARKER = "<!-- theory-settings: v1 -->"
TRIAL = "theory-try"
CHANGE = "theory-change"
ANALYZE = "theory-analyze"
STEPS = ROOT / "skills" / "change" / "steps"
STANDALONE = {
    f"theory-{name}": ROOT / "skills" / name / "SKILL.md"
    for name in ("try", "assist", "init", "resume")
}
SOURCES = {name: ROOT / "skills" / name.removeprefix("theory-") / "SKILL.md" for name in (CHANGE, ANALYZE)} | STANDALONE
# Former skills that are now steps of another one.
MOVED = {p.stem: CHANGE for p in STEPS.glob("*.md")}
MOVED.update({f"theory-{p.stem}": ANALYZE for p in (ROOT / "skills/analyze/steps").glob("*.md")})
DESTINATIONS = {"codex": Path(".agents/skills"), "claude": Path(".claude/skills")}


def render(name):
    source = SOURCES[name]
    text = source.read_text(encoding="utf-8")
    if source.parent.name != name:
        text = text.replace(f"name: {source.parent.name}\n", f"name: {name}\n", 1)
    return local_paths(text) if name == ANALYZE else text


def local_paths(text):
    """The analysis reads the concept from its own assets folder once installed."""
    return text.replace("`../../", "`assets/")


def plan(names, destination):
    selected = set(names or [TRIAL])
    files = {}
    if CHANGE in selected:
        settings = (TEMPLATES / SETTINGS.name).read_text(encoding="utf-8")
        files[SETTINGS] = re.sub(
            r"^Installed templates: .*", "See the project skill folders for installed names and versions.",
            settings.replace("Working Theory settings: <project>", "Working Theory settings"), flags=re.MULTILINE,
        )
    for name in sorted(selected):
        text = render(name)
        folder = destination / name
        files[folder / "SKILL.md"] = text
        missing = [s for s in re.findall(r"\]\(\./steps/([\w-]+)\.md\)", text)
                   if not (SOURCES[name].parent / "steps" / f"{s}.md").is_file()]
        if missing:
            raise ValueError(f"{name} needs missing steps: " + ", ".join(sorted(missing)))
        if name != CHANGE:
            if name == "theory-init" and not SOURCES[name].with_name("project-template.md").is_file():
                raise ValueError(f"{name} needs a missing resource: project-template.md")
            for resource in sorted(SOURCES[name].parent.rglob("*.md")):
                if resource.name != "SKILL.md":
                    content = resource.read_text(encoding="utf-8")
                    if name == ANALYZE:
                        content = local_paths(content)
                    files[folder / resource.relative_to(SOURCES[name].parent)] = content
            if name == ANALYZE:
                for group in ("reference", "theory", "templates", "skills/change"):
                    for resource in sorted((ROOT / group).rglob("*.md")):
                        asset = folder / "assets" / resource.relative_to(ROOT)
                        content = resource.read_text(encoding="utf-8")
                        if group in {"templates", "skills/change"}:
                            # Keep adoption assets out of recursive skill discovery.
                            if asset.name == "SKILL.md":
                                asset = asset.with_name("SKILL.template.md")
                            else:
                                content = content.replace("/SKILL.md", "/SKILL.template.md")
                        files[asset] = content
                steps = [content for path, content in files.items() if path.parent == folder / "steps"]
                for path in re.findall(r"`((?:assets/|\./)[^\s`<>]+\.md)`", "\n".join([text, *steps])):
                    if folder / path not in files:
                        raise ValueError(f"{name} needs a missing resource: {path}")
            continue
        for source in sorted(STEPS.glob("*.md")):
            step = source.read_text(encoding="utf-8")
            files[folder / "steps" / source.name] = step
            line = next((s for s in step.splitlines() if s.startswith("**Document templates:**")), None)
            if line is None:
                raise ValueError(f"{source.name} lists no document templates")
            for doc in re.findall(r"`([\w-]+\.md)`", line):
                if doc != "openspec-config.md":  # Opt-in during tailored adoption only.
                    files[DOCS / "templates" / doc] = (TEMPLATES / "docs" / doc).read_text(encoding="utf-8")
    return files


def install(files, preview):
    # Preflight the complete selection before creating any directories.
    pending = {}
    for path, text in files.items():
        for parent in path.parents:
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                raise ValueError(f"Expected a local directory at {parent}")
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"Expected a local file at {path}")
        if not path.exists():
            pending[path] = text
            continue
        current = path.read_text(encoding="utf-8")
        if path == SETTINGS and current.lstrip("\ufeff").partition("\n")[0].strip() == SETTINGS_MARKER:
            print(f"Keep {path} (check existing rules, paths and tool clearance)")
        elif current != text:
            raise ValueError(f"Local file differs at {path}. Compare and merge manually.")
        else:
            print(f"Keep {path}")
    for path, text in pending.items():
        if preview:
            print(f"Would create {path}")
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as file:
            file.write(text)
        print(f"Created {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="Available skills: " + ", ".join(sorted(SOURCES)))
    parser.add_argument("agent", choices=(*DESTINATIONS, "custom"))
    parser.add_argument("skills", nargs="*", help=f"Skill names (default: {TRIAL} only)")
    parser.add_argument("--skills-dir", type=Path, help="Project-relative skills directory for the custom target")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing files")
    parser.add_argument("--force", action="store_true", help="Install even if the current folder has no .git")
    args = parser.parse_intermixed_args()
    if args.agent == "custom":
        if not args.skills_dir or args.skills_dir == Path(".") or args.skills_dir.is_absolute() or ".." in args.skills_dir.parts:
            parser.error("custom requires --skills-dir pointing to a directory inside the project")
        destination = args.skills_dir
    elif args.skills_dir is not None:
        parser.error("--skills-dir is only for the custom target")
    else:
        destination = DESTINATIONS[args.agent]
    unknown = set(args.skills) - SOURCES.keys()
    for name in sorted(unknown & MOVED.keys()):
        parser.error(f"{name} is now part of {MOVED[name]}. Install {MOVED[name]} and ask it for that step.")
    if unknown:
        parser.error("Unknown skills: " + ", ".join(sorted(unknown)))
    if not Path(".git").exists() and not args.force:
        parser.exit(1, f"Installation stopped. {Path.cwd()} has no .git, so it doesn't look like a project root."
                       f" Run this from the project root, or add --force to install into {Path.cwd()} anyway.\n")
    try:
        files = plan(args.skills, destination)
        install(files, args.dry_run)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Installation stopped. {exc}\n")
    if not args.dry_run:
        prefix = {"codex": "$", "claude": "/"}.get(args.agent, "")
        if SETTINGS in files:
            print(f"Review {SETTINGS} before granting project access. Empty clearance rows mean not cleared,"
                  " also for theory-assist, theory-init and theory-resume. Check shared agent changes with the owner.")
        print(f"In a new session try {prefix}{args.skills[0] if args.skills else TRIAL}")


if __name__ == "__main__":
    main()
