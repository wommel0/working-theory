---
name: context-window
description: Assess what an AI reviewer can discover about a project, compare it with change reach and suggest ways to close gaps.
---

# Context Window: available vs. needed

Resolve resource paths below relative to this skill’s `SKILL.md`.

Compare the evidence a reviewer can reach with the dependencies a typical change affects.

## Before you start

1. Read `../../reference/conventions.md`.
2. Find and read the status file, and whichever of these exist:
   - the project guide when consent covers files (default `docs/working-theory/project.md`), following links to check actual reach;
   - `01-project-scan.md`, especially sections A, C, E and G;
   - the walkthroughs, especially their classification sections;
   - `03-project-context.md`.
3. Read `../../theory/proof/02-context-window.md` and the “Settings” section of `../../theory/proof/05-profiles.md`.

If there is no scan or walkthrough, use available project sources and flag limits on judging actual changes. Label descriptions from people **reported**.

## 1. The seven information items

For each item in `02-context-window.md` › "What information a reviewer needs", record five things:
- **Where it lives in this project:** a path, repository, tool, or person.
- **Discoverable by an agent:**
  - yes: an agent working in the repository can find it unaided;
  - with a pointer: it exists but needs a hint, such as another repository, a wiki, or a tool login;
  - no: it lives only in people's heads, or is inaccessible.
- **Current and owned:** its last change date and owner, where these can be found.
- **Access limits:** whether it may reach the AI tool at all (`07-change-categories.md` › "Data sent to AI tools"), and who must grant access.
- **Label and evidence.**

Look especially at:
- item 3, the architecture picture;
- item 4, the source of related components;
- item 6, deployment and configuration.

In multi-component solutions, that's where the gaps usually are.

## 2. The architecture picture

Use `02-context-window.md` › "Keeping the architecture picture useful". Can a newcomer find the components, trace their connections and locate build and test instructions? Check the owner, date, external limits and how gaps found during reviews reach the map. If no map is available, say what you checked.

## 3. Levels

1. **Level available today** (0–3). Determine it per component group where groups differ, for example a well-documented core vs. undocumented integrations.
2. **Level typical changes need**, from the walkthroughs' reach classes and the scan.
   - How often do changes touch interfaces, shared data, or configuration?
   - Apply the floor rule: where only level 0–1 is available, treat interface, shared-data and configuration changes as cross-component until shown otherwise.
3. **Missing evidence.** Name any dependencies the review cannot cover with current access.

## 4. Practical improvements

Rank improvements by benefit and effort. Consider a dated component map, a link to deployment settings, authorized access to consumer contracts, links to related changes or an approved test environment.

For each proposal, record the gap it addresses, expected context level, effort, suggested owner and supporting evidence. Leave implementation for a separate request.

## 5. Human review until then

From the levels table in `02-context-window.md` › "Context levels", state what human reviewers must cover while the gap remains. Make it concrete for this project, for example: "changes to the order API: a reviewer from the consuming team checks compatibility".

## 6. Sample context statement

If a walkthrough is available, take one change and draft the context statement an AI review could have written for it here today, in the format of `02-context-window.md` › "The context statement". This makes "Considered" vs. "Not available" concrete for the team.

## Write and finish

Write `04-context-window.md` from `./template.md`.

Update the status file: set the step to done, add open questions such as missing owners, and suggest a trial through `proposal` or the smallest step needed to settle a remaining question.
