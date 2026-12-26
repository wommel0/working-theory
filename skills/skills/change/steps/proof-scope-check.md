# Scope check from the diff

Use the requested PR/MR or committed range when specified. Otherwise use the current local change.

**Settings:** The Working (record format), Roles (independent review), Building (split threshold, protected paths), Context Window (architecture map).

**Document templates:** `scope-check.md`.

The record is AI-drafted and can be wrong in convenient ways. The scope check comes from the diff alone.

## 1. What the diff touches

Identify the target branch or supplied endpoints. For a local review use `git status --short --untracked-files=all` only if all paths are cleared. Limit commands to cleared paths and report exclusions when access is partial.

- **Local change:** find the merge base with `git merge-base <target-branch> HEAD`, where the target branch is the PR's base or, without a PR, the remote's default branch (`git symbolic-ref refs/remotes/origin/HEAD`); ask if neither is known. Inspect `git diff <merge-base> --` for the net tracked change, `git diff --cached HEAD --` for the staged version, and `git diff --` for unstaged edits. Inspect nonignored new files listed by `git ls-files --others --exclude-standard` within the project's data clearance. On an initial branch with no HEAD, use `git diff --cached`, unstaged edits and the new-file list. Count paths once and distinguish changes that exist only in the index.
- **Committed range or PR/MR:** resolve its actual base and head SHAs. Inspect the requested range (merge base to PR head for a PR), including patch, name-status and stat. Identify local staged, unstaged and untracked work excluded from that review.
- Record the base and head SHAs where present, whether the index and working tree were included, and material exclusions. When a reviewer cannot inspect part of the selected target, list that gap and leave its scope check open.

Map the files to components **[adjust]**. Defaults, in this order:
1. the architecture map's paths;
2. `CODEOWNERS` sections;
3. top-level folders.

| Path pattern | Component |
|---|---|
| <e.g. `services/billing/**`> | <billing-service> |

## 2. Compare with the Scope

Read the Working's Scope: in scope, affected components, out of scope or must not change. List:
- **touched and covered** by the Scope;
- **touched but not in Scope:** each one is a finding;
- **named in Scope but untouched:** fine if intended; otherwise something may be missing.

## 3. Flags

Report the location only, never a secret's value.

| Flag | How to spot it |
|---|---|
| Test weakened | Removed lines containing assertions (`assert`, `expect`, `should`, `verify`); added skip markers (`.skip(`, `xit(`, `@Disabled`, `@pytest.mark.skip`, `t.Skip(`); deleted test files; loosened tolerances or snapshots replaced wholesale. Any of these is a review item, never a silent fix. |
| Agent configuration changed | Check the effective instructions, skills, hooks, permissions and tool configuration for every agent in use. Common paths include `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/**`, `.claude/**`, `.codex/**`, `.cursor/**`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`, `.github/agents/**`, `.mcp.json`, `.vscode/mcp.json` and CI workflows that run agents. Review project-specific paths as code too. |
| Protected path changed | Check settings › Building. Flag changes to permissions, owner rules, CI, hooks and agent setup. Require a specific authorized request and independent owner review, or the owner's own with the solo setting. The agent cannot relax its own controls. |
| Possible secret | Added lines that look like keys or tokens (`-----BEGIN`, `AKIA`, `ghp_`, `xox[bp]-`, `password\s*[:=]`), or new `.env` files |
| Size | Changed lines and files compared with the split threshold. If it's beyond what a reviewer can assess in one sitting, propose a split. |
| Generated or vendored files | Lockfiles, build output, vendored code: name them so reviewers can skip or check them deliberately |
| Project flags | **[adjust]** for example migrations, public API files, feature flag config |

## 4. Output

Write the check with `scope-check.md` when someone needs the detail, for example a human reviewer. Its short form goes into the record through `proof-working review`:

```text
Scope check (<base/head or local state>, <included/excluded work>): touches <components> · <n> files, +<a>/−<d> lines
Outside Scope: <files/components, or "none"> · Untouched but in Scope: <…>
Flags: <test weakened at …, agent config changed: …, protected path changed: … (requested: yes / no), possible secret at …, size over threshold, or "none">
```

Each item outside scope gets resolved: add it to Scope with a reason, move it to its own change, or revert it.
