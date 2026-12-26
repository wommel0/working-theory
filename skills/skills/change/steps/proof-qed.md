# QED readiness and decisions

Use the change identified in the request.

**Settings:** Human review and acceptance, Roles and The Working. Consult applicable controls, automation and expedited paths for the requested stage.

**Document templates:** `rollout-and-acceptance.md`, `lessons.md`, `adr.md`, `expedited-change.md`.

**Answer the decision requested.** For “can we accept?” or “can we release?” inspect read-only. Report the candidate, what the evidence establishes, any blocker and who can take the next step. If nothing blocks the decision, say it is ready for the authorized owner. Keep later conditions separate. For an early project (settings › Building › Maturity), list known limits and what nobody has judged yet. They don't block acceptance if the owner accepts them. No extra form, skill run or review round is due merely because this skill was used.

## Check the candidate

- Identify the actual base, head or artifact and included local work. Compare the diff or artifact inventory with intent, dependencies and applicable controls. Use existing scope evidence or inspect directly. Flag inaccessible scope.
- Compare expected checks and required reviews with results for that version. Distinguish an absent result, a known failure and changed content. A base commit can precede tested local edits. Matching hashes cover only the named files. For a mismatch, inspect what changed, including assertions, and explain its effect or identify the unresolved question.
- Say who reviewed this version: a person, the owner, AI only or nobody. An AI pass never fills a place that calls for a person.
- For a consequential change, offer the owner the [understanding check](../SKILL.md#understand-before-accepting) before they decide. Skipping it blocks nothing.
- When behavior is ambiguous, trace one example through to what a user sees. Check whether labels and units still describe the result.
- Hold for unresolved material findings, inadequate coverage or required checks or approvals missing, pending, blocked or failed when due. Require independent owner review for protected changes and other reviews where due. With the solo setting (settings › Roles), the owner's own review of this version counts instead. Record it as owner review. The decision owner may omit an expected discretionary check with a recorded reason.
- Invoking an expedited path defers nothing by itself. For each required check left pending, verify that the decision owner or designated on-call authority authorized the deferral for this version and accepted the risk. Obtain agreement from any other function that owns the check. Record the approvals, risk, follow-up owner and deadline. Binding safeguards and approvals remain due.
- For individual acceptance where policy permits, a base-failure exception also applies if the exact base failed the same check in the same way under comparable conditions. Record both results, the decision owner's approval, the check owner's agreement, remaining risk, a fix owner and deadline.
- Reassess the combined result after a base, head or artifact change. Record which evidence still applies and why. Only the decision owner may carry approval forward where policy permits, prior coverage includes this candidate and conclusions hold. Otherwise obtain fresh results and approval.

## Apply the relevant conditions

**Acceptance.** Identify who can accept this version and remaining risk, and the merge or promotion that commits it. A pre-acceptance test branch or environment needs a gate that keeps unaccepted candidates out of delivery and production. For runtime effects, check rollout order, version compatibility, activation, observation and recovery as applicable. Link the authority for the stop and recovery actions, and record any irreversible effects.

**Release.** Verify acceptance and explicit production approval for the actual candidate and environment by a person independent of the author and, for bot builds, the automation owner. With a decided solo setting (settings › Roles), the owner's explicit approval suffices unless an outside obligation applies. Verify any other policy-authorized alternative at release, including scope and expiry. Otherwise the default applies. Stricter obligations stand. Unclear authority blocks release. One decision can cover both stages with both authorities. A rebuild requires a hold on affected stages, checks of live versions, compatibility and recovery, and explicit coverage of the new digest.

**Unattended acceptance or merge.** Apply this when the change can be committed without a person accepting this version. Check all effective gates, including any required human decision. Verify the approved class, owner, fallback, trigger, enforcement, limits, review date and sampling. Require low grade, eligible actual differences, no protected or always-read area, all required results on this candidate, tests covering changes without weakening and independent back-out. Source and dependency merges require AI review covering reach and passing required verdicts. Only unchanged-source rebuilds with unchanged instructions may substitute the class's input, package, scanner and test evidence. Any gap, failed criterion or exhausted retry limit returns control to a person.

## When asked to finalize

- Record only actual decisions by the authorized owner or coverage by a valid class. Otherwise keep acceptance pending. Preserve version, date, authority, evidence, remaining risk, recovery, release status and earlier decisions. Link the shared record and follow-ups. Record approval outside the approved artifact so its identity stays intact.
- Offer a lesson only if it changes future work. Suggest a regression check, a lasting decision in project docs or a team instruction for independent review. Ask before publishing or creating tickets.
