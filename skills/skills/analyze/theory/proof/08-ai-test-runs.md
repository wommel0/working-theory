[← Proof](README.md)

# AI test runs: letting AI execute tests safely

An AI that *executes* tests acts in a real system. Fully isolated test environments are often a luxury: shared development and QA systems have real integrations, shared data, and outbound connections. Everything the agent reads while testing (pages, data, messages) can contain instructions that hijack it. So the safeguards here are a precondition, not an add-on.

Read this before letting AI go beyond proposing test updates ([T1](#test-autonomy-levels)). The basics of testing along the change are in [testing](03-testing.md).

## Scripted AI test runs

The **script** states the preconditions, steps, expected observations, and the criteria for pass, fail, or unsure. The agent follows it, gathers evidence, and gives a verdict. It decides how to carry out each step against the current UI or data, never what the test is. A change to what a script checks is a review item, like any [test repair](03-testing.md#guiding-rules).

Run the test in an **isolated sandbox** ([T2](#test-autonomy-levels)), or in a shared environment only under the [T3 rules](#shared-environments-t3). Route all traffic through an **enforced network and MCP proxy** that denies access by default. Allow only the destinations and tools listed for this test case.

## Before replacing a manual check

- **Pick examples with known outcomes.** The [test function](README.md#roles) selects a correct result and a plausible failure for the behavior under test. For a customer lookup: the right record, and a convincing record for a different customer with the same name.
- **Run blind.** The test function keeps the expected verdicts while the agent runs the proposed script.
- **Count the misses:** how many known failures passed, how many correct results failed, and how often the agent was unsure.
- **The test function decides** with the owner of the manual check whether that is enough for the consequences of a miss. Keep the manual check if the sample is too small or the misses are unacceptable.
- **Keep it current.** Link the decision to the script and model versions, and rerun the examples when either changes. Once adopted, keep sampling pass verdicts from actual runs.

## Per-test-case permissions

Each test case carries a **permission manifest**, owned by the [test function](README.md#roles) along with the script: reachable hosts and ports, MCP servers and tools, test identities, data scope, and allowed write actions. It is versioned and reviewed with the test case and is part of the run's permissions, not a setting chosen at run time.

- **Permission changes require review.** An agent may propose the narrowest rule needed after a dry run or denied request. The test function must approve any expansion of permissions.
- **Enforced outside the agent's reach.** The agent can't change the proxy, the sandbox, or the manifest during a run, and can't approve its own proposals. Downstream systems still enforce what each test identity may do: the proxy limits *what can be reached*, not *what the identity may do there*.
- **A denial stops the test** with the result **blocked by policy**, a triage class of its own, separate from real defects and flaky runs. The agent reports the denial and doesn't look for a way around it.
- **Accepted cost:** after logic changes, some test cases stay blocked until the test function approves a permission change or the test is revised. That is intended: a denied request shows that the change's reach has changed, which is useful for review.
- **Defense in depth.** Combine isolation with least-privilege identities, synthetic data and a full trace of each run.

## Full trace for every run

Every AI-executed run stores what is needed to reconstruct and audit its verdict:

- script version, permission manifest version, environment, model and version, and the agent's instructions;
- the full LLM trace: prompts, responses, and reasoning where available;
- every tool and MCP call with its inputs and outputs;
- the proxy log, both allowed and denied connections;
- evidence such as screenshots and data excerpts, the verdict, and its rationale.

The trace makes a wrong verdict explainable. It lets people sample pass verdicts, investigate false passes, improve scripts and permissions, and spot overlapping tests. It holds whatever the agent saw, so it follows that data's rules ([data sent to AI tools](07-change-categories.md#data-sent-to-ai-tools)). **[decide per project]** Where traces are stored, who can access them, and how long they are kept.

## Shared environments (T3)

Shared dev or QA systems add a problem the sandbox doesn't solve: other people and processes use the same data at the same time. The proxy limits what the agent can reach; these rules limit what it does there.

- **Own data per run.** Each run creates the data it needs, tagged with its run ID, or works in a dedicated test tenant. It changes only data it created. Shared reference data and fixtures named in the manifest are read-only.
- **Clean up.** A run removes what it created, or the data expires. Leftovers stay findable by their tag, and a periodic sweep removes them. Cleanup runs with the test's permissions.
- **Don't rely on global state.** Counts, "latest" entries, or empty lists change while others use the system. Scope checks to the run's own data, using [relationship checks](03-testing.md#three-ways-to-execute-checks) where possible.
- **Check preconditions first.** If the environment isn't in the state the script expects, such as the wrong deployed version or a missing fixture, the run reports *unsure* with the reason instead of *fail*.
- **Expect more untrusted input.** Data in a shared system was written by people and other agents, so content that could hijack the agent is more likely there than in a sandbox.
- **Visible to the environment's owner.** The owner knows agents run there, each run's test identity shows its suite and run, and the owner can stop runs immediately.

## Safeguard categories

Answer these questions for each environment before authorizing a run.

| Category | Question to answer for the environment |
|---|---|
| **Isolation** | How isolated is the test environment? What else shares it? |
| **Identity and permissions** | Does the agent use dedicated test identities with least privilege? Do the systems themselves enforce authorization, rather than trusting the agent? |
| **Outbound effects** | Can the agent trigger anything that leaves the environment, such as emails, payments, external APIs, or messages to real users? Are these stubbed, sandboxed, or allowlisted? |
| **Data** | Is test data synthetic or masked? Is any real personal or business data reachable? |
| **Actions** | Read-only by default? Do consequential or irreversible actions need human confirmation? Are there budgets and rate limits? |
| **Untrusted input** | Is content read during testing treated as data, never as instructions? |
| **Observability** | Is the [full trace](#full-trace-for-every-run) stored for every run? Can the agent be stopped immediately? |

## Test autonomy levels

Choose separately who may read results, trigger runs, and edit tests. Within the team's decisions on access and test permissions, the [test function](README.md#roles) sets a level per environment or test suite. T2 and T3 build on T1, not T1+: running scripted tests doesn't require permission to apply repairs. T3 also needs the T2 safeguards, except that the [shared-environment rules](#shared-environments-t3) replace sandbox isolation. For every run, including a deterministic suite, consider the identity, environment, reachable data, and outbound effects.

| Level | AI may | Typical precondition |
|---|---|---|
| **T0** | Plan and write tests only; people or CI run them | None beyond normal review |
| **T1** | Triage results of deterministic suites (real defect, pre-existing, outdated test, broken locator or data, blocked by policy, flaky) and **propose** test updates. Nothing is applied without review. | Read access to results and logs |
| **T1+** | Apply low-risk repairs (locators, waits) directly. Anything that changes what a test asserts, or skips or deletes a test, stays a proposal. | A track record from T1: how many proposals were accepted unchanged |
| **T2** | Trigger approved suites and run [scripted tests](#scripted-ai-test-runs) in an **isolated** sandbox | Isolation, synthetic data, stubbed outbound effects, enforced proxy with per-test-case permissions, full trace |
| **T3** | Trigger approved suites and run scripted tests in **shared** dev or QA environments | The full safeguard set, the [shared-environment rules](#shared-environments-t3), action limits, confirmation for consequential actions |
