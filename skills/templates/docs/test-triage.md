<!-- Working Theory document template 0.1.2 · for proof-test-triage · from Proof v0.1.0, 03-testing.md › Guiding rules (diagnose and propose), 08-ai-test-runs.md › Test autonomy levels. Proposals are reviewed against the test intent and applied by a person or a separate step. -->

# Test triage: <suite or run>

Run: [link] · Environment: [ ] · Candidate revision: [ ] · Candidate's base and comparable run: [SHA and link, or unavailable] · Test autonomy: [T1 / T1+ / T2 / T3] · Triaged by: [model], [date]

For AI-executed checks, link the full trace and record the permission manifest version.

## Failures

| Test | Class | Evidence | Proposal | Weakens the test? | Status |
|---|---|---|---|---|---|
| | real defect / pre-existing / outdated test / locator or data / blocked by policy / infrastructure interruption / flaky / unsure | [run link and file:line, optional cleared excerpt; for pre-existing, matching failure on exact base] | [back to building / pending base fix or exception / update / repair / stabilize / ask] | yes / no | pending / proposed / applied (decided repair permission) / accepted / rejected |

Re-runs: [job, reason and result, or "none"]. Rerun a failed job at most once, only if it stopped before testing or failed on something the change leaves untouched. Link both runs. For a confirmed infrastructure interruption before testing, a complete pass on the same candidate under comparable conditions supplies the missing evidence. Keep unexplained interruptions and failed tests open. A test that passes after failing may be flaky.

## Proposed updates

[One diff per proposal, each with its reason and the test intent it serves. Mark every proposal that changes or removes an assertion, skips, deletes, or loosens a test: those stay proposals at every level.]

## Blocked by policy

[Denied request, with test case and manifest version → widening requested from the test function: yes / no]

## Entry for the Working

```text
<date> · <candidate, environment and run link> · Ran: <…> · Result: <…> · Failures: <defect and linked fix / pre-existing with base link and pending required result / test fixed / infrastructure interruption and replacement run or pending / blocked pending authorized resolution / flaky>
```
