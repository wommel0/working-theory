[← Proof](README.md)

# The Working

**Write down decisions the code doesn't show yet.** Say who decided, why it matters and which ideas are still proposals. The Working lets a colleague pick up or judge a change without reconstructing the conversation. A PR with links to the ticket and checks can be the whole thing. Use a separate file only if it helps the next reader or a policy requires it.

## What to capture

Use the same reading order in the team's shared tools. A five-line [wording fix](examples/napkin-wording-fix.md) and a [cross-component API change](examples/rigorous-api-change.md) answer the same questions at different depths.

| Section | What the reader needs | Often already available |
|---|---|---|
| Intent | Why does it matter, what will change, how will we know it worked? | Ticket, example, test, Sketchbook |
| Scope | What actually changed, what relies on it, who set the constraints and why? | Diff, artifact comparison, contract, design decision |
| Current state | Where can I safely resume, what is blocked and who can act next? Which proposals still need a decision? | Shared branch, draft PR, deployment state |
| Evidence | Which checks matter, what ran on this version, who reviewed it (a person, the owner, AI only or nobody), what did they see and what remains uncertain? | CI results, QA report, review threads |
| Decision | Who accepted which version and risk, what follows and how will it be released or recovered? | Approval, policy, release plan, follow-up |

One sentence or link can cover a section. A field in the host counts. Use a stable label when people or tools look it up. Pending, failed, blocked, skipped and unknown are distinct from passed. Say explicitly when a decision is still pending.

## Continuing without the author

**If the author became unavailable tomorrow, could someone else safely continue the work?** When others depend on open work, keep a reachable version and a next step visible. Refresh on a material change, pause or transfer, including when automation stops. Call out local-only work and failed approaches worth avoiding. A handover passes on context and never grants permissions.

When two interpretations seem plausible, give one example that tells them apart. For a threshold, show what happens at the boundary. For local work, say whether a checkout contains the fix and which copy passed the checks. If you cannot tell, leave that fact open.

For example, a handover note for a dashboard warning about approvals that have waited too long:

> **Agreed** — Lena wants a warning from 30 minutes (29 off, 30 on). No database migration. Counting only recent approvals would hide the oldest ones.
>
> **Local work** — The controller edits are missing from the base commit. The author needs to share them. Tests passed with those edits. The SQL has never run against Postgres.
>
> **Next** — Add the warning. Try two open approvals from yesterday and no waiting runs in the last hour. Can a reader tell which number covers which period?
>
> **Proposed** — Change the existing tile from waiting runs to all open approvals. Leave its meaning unchanged until the owner decides.

Use these details in the existing Scope, Current state and Evidence fields where useful. Keep agreed work moving while an independent proposal is open. Naming a requester or a source for a constraint gives no authority to accept or release the change.

Try starting from the usual entry point without knowing the change ID. Can a colleague find the current record by topic, reach the work and tell which checks still apply? One link from a README, team board or guide can close a discovery gap. Keep changing status in the record.

**When picking up work:**

1. Find the current record and the version it describes.
2. Compare that shared version with any local edits, and note which copy the recorded checks ran on.
3. Separate agreed next steps from proposals. Confirm with the decision owner before acting on a proposal.
4. Check the next step against the implementation, then take over the Owner field. The handover gives you context, not the previous owner's permissions.

For example, the [automated dependency update](../../examples/shipping-hub/workings/conn-notices-88-auto-update.md) could have shown its blocked state like this.

> **Blocked · conn-notices #88 · 4c2a77… · Yusuf**
> CI #3310 shows bare URLs turning into links. Updating the snapshot would hide a behavior change. Automation stopped. Yusuf can try disabling automatic linking and rerun the unchanged snapshot.

## Principles

- Keep the current view accurate. Replace stale next steps. Keep consequential decisions, reasons, findings and required evidence in their original history, linked to the version they cover. Correct earlier decisions visibly.
- Omit the play-by-play. Use an iteration log only when it solves a real coordination or traceability problem. Personal notes, prompts and abandoned drafts can stay private.
- Generate mechanical facts from the source. The author checks the meaning. The decision owner supplies the decision. An agent may draft a summary, never an approval.
- Keep the record cheaper to read than what it replaces. Put the consequential question and gaps where a reviewer can see them.

## Where records live

Keep a single entry point next to the change. Across repositories, choose one home and link it from each PR. Keep shared contracts, the component map and lasting decisions where affected teams can find them. A central index can link to the rest.

Settings that tools in every repository must read need one owner and one source. Give each repository whose tools rely on them a reviewed copy that names its source and version, because a session or CI job may have only that checkout. A copy may add rules for its own components or tighten shared ones, never relax them. Change the source and sync the copies.

For an index, reuse available metadata for type, ID, components, owner, status, date and source. Derive fields from the host or manifest where possible. List affected components explicitly when repository defaults miss them. Test that a colleague can find the change from each affected component. Carry access controls through to the index. Keep sensitive content out of general records and uncleared tools.

## Using the template

Start with the [five prompts](templates/working.md). Keep a team's existing headings if they work. There is no need to reformat closed records.

Add detail only where needed. A coordinated release may need a compatibility matrix, an expedited fix needs the authority and deadline for deferred checks, and regulated changes may require retained sign-offs and requirement IDs. A team using OpenSpec can point to its proposal, specifications, design and tasks from the same five sections.
