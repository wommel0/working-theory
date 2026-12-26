# Interview question bank

Pick from this bank. Don't ask everything:
- Skip what the scan or the walkthroughs already observed. Show those findings for confirmation instead.
- Prefer the questions whose answers would change a recommendation.

The **Ask** column suggests who usually knows. The **Informs** column names the concept element the answer feeds; the `proposal` step uses it.

## 1. Criticality and exposure

| # | Question | Ask | Informs |
|---|---|---|---|
| C1 | Who uses the software: internal staff, customers, other systems, the public? Roughly how many? | Product owner, tech lead | `05-profiles.md` › factors, profile choice |
| C2 | What happens when a change breaks it: inconvenience, lost revenue, data loss, legal or safety consequences? | Product owner, ops | Profile choice; human review setting |
| C3 | Is it sold externally, embedded in hardware, or used in a safety-critical, financial, medical, or otherwise regulated area? | Product owner, compliance | Formal profile |
| C4 | Are some parts more critical than others, such as payments, personal data, or security boundaries? | Tech lead, security | Mixed profiles; areas a human always reads (`05-profiles.md` › "Risk per change") |

## 2. Obligations

| # | Question | Ask | Informs |
|---|---|---|---|
| O1 | Which regulations, standards, or customer contracts apply to how software is changed? | Compliance, product owner | Formal profile; settings › The Working › Depth (retention) |
| O2 | Is independent approval of changes required? By whom? | Compliance, tech lead | Approver/auditor role (`proof/README.md` › "Roles") |
| O3 | Must Workings or approvals be kept as audit evidence? Where, and for how long? | Compliance | settings › The Working › Depth (retention) |
| O4 | Are there rules on which code or data may leave the company or reach which tools? | Security, compliance | Data sent to AI tools (`07` › "Data sent to AI tools") |

## 3. Team and AI experience

| # | Question | Ask | Informs |
|---|---|---|---|
| A1 | How large is the team, and which roles does it have: developers, QA, ops, product? | Tech lead | Role mapping |
| A2 | Which AI tools are used today, by how many people, and for what: completion, chat, agents, review? | Developers, tech lead | Starting assumptions; settings › Testing › Test autonomy level |
| A3 | How experienced is the team at steering coding agents and checking their results? | Tech lead | Profile factors; how often the AI asks back |
| A4 | Are some developers new to the codebase or the stack? | Tech lead | Explaining alongside the code (`proof/README.md` › "Starting assumptions") |
| A5 | Which parts of the system must stay understood by at least one person? | Tech lead, architect | Human review; areas always read by a human |
| A6 | If someone is unavailable, can a colleague find a reachable version, a blocker and the next safe step without private chat? | Developers, on-call | Continuity |
| A7 | Which guidance helps someone learn, and which choices can vary by person without changing shared obligations? | Developers | Optional coaching |

## 4. Review practice and load

| # | Question | Ask | Informs |
|---|---|---|---|
| R1 | Who reviews changes, and how many approvals are required? | Tech lead | Human review setting; roles |
| R2 | How long do changes typically wait for review, and where do they get stuck? | Developers | Measures; pacing generation to review capacity |
| R3 | Do reviews concentrate on one or two people? | Developers, tech lead | Review capacity; settings › Building › Split threshold |
| R4 | Is there a size norm, or a habit of splitting large changes? | Tech lead | settings › Building › Split threshold (`01-flow.md` › "Build loop") |
| R5 | What does a reviewer usually check: code, tests, description, running the change? | Reviewers | Human review via the record; checking a claim against the code |
| R6 | Are AI reviews used already? Who acts on their findings, and are the findings useful? | Developers | AI review setting; review findings that mattered |

## 5. Testing

