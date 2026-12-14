[← Proof](README.md)

# Testing: end-to-end verification along the change

This file covers **end-to-end, integration, and acceptance testing**: whether the solution works as a whole. Unit tests are part of building and covered by the [review criteria](01-flow.md#review-loop).

AI helps in three ways. **Planning** tests along the change and **writing and maintaining** test code are low-risk and usable broadly today. **Executing and judging** checks is promising but needs the safeguards in [AI test runs](08-ai-test-runs.md).

**Default direction.** Details depend on the project, but a good default is:

1. **AI writes deterministic tests wherever feasible.** It is the safest use and covers most regression needs. Where the underlying data changes, [relationship checks](#three-ways-to-execute-checks) and seeded or synthetic data partly solve it.
2. **Try scripted AI checks on cases people now run by hand,** in an isolated sandbox ([T2](08-ai-test-runs.md#test-autonomy-levels)) with [per-test-case permissions](08-ai-test-runs.md#per-test-case-permissions). Check the verdicts against [known outcomes](08-ai-test-runs.md#before-replacing-a-manual-check) before relying on them.
3. **People own exploratory testing** and checks that still need human judgment. Stable findings become scripted or deterministic tests.

## Test intent grows with the change

Start with the behavior that would make the change acceptable. A failing example, a contract or a sentence in Intent can do this. For a behavior-preserving update identify what must stay the same. Revise this understanding when the work changes.

Choose the least work that gives credible evidence for the reach. For a wording fix a preview and existing behavior check may suffice. A migration can require a coordinated test plan covering new, changed and retired tests, regression across components and recovery. Have the people relying on that plan examine it. A separate document is optional unless required by policy or needed for a handover.

## When tests are implemented and run

This depends on how the project works **[decide per project]**:

| Pattern | Typical setup |
|---|---|
| **Alongside the code** | Tests live in the same repository and are written and run during the build loop |
| **After review** | A standalone test suite is updated once the change has passed review |
| **After deployment** | Tests are updated and run once the change is in a development or quality environment |

Run the later checks on the candidate before the merge that commits the change. If validation needs a deployed candidate, use a named test branch or environment with a control that prevents unaccepted candidates reaching the delivery branch or production. An integration merge into that test branch can precede acceptance. Name the protected merge or promotion that commits the change, and require acceptance there for the tested candidate. Tests first run after production release inform rollout and recovery decisions.

Make implementation and results traceable in Evidence. If a test detects a defect, fix the behavior. If the test itself is outdated, explain the new expectation and review any weakened or removed assertion.

## Three ways to execute checks

| Way | Best for | Weakness | AI's role |
|---|---|---|---|
| **Deterministic automated tests** | Stable behavior with controlled data; regression safety in CI | Brittle against irrelevant UI changes, timing, and changing data, which causes false failures and upkeep | Writes and maintains them; proposes repairs for broken locators, waits, or test data |
| **AI-assisted checks** ([scripted](08-ai-test-runs.md#scripted-ai-test-runs)) | Where deterministic tests are brittle: UIs that change in irrelevant ways, data that legitimately varies, judging whether results are *plausible* rather than identical. Typically the cases people used to run by hand. | Not deterministic; the verdict itself can be wrong; needs a running environment and [safeguards](08-ai-test-runs.md) | Follows the script, observes, judges, and reports evidence and the full trace |
| **Human checks** | Exploratory testing, user expectations, usability, product sense, acceptance | Slow and costly | Suggests where to explore, prepares scenarios and evidence, drafts scripts from findings; the human judges |

**Choosing a check for varying data.** First ask which relationships should hold on every run, such as a reply referencing the original request, or a total matching its parts. Those checks stay deterministic when the data changes. Use an AI-assisted check where the question needs judgment, such as whether a reply actually addresses the request; it collects the evidence, explains its assessment, and flags an uncertain result for a person. One scenario can use both.

Anything a check sends is an outbound effect and needs sandboxed or allowlisted targets. Anything it receives is untrusted input that can carry injected instructions.

## Guiding rules

- **Explore, then lock in.** Deterministic where possible, AI where deterministic tests break for the wrong reasons. When an AI-assisted check or exploratory testing finds something stable and important, turn it into a scripted or deterministic test.
- **An AI verdict is evidence, not truth.** An AI-assisted check reports what it did, what it observed (steps, screenshots, data excerpts), and why it judged pass or fail. *Unsure* is a legitimate result and goes to a person; until they settle it, it counts as pending. The checker itself can be wrong, and a faulty checker can make results look far better than they are.
- **Preserve what the test checks.** AI may repair a locator or a wait, and apply the repair directly only where the [test autonomy level](08-ai-test-runs.md#test-autonomy-levels) allows. Review changes to assertions and any skipped or deleted tests. Apply the same rule to AI test scripts.
- **A failure belongs to the change until shown otherwise.** Classify it as pre-existing only when the candidate's actual base revision fails the same check in the same way under comparable conditions. Link the base and candidate results. A required check that fails on the base stays pending for this change. Fix the base first or, where policy permits individual acceptance, record a [base-failure exception](01-flow.md#qed) with the decision owner's approval, the check owner's agreement, a fix owner and a deadline.
- **Keep both runs.** Retry a failed job at most once, only if it stopped before testing or failed on something the change leaves untouched. After a confirmed infrastructure interruption before tests began, a complete passing run on the same candidate under comparable conditions supplies the missing evidence. Leave unexplained interruptions open. A passing retry after a test failed flags possible flakiness and leaves that failure open. Policy denials require authorized resolution.
- **Diagnose and propose before applying.** A safe first stage, useful well before AI is trusted to change tests: the AI sorts failures into real defects, pre-existing failures, outdated tests, broken locators or data, runs blocked by policy, and flaky runs; explains each with evidence; and drafts the update. A person or a separate step reviews it against the test intent and applies it. Separating proposing from applying removes the pull toward making tests pass. A reviewer from another model family can check each proposal for weakened assertions first.

Before relying on an AI verdict, [check the script against known outcomes](08-ai-test-runs.md#before-replacing-a-manual-check). Include plausible failures and keep sampling passes.

## Testing in the Working

Keep the test intent in Intent. Link relevant plans, runs and unresolved gaps from Evidence. The CI history can supply the detail.

Each run notes the environment, what ran, the result, and how failures were handled: infrastructure interruption (link the replacement run or mark pending), real defect (back to building), pre-existing (the base fails the same way), test fixed, blocked by policy (pending an authorized decision on the permission; the reach may have changed), or flaky. AI-executed runs link to their [full trace](08-ai-test-runs.md#full-trace-for-every-run) and name the permission manifest version. **"Not tested / known gaps"** is stated explicitly; for the human reviewer it matters as much as the results.
