# Set up Working Theory in a project

Resource paths are relative to the skill's `SKILL.md`, one folder up.

The skills work without any setup. This step records what the team has decided, so nobody has to say it twice. Write as little as that takes. It is the one step that writes outside the analysis folder, and each file needs a yes in this run.

If `../change/` isn't installed beside this skill, ask the user to install the change skill first. It holds the templates.

## 1. Find out what is wanted

| Request | Do |
|---|---|
| Settings for a project or a solo project | Section 2 |
| Set up what an analysis proposed | Read `./reference/conventions.md`, check the status file and access, then use the decided items in `decisions.md` for section 2 |
| Change how a step works | Section 3 |
| PR template, ADR format, agent instructions | Section 4 |

## 2. Write the settings

Use `../change/templates/theory-settings.md` for `docs/working-theory/theory-settings.md`. If a file exists, show the difference and never change a decided value without asking.

Ask only what the project files don't answer, a few questions at a time:

- **Can a second person review?** If not, record the solo setting with who decided and when. Check first for a customer, law or organization that demands independent approval.
- **Does anyone outside the team rely on it yet?** Record early or production, per area if they differ.
- **Is anything off limits for AI tools?** By default a request covers this repository. Record restrictions, and any permission beyond that, with who decided. Production logs, personal data and confidential work stay closed without a decision by the person responsible.
- **Who accepts and who releases,** if that isn't the person doing the work.

Rules for the file:

- **Only decided values,** marked "decided (who, date)". Leave out sections without one. The skills have defaults for the rest.
- A proposal stays in `decisions.md`. It never widens access.
- Consent given for an analysis doesn't cover daily work. Ask separately.
- Keep personal preferences out.
- For OpenSpec, record the installed version. Don't install it yourself.
- **Several repositories:** ask where the central settings live. Each other repository gets a copy whose `Source:` line names that file and version. A copy may tighten a rule, never relax it.
- **Another location** works if the project's agent instructions name the path.

## 3. A project's own version

Settings and document templates cover most adjustments. To change one template, copy it from `../change/templates/` to `docs/working-theory/templates/`. The project's version comes first.

Only a team that wants to change the steps themselves needs its own copy of the skill. Copy the whole folder `../change/` to `<skills directory>/theory-change/`, set `name: theory-change` in its frontmatter, and adjust the parts marked `[adjust]`. Never overwrite an existing copy without showing the differences. With both the plugin and a copy, the agent sees two skills for the same task, so ask which one to disable.

Separate `proof-*` and `sketch-*` skills come from an earlier version. Show local changes in them, carry over what the team wants to keep, and remove them only on a clear yes.

## 4. Optional connections

- **PR or MR template:** merge the missing prompts from `../change/templates/pr-description.md` into the existing one.
- **ADR format:** `../change/templates/adr.md`, only if the project has none.
- **Agent instructions:** `../change/templates/agent-instructions.md`, a few lines that tell agents without the plugin when to use the skills. Add only what the file doesn't already say.
- **OpenSpec rules:** `../change/templates/openspec-config.md`, merged into the existing configuration.

These files steer agents or everyone's pull requests. Show the change, write it only on a clear yes, and suggest a review like for code.

## 5. Hand over

Say what was written and where, and what stays on its default. Suggest one real change to try it on. At the next review ask what became easier or harder for the author, the reviewer and the next person. With an analysis, update its status file.
