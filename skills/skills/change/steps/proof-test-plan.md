# Test intent and test plan

Use `intent` to update test intent or `plan` to draft a test plan when requested. Otherwise choose based on where the change stands.

**Settings:** The Working (record format) and Testing (test timing, suites, who reviews the plan, test autonomy levels).

**Document templates:** `test-plan.md`, `ai-check-script.md`.

Use the last decided test level for this environment when planning AI execution. A proposed increase is pending. Without a decision permitting execution, assign runs to people or CI.

This covers end-to-end, integration, and acceptance testing: whether the solution works as a whole. Unit tests are part of building and of the review criteria.

## Test intent

- **At kickoff:** what must be shown to work end-to-end for this change to be accepted? A few lines.
  - For a defect, the intent is the reproduction: a failing test or scripted check.
  - For a behavior-preserving change, the intent is "nothing changes".
- **When behavior changes**, update what needs to be demonstrated using the actual change and agreed intent.
- Write it with `proof-working test`. The test intent is kept current, not appended.

## Test plan when needed

A concrete test can suffice. Where a plan helps, start with one line per check, including the expected result and who runs it. Use Intent, the actual diff and affected components in Scope. Skip empty categories. Keep permissions, gaps and required evidence explicit.
- **In the Working's Evidence section** by default.
- **Standalone, with `test-plan.md`,** when test work is handed over: the test timing is after review or after deployment, or a separate QA function owns the tests.

| Part | Content |
|---|---|
| New tests | Behavior that needs a new check, and where it goes **[adjust: suites and paths]** |
| Changed tests | Existing tests the change invalidates, and what changes in them |
| Retired tests | Tests to remove, with the reason. Removing a test is a review item. |
| Manual or AI-assisted | Checks that stay with people, or go to scripted AI checks, and why |
| Regression of affected components | Checks for every affected component named in the Scope |
| Not tested / known gaps | What won't be checked, and why. It matters to the human reviewer as much as the results. |

**Choose how each check runs:**
1. **Deterministic tests wherever feasible.** Where data varies, first ask which relationships must hold on every run, such as a reply referencing its request, or a total matching its parts. Relationship checks stay deterministic.
2. **AI-assisted, scripted checks** where deterministic tests break for the wrong reasons: UIs that change in irrelevant ways, or judging whether a result is plausible. Only at the test autonomy level the environment allows (settings › Testing). The verdict is evidence, not truth. Draft each new one with `ai-check-script.md`: script, verdict criteria, permission manifest. The test function owns it and reviews it.
3. **Human checks** for exploratory testing, user expectations, and acceptance. Stable findings from exploration become scripted or deterministic tests.

**When tests are implemented and run** **[adjust]** follows the project's test timing pattern:
- **alongside the code** (default): written and run in the build loop;
- **after review:** the plan is handed to the test suite's owners;
- **after deployment:** updated and run in the development or QA environment.

Say who implements and runs what, so the next person can trace it.

## Rules

- **Check the coverage** with the code and affected components. Obtain required reviews, including the test function where applicable. AI critique is optional unless required.
- **Test repairs must not weaken tests.** Fixing a locator or a wait is fine. Changing what is asserted, removing an assertion, or skipping or deleting a test is a review item, never a silent fix.
- **Defects go back to building.** A real defect found in testing becomes a new iteration. A broken or outdated test is fixed as test work, not by changing the code under test.
