---
name: adopt
description: Install selected Working Theory skills and supporting documents for a project, tailored from an analysis when one exists. Use for team setup or tailoring skills after analysis.
---

# Adopt the skill templates

Resolve resource paths below relative to this skill’s `SKILL.md`.

Use the template names or selection supplied in the request, if any.

This step turns the proposal into working tools: daily skills for the steps of Proof and Sketch. They are copied into the project, where the team owns them, adjusts them, and reviews changes to them like code.

## Before you start

1. Read `../../reference/conventions.md`, the template catalog `../../templates/README.md`, and the document template catalog `../../templates/docs/README.md`.
2. Find and read the status file, `06-adaptation-proposal.md`, and `decisions.md`.
   - **No analysis at all** (no status file): offer `start` first. If the user wants to install anyway, use template defaults, skip every step below that reads or updates the status file or recorded consent, and ask the data-clearance questions without a recorded consent to show. Settings and templates go to the settings location below.
   - If there's no proposal, say the templates will be installed with their defaults. Offer `proposal` first.
   - If the status file has no "Adopt skill templates" row, add one.
3. **Settings location.** The installed skills read `docs/working-theory/theory-settings.md` and `docs/working-theory/templates/`. Use `docs/working-theory/` unless the user confirms another folder in this repository, such as the analysis folder. A folder outside the repository can't be used, because the committed skills couldn't reach it. Call the result `<settings folder>`. For a solution with several repositories, ask where the central settings live. In each other repository write a copy whose `Source:` line names that file and version. Limit the rows specific to a repository to its own components and tightened values.
4. **This is the one step that writes outside the analysis folder.** Every write needs the user's confirmation in this run:
   - the skills folder;
   - the document templates folder;
   - the settings file;
   - the PR/MR template and the ADR template, only if accepted;
   - the agent instructions, only if accepted.

## 1. Choose the templates

- **Recommend a set** from the proposal's first steps and settings. For example:
  - "the Working in the PR template" → `proof-working`;
  - "review with a context statement" → `proof-review` and `proof-scope-check`;
  - "architecture map" → `proof-context-map`.
- **Always include the dependencies:**
  - `proof-working` for Proof skills that use it. `proof-context-map`, `proof-improve` and `proof-qed` can stand alone.
  - `proof-scope-check` with `proof-review` or `proof-human-review`. QED can check scope directly. A Sketch handover can use an existing ticket without installing kickoff.
- Honor explicitly selected names. Otherwise offer the smallest useful set first, with reasons and dependencies. Include all only on request.

## 2. Choose the destination

Confirm the project-local skills directory recognized by the agent or agents that will use these copies. Use the same destination for an uncommitted personal trial. These copies carry project-specific settings, commands and paths.

For each template, check whether `<destination>/<name>/` already exists.
- **Never overwrite silently.** Show the differences.
- Ask whether to keep the existing copy, replace it, or skip the template.

## 3. Copy

For each approved catalog entry, copy the contents of `../../templates/<name>/` into `<destination>/<name>/`. When the source file is named `SKILL.template.md`, save it as `SKILL.md` in the destination. Honor keep and skip choices throughout copying and customization. Create confirmed document destination directories before copying their files.

**Document templates.** Collect the files named on the "Document templates:" line of every installed skill.
- Copy them from `../../templates/docs/` into `<settings folder>/templates/`. Skip `openspec-config.md` unless the record format is `openspec`.
- Same rule as for skills: never overwrite an existing file without showing the difference and asking.

Three of them go elsewhere, and only on a yes:
- **`pr-description.md`** goes to the project's PR/MR template location. Examples include `.github/pull_request_template.md` on GitHub and `.gitlab/merge_request_templates/Default.md` on GitLab. If the project already has a PR/MR template, propose merging the missing sections into it. Keep a copy in the templates folder.
- **`adr.md`** goes to the project's ADR folder as its template (for example `docs/adr/template.md`), but only if the project has no ADR format yet. Otherwise record the existing format's location in the settings.
- **`openspec-config.md`**, only with the record format `openspec`. Its rules block is merged into `openspec/config.yaml`, keeping the project's own context and rules. That file is agent configuration, so merge only on a clear yes, and show the result.

## 4. Write the settings

