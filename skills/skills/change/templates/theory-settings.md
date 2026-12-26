<!-- theory-settings: v1 -->
# Working Theory settings: <project>

**Skills:** on

<!-- "on" is the default. With "off", the skills step aside in this project unless someone names one.
Everything below is optional. Keep only what has been decided, as "decided (who, date)", and delete the rest. The skills have defaults for missing values.
A proposal never widens access. In a solution with several repositories, add "Source: <central file and version>". A copy can tighten a shared rule, never relax it. Review changes like agent configuration. -->

## Shared expectations

Rules that apply here, with their owner and where they are enforced.

| Rule | When it applies | Owner, and how it is enforced |
|---|---|---|
| | | |

## Data sent to AI tools

An empty row keeps its default. Write a restriction or a wider permission into it. Name the tool where that matters.

| Material | Default | Decided |
|---|---|---|
| This repository's code and history | The tool working on a request, including its subagents | |
| Tickets and requirements | What the user supplies or names | |
| Related repositories, remote services, CI logs | Ask first | |
| Another AI tool or model provider | Ask first | |
| Production logs, incident data, personal data | Not cleared | |
| Confidential work | Not cleared | |

## Roles

**Independent review:** <available (default) / not possible, solo project> · <decided by, date>

With the solo setting, the owner's own review of the actual change replaces every independent or second-person review, including production approval. Records say "owner review". An agent can't approve or turn this on. Outside obligations still apply. The setting ends when a second person joins.

| Role | Owner |
|---|---|
| Accepts a change | |
| Releases, stops and recovers | |
| Decides about explorations others take part in | |
| Owns test scripts and permissions | |

## Building

**Maturity:** <early or production, per area if they differ> · <decided by, date>

Early means nobody outside the team relies on it yet. Production means people or data depend on it. Without a value, anything that may have users counts as production.

**Protected paths:** CI, hooks, ownership, secrets, permissions and agent configuration always need a specific request and independent owner review, or the owner's own with the solo setting. More here: <paths>

**Limits:** three repair attempts per cause, and a split when a reviewer can't assess a change in one sitting.

## The Working

The record lives in the PR or ticket. Name another place, a ticket key pattern or the OpenSpec version and root here if used. Sketchbooks: `docs/explorations/<YYYY-MM>-<slug>.md`.

## Context Window

Links to the architecture map or guide, related repositories, deployment configuration and contracts.

## AI review

Areas a person always reads, extra criteria, other reviewers, and the channel for confidential findings.

## Testing

Suites, environments and timing. AI may write tests and propose repairs (T1). Running tests in shared environments or applying repairs directly needs a decided level for that suite and environment. Local checks within a request are fine.

## Human review and acceptance

Production needs explicit approval of the candidate by someone independent of the author, or by the owner with the solo setting. Record who observes, stops and recovers a release.

## Automated steps

None. For each unattended step link its policy: scope, trigger, permissions, required evidence, retry limit, owner, fallback and review date. An unattended merge also needs a low grade from the actual changes and an enforced gate.

## Change categories and expedited paths

Who may invoke an urgent path, who authorizes each deferral, and by when it is completed.

## Profile

The profile and area where it guides choices.

## Sketch

Time box: one day. Place: a `sketch/<slug>` branch when the question needs the product, otherwise `prototypes/<slug>/`. Shown only locally and inside the team until decided otherwise. Name the retention rule for recordings.

## Document templates

A project's own versions live in `docs/working-theory/templates/`. Link existing PR and ADR formats here.

## Lessons

Where lasting decisions and agent instructions live.

## Measures

Question, measure, sampling rule and review date during a trial.