| # | Question | Ask | Informs |
|---|---|---|---|
| Q1 | Is there a separate QA or test function? Who owns test scripts and test environments? | QA lead, tech lead | Test function role (`proof/README.md` › "Roles") |
| Q2 | When are end-to-end tests written and run: alongside the code, after review, or after deployment? | QA lead | `03-testing.md` › "When tests are implemented and run" |
| Q3 | Which checks are still done by hand, and how often? | QA lead | Candidates for scripted AI checks |
| Q4 | Which environments exist, and are they isolated or shared with other teams? | Ops, QA lead | Test autonomy levels T2/T3; shared-environment rules |
| Q5 | What data do test environments hold: synthetic, masked, or copies of production? | Ops, QA lead, security | Safeguard categories › Data |
| Q6 | Can a test environment trigger anything outside itself, such as emails, payments, external APIs, or messages to real users? | Ops, QA lead | Safeguard categories › Outbound effects |
| Q7 | How reliable are the automated suites? How are flaky tests handled? | QA lead, developers | Test triage (T1); repairs must not weaken tests |

## 6. Release and operations

| # | Question | Ask | Informs |
|---|---|---|---|
| P1 | What authorizes this exact production build, who can stop a rollout, and which inherited rules limit alternatives? | Ops, tech lead | QED; production approval |
| P2 | How are changes rolled out (all at once, staged, behind flags) and backed out? | Ops | Rollout and back-out in acceptance (`01-flow.md` › "QED") |
| P3 | How are incidents handled: on-call, incident lead, postmortems? | Ops | Urgent fix (`07-change-categories.md` › "Urgent fix") |
| P4 | How do urgent fixes and urgent business requests work today? Who can invoke them, and is skipped work completed afterwards? | Tech lead, product owner | Expedited paths (`07` › "Expedited paths") |
| P5 | How are dependency updates and base image rebuilds handled? Is anything merged automatically? | Developers, ops | Categories 2a and 2b; cooldown |
| P6 | How are schema and data migrations done, tested, and undone? | Developers, ops | Category 8 |
| P7 | Which further steps would the team like to automate, such as security updates of dependencies or mechanical fixes? Who could own each, and who takes over a change that drops out? | Tech lead, ops | Automating steps (`05-profiles.md` › "Automating steps") |

## 7. Data and AI tools

| # | Question | Ask | Informs |
|---|---|---|---|
| D1 | Which code and data are cleared for which AI tools, per environment? | Security, compliance | `07` › "Data sent to AI tools" |
| D2 | Are there special rules for vulnerability fixes, incident data, or personal data in logs? | Security | Categories 2c and 4; confidentiality |
| D3 | Where could AI test traces or transcripts be stored, who may access them, and for how long? | Security, QA lead | `08-ai-test-runs.md` › "Full trace for every run" |
| D4 | Who reviews changes to agent configuration: instruction files, skills, MCP settings? | Tech lead, security | Review criterion "Security" in the brief of the `proof-review` step; category 9 |

## 8. Intent and exploration

| # | Question | Ask | Informs |
|---|---|---|---|
| I1 | Where do requirements come from: product owner, customers, tickets, incidents? | Product owner | Kickoff (`01-flow.md` › "Kickoff") |
| I2 | How is unclear intent settled today: written specs, meetings, prototypes, customer sessions? | Product owner, developers | Sketch fit |
| I3 | How often is a change reworked because what was wanted turned out to be different? | Developers, product owner | Sketch; intent at kickoff |
| I4 | Who decides what gets built, and who may stop an idea? Which customers could see early prototypes, under which agreements? | Product owner | Sketch › "Roles", "Open questions" |

## 9. Measurement

| # | Question | Ask | Informs |
|---|---|---|---|
| M1 | How do you measure delivery time, review effort and incidents today? Which tools provide the data? | Tech lead | `06-measuring.md` |
| M2 | Who would look at the measures, and how often? | Tech lead, manager | Measures decision (`06-measuring.md` › "How to use them") |
| M3 | Are tickets linked to PRs, and incidents linked to the changes that caused them? | Tech lead, ops | Which measures can come from tool data |
| M4 | Which step could we remove without shifting effort or losing a control? Who uses its output? | Team, service owner | Regular simplification |

## 10. Pain points and expectations

| # | Question | Ask | Informs |
|---|---|---|---|
| X1 | Where do changes get stuck most often? | Everyone | First steps |
| X2 | What was the last incident or defect caused by a change, and what would have caught it? | Ops, developers | First steps; walkthrough candidate |
| X3 | What should not change about how you work today? | Everyone | What to keep |
| X4 | What would make AI-assisted changes worth it for this team? | Tech lead, manager | Goals; measures |
