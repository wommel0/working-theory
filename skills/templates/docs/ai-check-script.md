<!-- Working Theory document template 0.1.0 · for proof-test-plan · Proof v0.1.0, 08-ai-test-runs.md › Scripted AI test runs, Before replacing a manual check, Per-test-case permissions, Full trace for every run. Adapt the format to your sandbox and proxy. The test function reviews changes to assertions or permissions. [adjust] -->

# AI-assisted check: <name>

Script version: [ ] · Permission manifest version: [ ] · Owner: [test function role] · Status: [draft / reviewed / adopted] · Replaces manual check: [name / none]

The script says what the test is. The agent decides only how to carry out each step against the current UI or data.

Run at the level approved for this suite and environment. Use an isolated sandbox at T2. A shared dev or QA environment requires T3 and the safeguards below.

## Purpose

[The behavior this checks, in one or two lines.]

## Preconditions

Checked first. If one isn't met, the verdict is **unsure**, with the reason.

- [deployed version, feature flag state, required fixtures, test identity available]

## Steps

1. [action] → expected observation: [what should be seen]
2. …

## Verdict

- **Pass** when: […]
- **Fail** when: […]
- **Unsure** when: [the evidence doesn't settle it, a precondition fails, or a step is ambiguous]. Unsure goes to a person.
- **Blocked by policy** when the proxy or sandbox denies a request. The run stops, reports the denial, and does not look for a way around it.

## Evidence to collect

[screenshots of …, data excerpts of …, response codes, …]

## Permission manifest

Enforced outside the agent's reach (sandbox and proxy, deny by default). The agent can't change it during a run. Widening anything here needs approval from the test function.

```yaml
# illustrative format [adjust]
version: 1
hosts:
  - host: app.test.example.internal
    ports: [443]
mcp:
  - server: browser
    tools: [navigate, click, type, read_page, screenshot]
identities: [test-user-checkout-01]
data_scope:
  writable: data created by this run and tagged with its run ID
  read_only_fixtures: [catalog-basic]
write_actions: [create order in test tenant]
outbound: none (email and payment stubbed)
```

## Shared environments (T3 only)

- **Own data:** created per run, tagged `<run id>`, cleaned up by [the run itself / expiry].
- **Scope of checks:** limited to the run's own data; no global counts or "latest" entries.
- **Owner's control:** the environment owner knows, and can stop runs: [how].

## Before replacing the manual check

Run the cases blind. The test function keeps the expected verdicts and compares them with the agent's verdicts after the run.

| Example | Expected verdict (kept by the owner) | Agent verdict | Match |
|---|---|---|---|
| [correct result] | pass | | |
| [plausible failure, e.g. right name, wrong customer] | fail | | |

- **Results:** known failures passed [x] of [y] · correct results failed [x] of [y] · unsure [n].
- **Decision:** [keep the manual check / adopt], by [owner], on [date].
- **Versions:** script [ ] · model [ ]. Rerun these examples when either changes.
- **After adoption:** [who samples pass verdicts and how often].

## Traces

Each run's full trace is stored at [location] for [retention], readable by [roles]: script and manifest version, environment, model, prompts and responses, every tool call, the proxy log, evidence, and the verdict with its rationale.
