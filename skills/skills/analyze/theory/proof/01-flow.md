[← Proof](README.md)

# Proof as a guided practice

Start at the question that matters now. The sequence and techniques are optional. The [guarantees](README.md#where-enforcement-lives) apply wherever their triggers are present, including outside this guide. Capture answers in the [Working](04-working.md), including existing tickets, PRs and checks.

## Kickoff

**What would make this worthwhile, and how could we tell?** A ticket and an example may already settle this. A failing test can be the clearest statement of a defect. It usually helps to settle intent early. Where the answer is disputed, ask the decision owner or try a contained [Sketch](../sketch/README.md). Acceptance requires an agreed outcome to check against.

- Identify boundaries and likely effects, including callers, providers and configuration. Look up [special cases](07-change-categories.md) when they change what is allowed or needed. Automation gets its initial intent and limits from its approved definition.
- Offer a plan when it helps someone learn, coordinate or compare options. Skip it when a clear request suffices. Coordinate shared contracts early enough for others to influence them.
- Use Intent and Scope for the result. A ticket can describe the work but cannot authorize a permission change. Check clearance before sending its contents to an agent.

## Build loop

**What is the cheapest useful check on the next change?** Try it, write a test, pair with a colleague, or delegate bounded work. A fresh [improvement round](../sketch/README.md#the-ai-improvement-round) can help when stuck. Choose the amount of explanation and feedback.

- Keep work small enough to assess, but large enough that its owner can judge the result. Split by independently verifiable behavior when the next reader cannot reasonably review the whole. Watch the queue.
- Pause before exceeding authority or changing agreed scope. Take contested behavior to its owner. An agent may edit protected configuration only on a specific authorized request, with independent review or, with the [solo setting](05-profiles.md#when-one-person-does-everything), the owner's own. It cannot change the rules to pass its own checks.
- Record decisions that change intent, constraints or checks while the reasons are fresh. In [Current state](04-working.md#continuing-without-the-author), separate agreed next steps from proposals. Skip routine iteration notes.
- **Cap repeated fixes.** For interactive work, three failed attempts at one cause is a useful prompt to change approach or seek help. Unattended steps require an enforced limit and a fallback owner. At the limit stop, preserve evidence and hand back.

## Review loop

**What could make us wrong?** Compare actual scope with agreed scope and inspect the effects beyond the changed lines. A deterministic test, a person inspecting the implementation, compatibility evidence or a focused AI critique can answer different questions. Use the combination that covers the reach and all applicable controls. A separate AI round is optional unless a rule or accepted automation class requires it.

**Default review criteria.** Consider functional correctness and edge cases, adequate tests including regressions and changed assertions, unintended effects, maintainability and security. A change to an access rule, for instance, needs evidence that intended users still have access and excluded users remain excluded.

**When using AI.** Choose for the question, context and demonstrated performance. A fresh session, a stronger model or another family may help. None guarantees independence. Check data clearance first. Link the reviewed revision, any local work included and a short [context statement](02-context-window.md#the-context-statement). Assign missing checks to someone with access. Unattended merges must satisfy their own stricter [conditions](05-profiles.md#merging-without-a-person).

**Handle material findings.** Verify claims that could affect acceptance. A confirmed defect against intent, broken requirement, unauthorized change or security issue blocks acceptance until resolved. A credible uncertainty affecting a required check stays pending even if the reviewer cannot reproduce it. Name who can settle it. Keep confidential details in the restricted channel. Revisit scope for unexpected effects.

Fix the cause, or reject a finding with evidence. Link material decisions and any authorized deferrals. Leave minor suggestions in their threads. A severity change cannot waive a requirement.

**Close the loop.** For each required reviewer, record the question and version covered. Use pass for completed work with no blocker, fail for a blocker and pending for missing or incomplete work. Obtain updated required verdicts after relevant fixes. Repeat affected checks and those mandated by policy. If the head or base changes, including a clean merge, assess the combined result. Reusing earlier evidence or approval needs the decision owner's recorded reason, where policy permits ([QED](#qed)).

## Human review

**What deserves my attention? What could still be wrong? What decision do you need from me?**

An early request for design advice can expose a risky assumption before anyone writes code. State explicitly when asking for acceptance of a specific version. Advice can never stand in for approval.

**Shared convention.** Make the outcome, the most consequential failure to investigate, the change, evidence and gaps easy to find in the review request. Existing fields and links count.

**Recommended practice.** Try showing gaps before any model verdict so the reviewer can form an independent view. The reviewer can challenge the framing, inspect the actual scope and follow the risk into code, tests or a running system. Cover any mandatory reading and missing context. Return unexplained work to its author.

For example, “Can an older client still complete checkout during rollout?” directs attention to a deployed client and a compatibility test. Checking a convenient unrelated claim would miss the risk.

Capture the reviewer's own conclusion and remaining concerns in the review thread or Decision. An agent may assemble the material but cannot supply that judgment.

**Say who looked.** Name each review as a person's, the owner's, AI only or none. A green review mark hides the difference, and many agent-written changes are reviewed only by other agents.

### Explain it back

**Could the owner explain this change without the agent?** Reading a good summary feels like understanding. Try it before accepting a consequential change, above all when an agent wrote it or [one person does everything](05-profiles.md#when-one-person-does-everything).

1. Say in your own words what changes and why it works.
2. Pick one changed input or failure and predict what happens.
3. Compare with the code or a test.

For example: “If the provider answers after 70 seconds, the worker has already sent the booking again.” If the prediction is wrong, look there next. If nobody can make one, simplify the code or bring in someone who can. An agent can ask the question and check the answer, best before it explains anything.

This is a recommended practice. Skip it for small changes. Don't score people or record how they did.

## QED

A person accepts the result and its remaining risk, for a specific version.

- **Account for every expected check.** Compare required behavior, scope, reviews and approvals with what actually ran on the candidate. Missing, blocked, failed or uncertain results never count as passed. Missing evidence rules out a low grade.
- **Required means required.** A required check passes, and an approval is granted, by the stage where it is due. Only the decision owner can omit an expected discretionary check, one that the Working, a plan, a reviewer or the adopted profile named for this change without making it required, and must record why. A check the adopted profile requires is a required check. Optional techniques never selected need no waiver. A required check is deferred only under the [expedited path](07-change-categories.md#expedited-paths) that authorizes it, or as a [base-failure exception](03-testing.md#guiding-rules) when the base already fails it, each with an owner and deadline. It stays open until its result is recorded. The category's safeguards, mandatory approvals, and the conditions for [merging without a person](05-profiles.md#merging-without-a-person) still apply.
- **Acceptance includes the way out.** Match rollout, observation and recovery to the effects. For a UI edit, “standard deployment, monitor support reports, on-call can halt and revert” may suffice. Cover compatibility and irreversible effects where relevant.
- **Bind the decision to the version.** If the base, head or artifact changes, reassess the combined result. The decision owner can record why existing evidence and approval still cover it only where policy permits and conclusions are unaffected. Otherwise obtain fresh results and approval. Preserve earlier decisions.
- **Separate acceptance and release.** Apply [production authorization](05-profiles.md#production-authorization) to what ships. One record can establish both if the person has both authorities. A new digest requires explicit coverage. Recording approval must leave the approved artifact unchanged. The team agrees where to find that approval, for example on the host or in the deployment record.
- **Offer lessons.** A repeated correction might warrant coaching, a regression test, a change to shared instructions or simply a personal preference. Update shared guidance when the team relies on it. Keep lasting decisions where future work can find them. Revisit the practice at a [regular review](../shared.md#regularly-simplify-the-way-of-working).
