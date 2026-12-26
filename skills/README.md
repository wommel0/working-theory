# Working Theory skills

Four skills for coding agents. Install them once and work as usual. They step in when they fit, and nothing has to be set up first.

| Skill | Steps in when you… | Result |
|---|---|---|
| [change](skills/change/SKILL.md) | ask for a fix, feature, update, prototype, review or handover, or ask “what next?” | The lightest fitting route, carried out, with a suggested next step |
| [resume](skills/resume/SKILL.md) | ask where something was left, or take over from someone | The state checked against the actual files, or the work continued |
| [init](skills/init/SKILL.md) | want a project explained to new people | One short guide with links, previewed first |
| [analyze](skills/analyze/SKILL.md) | want to improve how the team works, or change the settings | A small trial to decide on, or updated settings |

No agent at hand? The [five prompts](../theory/proof/templates/working.md) work in any ticket or PR.

## Install

**Claude Code**

```text
/plugin marketplace add wommel0/working-theory
/plugin install theory@working-theory
```

**Codex, Cursor, Copilot and others,** with Node.js, from the project folder:

```bash
npx skills add wommel0/working-theory --skill '*' -a codex
```

Replace `codex` with your agent. [The tool](https://github.com/vercel-labs/skills) can also install for all your projects with `-g`. Without it, copy the folders in [skills/](skills) to the place your agent reads skills from, such as `.agents/skills/`. Keep `change` and `analyze` next to each other. Python isn't needed.

Start a new session afterwards. Agents other than Claude Code use the skills more reliably with [two lines in AGENTS.md](skills/change/templates/agent-instructions.md).

## Use

Just say what you want.

| You say | What happens |
|---|---|
| “The total is wrong when the cart is empty.” | Fixed directly, starting with a failing test |
| “Update our three outdated dependencies.” | Release notes read, updated, checked where they are used |
| “Raise the timeout to 120 seconds.” | One line, but checked for what depends on it first |
| “People should be able to plan their whole week.” | A sketch for one question first. Then a review of what to keep, and the real build. |
| “I have an idea for a game.” | Purpose and limits in a few lines, then a first sketch |
| “Lee takes over tomorrow.” | A note that says what Lee can reach, what is agreed and what is open |
| “Where did we leave the export fix?” | The state, compared with the actual files |
| “Our handovers keep failing.” | A look at one recent change, then a small trial |

You can choose another route, skip a step or name one, for example “just review this diff”. To call a skill yourself, use `/theory:change` in Claude Code or `$change` in Codex.

### One solution with many components

Name the checkouts the agent may read and start with one outcome.

> Show me how booking a pickup leads to a driver assignment. Read this checkout and ../routing. What is the smallest useful test, and where should I look next?

Ask to save the guide once the preview helps. Keep one guide in one agreed repository and extend it as new questions arise. The [shipping hub](../examples/shipping-hub/project.md) shows a finished one.

## Turn it off

The skills are on by default. To leave them installed but unused in one project, put this into `docs/working-theory/theory-settings.md`, or ask for it:

```markdown
<!-- theory-settings: v1 -->
# Working Theory settings

**Skills:** off
```

Every agent then works as if they weren't there, unless you name a skill. In Claude Code you can also stop loading the plugin in a project:

```bash
claude plugin disable theory@working-theory --scope project
```

Use `--scope local` to do that only for yourself.

## Settings

Settings are optional. The skills offer to record a decision when it comes up and would matter again.

- **Working alone:** your own review replaces a second person's. See [when one person does everything](../theory/proof/05-profiles.md#when-one-person-does-everything).
- **Early or production:** keeps a new project light and a live one safe. See [how finished it has to be](../theory/proof/05-profiles.md#how-finished-it-has-to-be).
- **What AI tools may read:** a request covers the project it concerns. Other repositories, remote services and other tools are asked for. Production logs, personal data and confidential work need a recorded decision.

The [template](skills/change/templates/theory-settings.md) lists the rest. [Document templates](skills/change/templates/README.md) come with the skill, so nothing is copied into a project. Keep [personal preferences](../theory/shared.md#personal-preferences) in your own instructions.

**Skills guide an agent, they don't lock anything.** An agent may answer a plain question without loading them, or search the code before it does, so the settings can be read too late or not at all. Block code or data that must stay closed in the agent's own permissions too, for example with deny rules in `.claude/settings.json`.

## The analysis

Say what bothers you, such as “reviews take too long”. The analysis traces one recent change, looks for what was missing and ends in a small trial. It asks what it may read, changes nothing outside `docs/working-theory/`, and leaves decisions to the team. Its [conventions](skills/analyze/reference/conventions.md) cover consent, evidence and personal data. Most analyses need two or three of its steps.

## Coming from version 0.1

- `try` and `assist` are gone. Just ask, `change` covers handovers.
- `proof-*`, `sketch-*` and the analysis steps are now steps of `change` and `analyze`. Compare your own changes in old copies before you remove them.
- The Python installer is gone. Use one of the ways [above](#install).
- Existing settings files keep working. An empty clearance row now means the default, no longer “not cleared”. **If you relied on empty rows to keep agents out, write “not cleared” into them.**

## Maintaining

- **Theory:** edit `theory/` at the repository root, then run the bundler. It refreshes the copy in `analyze` and two record templates.
- **Checks:** these need [uv](https://docs.astral.sh/uv/), on any system. With `make`, use `make bundle` and `make check`.

  ```bash
  uv run tools/bundle_theory.py
  uv run tools/check_links.py
  uv run tools/check_templates.py
  uv run tests/test_tools.py
  claude plugin validate skills
  ```

- **Behavior:** the [evals](evals) run typical requests with and without the plugin. Run them before a release, and cut what makes no difference. They use your Claude account. More cases to try by hand are in [skill-scenarios.md](../tests/skill-scenarios.md).

  ```bash
  claude plugin eval skills --scaffold --trust-plugin --allow-tools Edit Write --no-publish -j 6 --runs 1
  ```

- **Release:** raise the version in the [plugin manifest](.claude-plugin/plugin.json) and the [marketplace](../.claude-plugin/marketplace.json) together. Installed plugins only update when it changes.
