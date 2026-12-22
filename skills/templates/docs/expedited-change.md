<!-- Working Theory document template 0.2.0 · for proof-kickoff, proof-qed · from Proof v0.1.0, 07-change-categories.md › 4. Urgent fix, 5. Urgent requirement, Expedited paths. Keep it with the Working, or as a section of it. -->

# Expedited change: <change id>

Path: [urgent fix / urgent requirement] · Invoked by: [role, per the project's policy] · Date: [YYYY-MM-DD]

## Why expedited

[Urgent fix: the incident and its ongoing impact, with a link. Urgent requirement: the business need and its date: contract, regulation, opportunity.]

## Mitigation (urgent fix)

[Rollback / flag off / configuration / scaling] · Effect: [impact ended at …] · Limits: [what a rollback can't undo, such as data migrations or messages already sent]

## What was shortened

List only the work the chosen path actually shortens. The person authorized to accept this version authorizes each deferral and accepts its remaining risk. For urgent fixes that can be the named on-call authority. Obtain the check owner's agreement when another function owns the check. Verify the minimum safeguards and approvals due at this stage.

| Normally | This time | Authorized by | Remaining risk | Due by | Owner | Done |
|---|---|---|---|---|---|---|
| Review at the profile's level | Focused review of the fix and scope, AI only if applicable | | | [date] | | [ ] |
| Complete Working | Minimal record: incident link, reason, scope check, what ran | | | [date] | | [ ] |
| Full test plan | Reproduction test, plus a regression check of the critical path | | | [date] | | [ ] |
| Reproduction test kept | | | | [date] | | [ ] |
| Post-incident review, lessons fed back | | | | [date] | | [ ] |

A second person looked at the change: [role, or owner review with the solo setting] · Version accepted by: [decision owner or on-call authority] · Production deployment approved by: [role, link]

## Risk acceptance (urgent requirement with reduced checks)

[Only if checks were shortened, not just waiting. The decision owner, often the business owner who wants the speed, accepts the extra risk:]

> I accept the additional risk of releasing <change> with <checks shortened> until <date>, when they will be completed. — <decision owner>, <date>
