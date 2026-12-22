# Document and text templates

**Template catalog 0.2.0**

Use these prompts in the team's existing tools, with or without the [change skill](../README.md), whose steps use them. Project copies live in `docs/working-theory/templates/` by default. Change the parts marked **[adjust]** to fit the project.

## How short can it be?

A [Working](working.md) can fit in a ticket. Here is a complete example when the ticket already supplies the owner and date.

> **Intent** — Keep leading zeros on parcel labels.
>
> **Scope** — Dispatch agreed on labels only. Invoice numbers must stay unchanged.
>
> **Current state** — PR 32 at `c30a`. Author to share the local font fix. A new barcode is only a proposal.
>
> **Evidence** — CI 18 passed on `c30a`. The fix still needs a print check.
>
> **Decision** — Dispatch acceptance pending.

Use another template only when its reader needs a separate answer. These examples show how much a single entry can convey.

| Reader needs | Example |
|---|---|
| [Sketchbook](sketchbook.md) | Can postcodes identify parcels? Both testers chose the wrong parcel at a shared address in demo 3. Keep parcel IDs. Check duplicate addresses on the scanner. |
| Project guide (from the init skill) | For clipped labels follow `printer.ts` to `print.spec.ts`. See ticket 32 for the fix and `labels.md` for the format. |
| [Review](review-round.md) | Printer review failed on `c30a`. Thread 8 shows the scanner dropping a leading zero. Dispatch could misroute a parcel. Printing team to fix and request recheck. |
| [Test plan](test-plan.md) | Dispatch scans synthetic parcel 007 on both staging printers before release. Both must return 007. The second printer is offline, so its check is pending. |
| [Decision](adr.md) | Use immutable parcel IDs because addresses repeat. Dispatch must keep old ID lookups working. |

Keep limits, responsible roles and required evidence visible. Link details once. Expand for cross-team effects, disputed findings, recovery or a binding rule. The Markdown source includes examples in comments to guide drafting. Leave example facts out of real records.

## By step

| Step | Template | What it is | Used by |
|---|---|---|---|
| Sketch | [sketchbook.md](sketchbook.md) | Question, Observation, Decision and Uncertainty. Generated from the concept. | `sketch-frame`, `sketch-handover` |
| Sketch | [feedback-session.md](feedback-session.md) | Session plan and notes, with **texts**: invitation, recording consent, prototype notice | `sketch-frame` |
| Kickoff | [change-plan.md](change-plan.md) | The short plan: what changes, affected components and how they were found, size and split, open questions | `proof-kickoff` |
| Kickoff | [expedited-change.md](expedited-change.md) | Urgent fix or urgent requirement: who invoked it, mitigation, what was shortened and by when it is completed, the decision owner's **risk-acceptance text** | `proof-kickoff`, `proof-qed` |
| Throughout | [working.md](working.md) | The Working, including where to resume unfinished work. Generated from the concept. | `proof-working`, `proof-kickoff` |
| Throughout | [pr-description.md](pr-description.md) | The five prompts for a PR or merge request. Platform integration is optional. | `proof-working` |
| Throughout | [openspec-config.md](openspec-config.md) | Rules block for `openspec/config.yaml` that aligns OpenSpec's proposal and specs with the Working. Only with the record format `openspec`. | `proof-working` |
| Build loop | [improvement-round.md](improvement-round.md) | The improvement **brief** (prompt), the ranked proposals, the developer's decisions, a tuning note | `proof-improve` |
| Build loop | [test-plan.md](test-plan.md) | Standalone test plan for when test work is handed over: intent, plan, environments and autonomy levels, gaps, runs | `proof-test-plan` |
| Build loop | [ai-check-script.md](ai-check-script.md) | Scripted AI-assisted check: steps, verdict criteria, evidence, permission manifest, known-outcome comparison, traces | `proof-test-plan` |
| Review loop | [review-round.md](review-round.md) | Verdict, findings, consequences, action and context. The reviewer brief lives in `proof-review`. | `proof-review` |
| Review loop | [scope-check.md](scope-check.md) | Diff-derived scope check, flags, and the short form for the record | `proof-scope-check`, `proof-review`, `proof-human-review` |
| Testing | [test-triage.md](test-triage.md) | Failures by class with evidence, proposed updates (marked when they weaken a test), record entry | `proof-test-triage` |
| Human review | [human-review.md](human-review.md) | The **review-request text**, where to focus, claims to verify, and the conclusion in the reviewer's own words | `proof-human-review` |
| QED | [rollout-and-acceptance.md](rollout-and-acceptance.md) | Accepted version and the checks covering it, rollout, observation, back-out and its limits, the decision | `proof-qed` |
| QED | [lessons.md](lessons.md) | Lessons by kind, proposed agent-instruction changes, follow-ups | `proof-qed` |
| QED | [adr.md](adr.md) | Lightweight architecture decision record for lasting knowledge | `proof-qed`, `proof-context-map` |
| Context Window | [component-map.md](component-map.md) | The one-page architecture map: components, connections, deliberate decisions, context gaps found in reviews | `proof-context-map` |
| Agent setup | [agent-instructions.md](agent-instructions.md) | Optional project instructions for the change skill | `adopt` step of the analyze skill |

## Where they go in a project

The command-line installer copies the documents of the change skill's steps to `docs/working-theory/templates/`. The `adopt` step of the [analyze skill](../../skills/analyze/SKILL.md) can also place the following integrations with confirmation.

| Template | Placement when adopted | Setting |
|---|---|---|
| `pr-description.md` | `.github/pull_request_template.md` or `.gitlab/merge_request_templates/Default.md`, merged into an existing template | settings › Document templates › PR/MR template |
| `adr.md` | the project's ADR folder, only if it has no ADR format yet | settings › Document templates › ADRs |
| `agent-instructions.md` | pasted into the agent instructions file, only on an explicit yes | settings › Lessons › Agent instructions file |
| `openspec-config.md` | its rules block merged into `openspec/config.yaml`, only on an explicit yes and only with the format `openspec`; a copy stays in the templates folder | settings › The Working › Format |

Keep project records, experiments and maps at the locations agreed in settings. Review differences before replacing a local copy.

## Adjusting

- **Change the format in the project copy.** Skills use the local copy where available and can fall back to their own prompts.
- **Briefs are prompts** ([reviewer brief](../../skills/change/steps/proof-review.md#reviewer-brief-adjust), `improvement-round.md`). Changing them changes what the AI does, so review those changes like code and check the review measures afterwards.
- **Texts addressed to people** (consent, invitation, prototype notice, risk acceptance) may need review by whoever owns data protection or legal wording.
- **Keep useful sections.** Remove unused prompts when no reader, control or retention rule depends on them.
- **Generated templates.** In the Working Theory repository, `make bundle` generates `working.md` and `sketchbook.md` from the concept.