Write `theory-settings.md` into `<settings folder>` from `../../templates/theory-settings.md`. If it already exists, update it, and never change a decided value without asking. Always keep Shared expectations and Data sent to AI tools. Carry over the two tables separating organization requirements and local controls or conventions when available. Add sections needed by the selected templates. Preserve inherited rules, data clearance, protected paths, test and release authority, including unknowns. Keep personal preferences out. Fill applicable rows from the analysis:
- **Decided items** in `decisions.md`: the value, plus "decided (who, date)".
- **Proposed items:** keep the recommendation in `decisions.md`. For permissions (data clearance, test autonomy, or access to another tool or environment), keep the last decided value in the active settings, or the restrictive default if none exists. Link the pending proposal separately. For other rows, label proposed values "proposed".
- **Everything else:** keep the template default, plus "default".
- **Facts from the analysis outputs:** architecture map location, related repositories, deployment config, test suites, CI commands, the ticket key pattern seen in commit subjects. Label them with their source.
- **Installed templates line:** names, template version, date.
- **Record format.** Use `openspec` only if `decisions.md` decides it. Then record the installed OpenSpec version in settings › The Working › OpenSpec, from `package.json` or `openspec --version`. Check that the OpenSpec skills are installed in the project-local skills directory used by the agent. If OpenSpec isn't installed, leave the format at `markdown` and add the installation to the open questions; don't install it yourself.
- **Agent instructions file.** Verify the effective paths and imports for the agents in use and record them in Lessons. Only propose an import when needed and approved.

**Data clearance.** The installed skills check settings › Data sent to AI tools before they read or share anything, and only a decided row counts. Where clearance is missing, work from a cleared summary or ask for one. The read consent in the status file covered this analysis, not daily work, so don't copy it over as a decision. Instead:
1. Show the recorded consent: level, role, date.
2. Ask which material is cleared for daily use with the agents in scope, including any subagents and fresh sessions. Cover only missing decisions needed by the selected skills. Leave unrelated sources empty. Put the safest option first and ask who can make the decision.
3. Write a row as **decided** (who, date) only for a yes with a named decider. Otherwise leave it empty, and add the question to the status file's open questions. Production logs, incident data, personal data and confidential work stay empty unless `decisions.md` has a decision on them.

If `<settings folder>` isn't `docs/working-theory/`, replace the `docs/working-theory/` prefix with it in every copied `SKILL.md`, document template, and the snippet. Fill settings › Document templates with the actual locations. For analysis and standalone skills, reuse or propose a pointer from an authorized project entry point. If it is outside the approved write scope, give the exact settings path to supply with those invocations.

## 5. Fill obvious [adjust] points

Where the analysis gives a clear answer, set it in the copied skills and add "(set from <source>)". For example:
- the ticket and CI commands found by the scan (`gh`, `glab`, a Jira CLI);
- project review criteria from the proposal;
- areas a human always reads.

Leave everything else as the template default.

## 6. Agent instructions (optional)

- Show `../../templates/docs/agent-instructions.md`, with the settings path and the installed skill names filled in. Drop the lines that name a skill that wasn't installed.
- Offer to add it to the agent instructions file resolved in step 4. It is agent configuration, so add it only on a clear yes. Keep the existing file's style. If the project's instructions already cover a point, drop that line from the snippet. Keep the line marked "[With OpenSpec]" only with the record format `openspec`, without the marker.

## 7. Report and hand over

- **List what was installed:** each skill, the document templates and where they went, the settings file, and the snippet if added.
- **List the remaining [adjust] points** per skill and per document template (`grep -rn '\[adjust\]' <destination> <settings folder>/templates`), with the proposal's recommendation where it has one. The team settles these in review. Point out especially the reviewer and improvement briefs, which are prompts, and the texts addressed to people: consent, invitation, risk acceptance.
- **Remind the user:**
  - Commit through a PR and review it like code. Suggest a `CODEOWNERS` entry for the confirmed skills directory and settings file. Edit `CODEOWNERS` only when asked.
  - Give one concrete example using a skill actually installed. Try it on one change. At the next review ask what became easier or harder for the author, reviewer and next person.
- **Verify before marking done.** Check that each reported skill has a readable `<destination>/<name>/SKILL.md` with the matching frontmatter name, and that its selected documents and settings exist at the resolved paths. Record successful installs, versions and destination. Keep the step in progress if a selected copy failed and report what needs retrying.
