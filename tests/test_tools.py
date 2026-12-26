"""Exercise the bundler and the checks on disposable copies of the repository."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = Path("skills/skills")


def run_script(cwd, script, *args):
    # uv supplies PyYAML to the checker, wherever this test runs
    command = ["uv", "run", "-q", str(script)] if script.name == "check_templates.py" else [sys.executable, "-I", str(script)]
    return subprocess.run([*command, *args], cwd=cwd, capture_output=True, text=True)


def copy_repo(target):
    for folder in ("tools", "skills", "theory", "examples", ".claude-plugin"):
        shutil.copytree(ROOT / folder, target / folder, ignore=shutil.ignore_patterns("__pycache__", "results"))
    return target


class ToolTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.repo = copy_repo(Path(temporary.name) / "repo")

    def check_fails(self, message):
        result = run_script(self.repo, self.repo / "tools/check_templates.py")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def edit(self, path, old, new):
        path = self.repo / path
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_missing_step_is_reported(self):
        (self.repo / SKILLS / "change/steps/proof-scope-check.md").unlink()
        self.check_fails("missing steps: proof-scope-check")

    def test_document_header_must_match_the_steps(self):
        self.edit(SKILLS / "change/templates/change-plan.md", "· for proof-kickoff ·", "· for proof-kickoff, sketch-handover ·")
        self.check_fails("change-plan.md")

    def test_skills_must_work_when_installed_alone(self):
        self.edit(SKILLS / "resume/SKILL.md", "# Pick up a change", "# Pick up a change\n\nSee [change](../change/SKILL.md).")
        self.check_fails("leaves the skill folder")

    def test_every_daily_skill_can_be_turned_off(self):
        self.edit(SKILLS / "init/SKILL.md", "`Skills: off`", "that")
        self.check_fails("Skills: off")

    def test_bundle_is_the_same_with_windows_line_endings(self):
        bundler = self.repo / "tools/bundle_theory.py"
        bundle = self.repo / SKILLS / "analyze/theory/BUNDLE.md"
        results = []
        for ending in (b"\n", b"\r\n"):
            for path in (self.repo / "theory").rglob("*.md"):
                path.write_bytes(path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", ending))
            result = run_script(self.repo, bundler)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            results.append(bundle.read_bytes())
        self.assertEqual(*results)
        bundle.write_bytes(results[0].replace(b"\n", b"\r\n"))  # as checked out with autocrlf
        result = run_script(self.repo, bundler, "--check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_theory_edit_leaves_the_record_templates_alone(self):
        working = self.repo / SKILLS / "change/templates/working.md"
        run_script(self.repo, self.repo / "tools/bundle_theory.py")
        before = working.read_bytes()
        self.assertNotRegex(before.decode().split("\n", 1)[0], r"bundle [0-9a-f]{6,}")
        self.edit("theory/proof/01-flow.md", "# Proof as a guided practice", "# Proof as a guided practice\n\nAn unrelated edit.")
        result = run_script(self.repo, self.repo / "tools/bundle_theory.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(working.read_bytes(), before)

    def test_eval_fixtures_share_one_project(self):
        fixtures = [p.read_text(encoding="utf-8").split("mkdir -p docs/", 1)[0] for p in (ROOT / "skills/evals").glob("*/fixture.sh")]
        self.assertGreater(len(fixtures), 1)
        self.assertEqual(len(set(fixtures)), 1)


if __name__ == "__main__":
    unittest.main()
