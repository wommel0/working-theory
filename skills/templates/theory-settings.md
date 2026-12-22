<!-- theory-settings: v1 -->
# Working Theory settings: <project>

Source: <this file, or the central settings file and its version>

Start with applicable shared rules, clearance, roles and the Working's location. Add project-specific settings only as they are needed. Link existing decisions and review changes like agent configuration. In a multi-repository solution, keep a versioned copy of shared decisions where each skill runs. A local copy can tighten a shared rule.

Mark permissions **decided** with the role or person and date. A proposed permission leaves the current decision or restrictive default in effect. Skills use their defaults for missing optional settings. Preserve any stricter organization or project requirement.

Installed templates: <names> · template version 0.2.0 · <YYYY-MM-DD>

## Shared expectations

| Organization rule and owner | When it applies | Required outcome or evidence |
|---|---|---|
| | | |

| Team control or convention | How it is enforced or where it lives | Owner or reader |
|---|---|---|
| | | |

Use the individual's current preferences within these limits. At an existing team review, check which practice could shrink and whether the change moves work to someone else.

## Data sent to AI tools

Name the approved tool and workspace, source and environment, and whether fresh sessions or subagents are included. Empty clearance means use only a cleared summary or ask for one. The daily and standalone skills apply this policy.

| Material | Cleared for | Status |
|---|---|---|
| This repository's code and history | | |
| Related repositories | | |
| Ticket and requirement text | | |
| CI results and logs | | |
| Production logs, incident data, personal data | | |
| Confidential work | | |

## Roles

| Role | Owner | Status |
|---|---|---|
| Decision owner (acceptance) | | |
| Release owner (deployment, stop and recovery) | | |
| Test function | | |
| Exploration decision owner and handover | Developer in solo Sketch. Name the decision owner for shared exploration when applicable. | |

**Independent review:** <available (default) / not possible, solo project> · <decided by, date>. With the solo setting, the owner's own review of the actual change replaces every independent or second-person review named in these settings and in the steps, including production approval. Records say "owner review". An agent can't approve or turn this on. Outside obligations still apply. The setting ends when a second person joins.

Name other owners when the selected practices depend on them, including independent reviewers and automation fallback owners.

## The Working

Use the existing PR or ticket by default. For repository records, name the location and usual entry point. Keep the five answers in existing fields where possible. If useful, record the ticket key pattern or Sketchbook path (default `docs/explorations/<YYYY-MM>-<slug>.md`).

Default format is plain Markdown. For OpenSpec, record the chosen version and project root or store. The Working is the active change folder or its dated archive, plus the linked PR or release decision. Follow `proof-working` for artifact locations and `proof-qed` for archive checks.

## Building

**Maturity:** <early or production, per area if they differ> · <decided by, date>. Early means nobody outside the team relies on it yet. Changes need sound structure, tests for the rules that matter and a list of known limits. Polish, compatibility and rollout plans can wait. Production means people or data depend on it. Without a value, anything that may have users counts as production.

Capture consequential decisions by default. Split a change when a reviewer cannot assess it in one sitting, but keep it large enough that its owner can judge the result. The default suggestion is three repair attempts per cause. Unattended steps require a decided cap and fallback.

Protect CI, hooks, ownership, secrets, permissions and agent configuration, including instruction files, skill and tool settings, and OpenSpec configuration and schemas. List any extra protected paths here. Changes to protected paths or host controls require a specific authorized request and independent owner review, or the owner's own review with the solo setting under Roles. Keep required controls in force.

## Context Window

Use the current map or project guide. As needed, link related checkouts, deployment configuration, contracts and earlier Workings. Record permission for any running environment before access.

## AI review

Use a cleared fresh reviewer when requested or required. List any always-read areas, additional criteria and the approved channel for confidential findings. Public records carry only permitted status and ownership. Unattended source and dependency merges require passing AI review covering the reach.

## Testing

Record suites, environments and timing when they matter. Where integration testing precedes acceptance, name the test boundary and the protected merge or promotion that commits the change. Default to T0 for execution and T1 for triage of cleared CI results. Execution, triggering runs and direct repairs require a decided level for that suite and environment.

For a pre-existing failure find evidence for the same check on the candidate's actual base revision. See `proof-test-triage` for re-runs and `proof-qed` for authorization of pending checks.

## Human review and acceptance

Verify consequential claims, protected areas and coverage gaps. Separate peer review applies where risk or policy requires it. Record acceptance against the candidate. Risk grades are optional for individually accepted changes.

Explicit approval for the candidate and environment is required for production. The default approver is independent of the author and, for bot-built releases, the automation owner. With the solo setting under Roles, the owner approves. Record any authorized alternative and its expiry under Automated steps. Name observation, stop and recovery authority for runtime changes.

## Automated steps

Default: none. Where applicable, link the decided policy. Record its eligibility, scope, trigger, identity and permissions, required evidence for the candidate, enforcement, retry limit, owner, fallback and review date. Keep release approval separate. An unattended merge needs a low grade from the actual changes and every required result for the candidate. The merge actor must enforce that gate.

## Document templates

Default: `docs/working-theory/templates/`. Keep the existing PR/MR and ADR formats where they suffice.

## Lessons

Keep lasting decisions in the architecture map or ADRs. Record effective agent instruction paths when the team relies on them.

## Change categories and expedited paths

Use applicable incident or release policy for production mitigation. For an expedited path, record who may invoke it, who can authorize each deferral, the remaining risk, owner and deadline. Binding safeguards and approval requirements remain in force.

## Profile

Name the profile and area where it guides choices.

## Sketch

Record a time box (default one day), approved audiences and retention. Name where sketches live (default: a `sketch/<slug>` branch when the question needs the product, otherwise `prototypes/<slug>/`), where a prototype may be hosted and who may open it (default: only locally). Shut down shared prototypes when the exploration closes.

## Measures

Record the question, measure, sampling rule and review date when running a trial.
