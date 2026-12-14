---
name: proposal
description: Turn Working Theory analysis findings into a small project adaptation proposal and a decision register with owners.
---

# Adaptation proposal and decision register

Resolve resource paths below relative to this skill’s `SKILL.md`.

## Start from a change

Read `../../reference/conventions.md` and check the status file and access. Use one recent walkthrough and the cleared outputs that can change the proposal. If none exists, ask for a recent example or use a cleared one the user supplied. If the user wants advice before there is an example, state what remains provisional. Use `../../theory/BUNDLE.md` to find the relevant guidance.

## Propose the trial

Write `06-adaptation-proposal.md` from `./proposal-template.md`. Describe the observed friction and propose one to three changes in the team's existing workflow. For each, name the evidence, reader or owner, and a signal the team can check at an existing review. Include effort transferred to reviewers or successors.

List the obligations and local controls that affect those steps. Preserve their owners and evidence. Prefer an existing PR, ticket or guide for the Working. Where context falls short, assign the missing check to a person with access. If authority or clearance is unknown, record who can decide and keep the affected step pending.

### When the analysis is broader

Use these references for topics the requested analysis actually covers:

- `../../theory/proof/README.md` › "Where enforcement lives" and "Roles". Identify what enforces each applicable rule and who can accept or release the change.
- `../../theory/proof/05-profiles.md` › "Decisions per project", "Automating steps", "Merging without a person" and "Production authorization". Use the factors to suggest profiles where helpful. Define merge classes and production authority separately. Flag automation that lacks enforceable limits or sufficient evidence.
- `../../theory/proof/02-context-window.md` and `../../theory/proof/08-ai-test-runs.md`. Use the reach and test permissions the project actually has. Start with T0 or T1 unless higher safeguards are in place.
- `../../theory/proof/07-change-categories.md` › "Expedited paths" and "Data sent to AI tools". Name any applicable exception and the owner of the deferred work or access decision.
- `../../theory/sketch/README.md` › "Open questions". For a proposed exploration practice, establish who decides and which users may participate.
- `../../theory/proof/06-measuring.md` › "How to use them". Reuse baseline definitions where available. Record what you can compare after the trial.

If the team uses OpenSpec or intends to keep living contracts, consider its change folder as the record. A change of record format or pinned tool version needs a decision. For an explicit comprehensive analysis, use the bundle's project decision prompts to identify further topics.

## Record decisions and finish

Use `./decisions-template.md` for the active choices. Keep one row per decision with an evidence label and reference, owner and status. Update existing decisions in place and preserve their history. Mark a decision as made only with the named authority and date. Keep proposed permissions out of active settings.

Link the two files and update the status with the next step and material open questions. Offer `adopt` after the team decides to install or tailor skills.
