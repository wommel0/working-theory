---
name: start
description: Start or resume a Working Theory analysis of a project or a workflow across components. Agree on scope and read access and track progress. For a single chat-only trial use the Working Theory trial skill.
---

# Start or resume the adaptation analysis

Resolve resource paths below relative to this skill’s `SKILL.md`.

Use the project name supplied in the request, if any.

## 1. Orient yourself

Read these two files:
- `../../reference/conventions.md`
- `../../theory/BUNDLE.md`, for the bundle version and hash

Skim `../../theory/proof/README.md`, especially the sections "Principles", "Adapt it to one real change", and "Roles". That's the frame for everything that follows.

## 2. Resume an existing analysis

Look for the status file as described in the conventions under "Finding the status file". If it exists:

1. Check the opening table and current policy as described in the conventions. Apply any known narrowing immediately. For missing or unclear consent, ask the responsible owner only about the reads needed. When authorized to update the status, record changes with scope, AI recipient, saved-output coverage, role and date, and preserve the earlier decision in history. Read and summarize only the cleared parts of the status and open questions.
2. If the bundle hash in the status file differs from `BUNDLE.md`, say so. The concept changed after the analysis started, so earlier outputs may cite outdated sections. Later steps use the current version. Record the new version in the status file with a dated note.
3. Resume from the cleared question and recent change. If missing, establish them in chat and save them below the access table when authorized. Use the routing below to recommend the next useful step and offer to run it. Stop here.

## 3. Set up a new analysis

Say in one or two lines what this is. The analysis finds out which parts of Working Theory would help this project. It ends in a proposal and a decision register for the team. Nothing in the project changes except the analysis folder.

Use the folder name as the suggested project name. Honor the user's new-analysis or resume choice from status discovery. Leave repository and remote inspection until the consent level permits it.

**First batch of questions.** Use the available question interface or ask in chat.

1. **Project name.** Default to the name in the request or the folder name if none was given.
2. **Analysis folder.** Options: `docs/working-theory/` (recommended: the team can review and commit it next to the code) · another path in this repository · a path outside the repository.
3. **Scope.** Options: this repository only (recommended when unsure) · this repository plus related repositories.
   - For a large solution, record the workflow or component groups being studied. If related repositories are included, ask for their local paths and note which are needed only for a specific contract, configuration or other dependency.
   - If a checkout is outside the accessible workspace, ask the user to make it available or supply a cleared summary. Confirm consent separately before reading it.

**Second question: consent.** Ask this one on its own, with the safe option first and none marked as recommended:

> What may this analysis read with <tool and workspace or tenant>?

1. **Nothing yet, I'll describe it** (`describe`)
2. **Repository files** (`files`)
3. **Files and local git history** (`history`)
4. **Files, history, and the platform, read-only** (`platform`, GitHub or GitLab).

Confirm the recipient and whether consent includes fresh sessions, subagents and reuse of the saved analysis. Record narrower source or path limits. Apply current project policy as described in the conventions before inspection. Ticket systems need a separate cleared export. For `platform`, verify the named host through the approved read-only integration or CLI. If unavailable, record the lower effective level and explain the gap. Omit account names.

## 4. Focus the analysis

Use the question and recent change already supplied, or ask what the team wants to learn and which example would help. Use a cleared reference where possible. If there is no example yet, record the question and how to find one.

## 5. Write the status file

Create the analysis folder and write `README.md` from `./status-template.md`. Fill in:
- project, date, scope;
- approved AI recipients, consent by source and repository, permissions to read saved outputs, and the role and date of the decision;
- bundle version and hash;
- every step as "not started".

Keep the question and example below the access table. Set **Next step** to the smallest step that could answer the question using cleared sources.

## 6. Choose the next step

- `walkthrough` to trace a recent change and find where someone had to guess.
- `interview` for undocumented decisions or when only a person's account can fill a gap.
- `context-window` to compare what reviewers could see with what the change affected.
- `baseline` to define a repeatable comparison.
- `scan` for a requested inventory or a specific gap in project evidence. It requires file access for the relevant paths.

A cleared description can support a walkthrough. When the evidence is sufficient, suggest `proposal` for a small trial. Offer the next step with a reason. Adopt templates only if they help run the trial.
