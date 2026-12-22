"""Exercise the installer in disposable projects, including incomplete distributions."""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "skills/install.py"
STANDALONE = ("try", "assist", "init", "resume")


def run_script(project, script, *args):
    return subprocess.run(
        [sys.executable, "-I", str(script), *args], cwd=project, capture_output=True, text=True
    )


def new_project(tmp, name="project"):
    """A folder that looks like a project root: it has .git."""
    project = Path(tmp) / name
    (project / ".git").mkdir(parents=True)
    return project


def files(project):
    return sorted(p.relative_to(project) for p in project.rglob("*") if ".git" not in p.relative_to(project).parts)


def copy_repo(target):
    for folder in ("tools", "skills", "theory", "examples", ".claude-plugin"):
        shutil.copytree(ROOT / folder, target / folder, ignore=shutil.ignore_patterns("__pycache__"))


class InstallerTests(unittest.TestCase):
    def test_change_installs_every_step_as_one_skill(self):
        steps = {p.name for p in (ROOT / "skills/skills/change/steps").glob("*.md")}
        self.assertEqual(len(steps), 12)
        for agent, folder in (("codex", ".agents"), ("claude", ".claude")):
            with self.subTest(agent=agent), tempfile.TemporaryDirectory() as tmp:
                project = new_project(tmp)
                result = run_script(project, INSTALL, agent, "theory-change")
                self.assertEqual(result.returncode, 0, result.stderr)
                skills = project / folder / "skills"
                self.assertEqual([p.parent.name for p in skills.rglob("SKILL.md")], ["theory-change"])
                self.assertEqual({p.name for p in (skills / "theory-change/steps").glob("*.md")}, steps)
                self.assertTrue((project / "docs/working-theory/theory-settings.md").is_file())

    def test_former_skill_names_point_to_their_new_skill(self):
        for old, new in (("proof-review", "theory-change"), ("theory-baseline", "theory-analyze")):
            with self.subTest(old=old), tempfile.TemporaryDirectory() as tmp:
                project = new_project(tmp)
                result = run_script(project, INSTALL, "claude", old)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"now part of {new}", result.stderr)
                self.assertEqual(files(project), [])

    def test_missing_step_stops_validation_and_install_before_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            project = new_project(tmp)
            (root / "tools").mkdir()
            checker = root / "tools/check_templates.py"
            shutil.copyfile(ROOT / "tools/check_templates.py", checker)
            shutil.copytree(ROOT / "skills", root / "skills")
            (root / "skills/skills/change/steps/proof-scope-check.md").unlink()

            result = run_script(project, checker)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing steps: proof-scope-check", result.stderr)
            result = run_script(project, root / "skills/install.py", "codex", "theory-change")
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing steps: proof-scope-check", result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            self.assertEqual(files(project), [])

    def test_bundle_is_the_same_with_windows_line_endings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            copy_repo(root)
            bundle = root / "skills/theory/BUNDLE.md"
            results = []
            for ending in (b"\n", b"\r\n"):
                for path in (root / "theory").rglob("*.md"):
                    path.write_bytes(path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", ending))
                result = run_script(root, root / "tools/bundle_theory.py")
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                results.append(bundle.read_bytes())
            self.assertEqual(*results)
            bundle.write_bytes(results[0].replace(b"\n", b"\r\n"))  # as checked out with autocrlf
            result = run_script(root, root / "tools/bundle_theory.py", "--check")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            result = run_script(project, INSTALL, "codex", "theory-change", "--dry-run")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Would create", result.stdout)
            self.assertEqual(files(project), [])

    def test_default_installs_only_theory_try(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            result = run_script(project, INSTALL, "claude")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual([p for p in files(project) if p.suffix], [Path(".claude/skills/theory-try/SKILL.md")])
            self.assertIn("/theory-try", result.stdout)

    def test_refuses_outside_a_project_root_unless_forced(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            result = run_script(folder, INSTALL, "claude", "theory-change")
            self.assertEqual(result.returncode, 1)
            self.assertIn("doesn't look like a project root", result.stderr)
            self.assertIn("--force", result.stderr)
            self.assertEqual(list(folder.iterdir()), [])
            result = run_script(folder, INSTALL, "claude", "theory-change", "--force")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((folder / ".claude/skills/theory-change/SKILL.md").is_file())
        with tempfile.TemporaryDirectory() as tmp:  # a worktree or submodule has a .git file
            folder = Path(tmp)
            (folder / ".git").write_text("gitdir: elsewhere\n", encoding="utf-8")
            result = run_script(folder, INSTALL, "codex")
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_codex_rendering_and_standalone_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            result = run_script(project, INSTALL, "codex", "theory-init", "theory-change")
            self.assertEqual(result.returncode, 0, result.stderr)
            skills = project / ".agents/skills"
            init = (skills / "theory-init/SKILL.md").read_text(encoding="utf-8")
            self.assertIn("name: theory-init\n", init)
            self.assertTrue((skills / "theory-init/project-template.md").is_file())
            for path in skills.glob("*/SKILL.md"):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("argument-hint:", text, path)
                self.assertNotIn("$ARGUMENTS", text, path)
            self.assertTrue((skills / "theory-change/steps/proof-working.md").is_file())
            templates = project / "docs/working-theory/templates"
            self.assertTrue((templates / "change-plan.md").is_file())
            self.assertFalse((templates / "openspec-config.md").exists())

    def test_all_standalone_skills_are_renamed(self):
        names = [f"theory-{name}" for name in STANDALONE]
        for agent, folder in (("codex", ".agents"), ("claude", ".claude")):
            with self.subTest(agent=agent), tempfile.TemporaryDirectory() as tmp:
                project = new_project(tmp)
                result = run_script(project, INSTALL, agent, *names)
                self.assertEqual(result.returncode, 0, result.stderr)
                for name, source in zip(names, STANDALONE):
                    text = (project / folder / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                    self.assertIn(f"\nname: {name}\n", text)
                    self.assertNotIn(f"\nname: {source}\n", text)
                self.assertFalse((project / "docs").exists(), "standalone skills need no settings")

    def test_local_install_uses_same_skill_text_for_both_clients(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            for name in ("claude", "codex"):
                result = run_script(project, INSTALL, name, "theory-change", "theory-resume")
                self.assertEqual(result.returncode, 0, result.stderr)
            for name in ("theory-change", "theory-resume"):
                relative = Path("skills") / name / "SKILL.md"
                self.assertEqual((project / ".claude" / relative).read_bytes(),
                                 (project / ".agents" / relative).read_bytes())

    def test_custom_install_packages_the_analysis_without_host_specific_paths(self):
        steps = {"start", "scan", "walkthrough", "interview", "context-window", "baseline", "proposal", "adopt"}
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            result = run_script(project, INSTALL, "custom", "--skills-dir", "agent/skills", "theory-analyze")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((project / "docs").exists(), "installing the analysis needs no project settings")
            skill = project / "agent/skills/theory-analyze"
            self.assertIn("\nname: theory-analyze\n", (skill / "SKILL.md").read_text(encoding="utf-8"))
            self.assertEqual({p.stem for p in (skill / "steps").glob("*.md")}, steps)
            for source in (skill / "SKILL.md", *(skill / "steps").glob("*.md")):
                with self.subTest(source=source.name):
                    text = source.read_text(encoding="utf-8")
                    self.assertNotRegex(text, r"CLAUDE_(?:PLUGIN_ROOT|SKILL_DIR)|\$ARGUMENTS|AskUserQuestion")
                    self.assertNotIn("`../../", text)
                    paths = re.findall(r"`((?:assets/|\./)[^\s`<>]+\.md)`", text)
                    self.assertTrue(paths)
                    for path in paths:
                        self.assertTrue((skill / path).is_file(), path)
            for path in ("templates/docs/working.md", "templates/theory-settings.md", "skills/change/SKILL.template.md",
                         "skills/change/steps/proof-working.md"):
                self.assertTrue((skill / "assets" / path).is_file(), path)
            self.assertEqual(list(skill.rglob("SKILL.md")), [skill / "SKILL.md"])

    def test_rerun_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            first = run_script(project, INSTALL, "claude", "theory-change", "theory-init")
            self.assertEqual(first.returncode, 0, first.stderr)
            before = {p: p.read_bytes() for p in project.rglob("*") if p.is_file()}
            again = run_script(project, INSTALL, "claude", "theory-change", "theory-init")
            self.assertEqual(again.returncode, 0, again.stderr)
            actions = [line for line in again.stdout.splitlines() if line.startswith(("Keep", "Created", "Would"))]
            self.assertTrue(actions)
            self.assertTrue(all(line.startswith("Keep ") for line in actions), actions)
            self.assertEqual({p: p.read_bytes() for p in project.rglob("*") if p.is_file()}, before)

    def test_symlinks_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            elsewhere = Path(tmp) / "elsewhere"
            elsewhere.mkdir()
            (project / ".claude").mkdir()
            try:
                (project / ".claude/skills").symlink_to(elsewhere, target_is_directory=True)
            except OSError as exc:  # Windows without the symlink privilege
                self.skipTest(f"cannot create symlinks here: {exc}")
            result = run_script(project, INSTALL, "claude", "theory-change")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Expected a local directory", result.stderr)
            self.assertEqual(list(elsewhere.iterdir()), [])
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            target = Path(tmp) / "outside.md"
            target.write_text("outside\n", encoding="utf-8")
            skill = project / ".agents/skills/theory-try/SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.symlink_to(target)
            result = run_script(project, INSTALL, "codex")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Expected a local file", result.stderr)
            self.assertEqual(target.read_text(encoding="utf-8"), "outside\n")

    def test_existing_settings_kept_and_conflicts_stop_before_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            settings = project / "docs/working-theory/theory-settings.md"
            settings.parent.mkdir(parents=True)
            settings.write_bytes(b"<!-- theory-settings: v1 -->\r\n# Our settings\r\n")
            result = run_script(project, INSTALL, "claude", "theory-change")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(f"Keep {Path('docs/working-theory/theory-settings.md')}", result.stdout)
            self.assertEqual(settings.read_bytes(), b"<!-- theory-settings: v1 -->\r\n# Our settings\r\n")

            skill = project / ".claude/skills/theory-change/SKILL.md"
            skill.write_text("local edit\n", encoding="utf-8")
            before = files(project)
            result = run_script(project, INSTALL, "claude", "theory-change", "theory-init")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Local file differs", result.stderr)
            self.assertEqual(files(project), before)

    def test_settings_without_marker_conflict(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = new_project(tmp)
            settings = project / "docs/working-theory/theory-settings.md"
            settings.parent.mkdir(parents=True)
            settings.write_text("# Our own settings\n", encoding="utf-8")
            result = run_script(project, INSTALL, "claude", "theory-change")
            self.assertEqual(result.returncode, 1)
            self.assertIn("Local file differs", result.stderr)
            self.assertIn("theory-settings.md", result.stderr)
            self.assertEqual(files(project), [Path("docs"), Path("docs/working-theory"), Path("docs/working-theory/theory-settings.md")])

    def test_theory_edit_keeps_installed_templates_current(self):
        """A theory/ edit must not change the generated Working template, so later installs still match."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            copy_repo(root)
            result = run_script(root, root / "tools/bundle_theory.py")  # start from a current bundle
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            working = root / "skills/templates/docs/working.md"
            self.assertNotRegex(working.read_text(encoding="utf-8").split("\n", 1)[0], r"bundle [0-9a-f]{6,}")
            project = new_project(tmp)
            result = run_script(project, root / "skills/install.py", "claude", "theory-change")
            self.assertEqual(result.returncode, 0, result.stderr)
            flow = root / "theory/proof/01-flow.md"
            flow.write_text(flow.read_text(encoding="utf-8") + "\nAn unrelated concept edit.\n", encoding="utf-8")
            result = run_script(root, root / "tools/bundle_theory.py")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            result = run_script(project, root / "skills/install.py", "claude", "theory-change")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(f"Keep {Path('docs/working-theory/templates/working.md')}", result.stdout)
            self.assertEqual(working.read_bytes(), (project / "docs/working-theory/templates/working.md").read_bytes())

    def test_document_header_must_match_skill_lists(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            copy_repo(root)
            plan = root / "skills/templates/docs/change-plan.md"
            plan.write_text(plan.read_text(encoding="utf-8").replace("· for proof-kickoff ·", "· for proof-kickoff, sketch-handover ·", 1), encoding="utf-8")
            result = run_script(root, root / "tools/check_templates.py")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("change-plan.md", result.stderr)


if __name__ == "__main__":
    unittest.main()
