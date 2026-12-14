[← Proof](README.md)

# Context Window: what reviewers can see

A change in one repository can break a caller, a deployment setting or an assumption in another. Judge a review by the evidence the reviewer could inspect. A diff alone rarely shows who relies on the changed behavior.

Make relevant sources easy to discover through a guide, map or index. Point to authorized sources and let the reviewer follow the dependencies that matter. The [context statement](#the-context-statement) records what they checked and where someone else needs to help.

## Getting oriented in a large solution

**What happens between booking a pickup and getting a driver?** Start with the booking service, even if it is the only checkout available.

1. **Find the components.** Use the guide, build definitions and deployment configuration. The form and API might share a repository. The worker, event contract and broker settings might each live elsewhere.
2. **Trace one example.** Follow parcel `42`. The API publishes `pickup.requested.v2` with `parcel`. The worker expects `pickup.requested.v1` with `id`. Both could pass their own tests. Look for a translation and check which versions the environment uses.
3. **Find a first check.** Read the test assertion. Injecting a v1 event into the worker can show how assignment starts. Establishing that a booking reaches it requires the broker bindings or an integration check covering both sides.
4. **Leave a starting point.** Link the relevant sources from the project's guide or component map. Record what you checked, which dependencies you only saw mentioned and where to resolve the most important gap.

**Try the guide with a fresh reader.** If the broker translates the topic but leaves the payload untouched, can the worker assign parcel `42`? The reader should spot that the worker still needs `id`. If they have to guess, add the missing rule and a pointer to the code or configuration that settles it.

Expand the map as new questions arise. For a change, recheck [scope](01-flow.md#kickoff) for other affected consumers.

## What information a reviewer needs

Use the sources needed for the change. The project chooses where to keep them.

| # | Information | What it adds |
|---|---|---|
| 1 | **The change and its Working** | What changed and why |
| 2 | **Full current source of the changed component** | Local conventions, helpers and side effects |
| 3 | **A solution architecture picture** | Ownership, interactions, decisions and assumptions that nothing enforces |
| 4 | **Current source of related components** | Whether consumers and providers still agree |
| 5 | **Related changes** | Work in flight elsewhere and recent decisions in this area |
| 6 | **Deployment and configuration** | Actual wiring, feature flags and differences between environments |
| 7 | **A running environment** | Observed behavior with relevant services connected |

**Keeping the architecture picture useful**

- Start with a short map linking components to repositories, documentation and owners.
- Show how components connect, build and run their tests.
- Name the map's owner and when it was last checked.
- Include external constraints such as gateway timeouts, token lifetimes or cluster limits. Say who sets each limit and how to verify it.
- Add missing context that reviewers had to supply when it will help future readers.

## Context levels

A level describes what a reviewer can discover. An environment offers a level, a review round actually has one and a change needs one, set by its reach. The level a review actually had must meet the level the change needs, or the gap is closed as described below. When some items of a level are missing, record the highest level substantially available and list each missing item under *Not available*. Every missing item the reach needs is such a gap.

| Level | Reviewer can discover | AI review can investigate | Human review focuses on |
|---|---|---|---|
| **0: Diff only** | Changed lines and the Working | Local style, obvious local mistakes | Almost everything else: correctness in context, side effects, cross-component effects, intent. **A severe limitation that people must make up for.** |
| **1: Repository** | Items 1–2 | Correctness and consistency within the component | Effects on other components, architecture fit, intent, user expectations |
| **2: Solution** | Items 1–6 | Interface compatibility, architecture fit, and configuration wiring, as far as documented | Intent, user expectations, undocumented knowledge, risk acceptance; steering the review where its context statement shows a gap |
| **3: Solution + runtime** | Items 1–7 | Integration behavior and configuration interplay, observed rather than inferred | Intent, product sense, risk acceptance; stepping in where the context statement shows gaps |

- **The level a change needs depends on its reach.** A small extension inside one tool can be fully reviewed at level 1. A change to an interface, shared data, or configuration needs level 2 or higher.
- **Assume reach where context is thin.** Reach is judged at kickoff with whatever context exists then, so it is easiest to underestimate exactly where context is missing. At level 0–1, treat a change to an interface, shared data, or configuration as cross-component until shown otherwise.
- **Review evidence must cover the change's reach.** Use appropriate inspection, tests and dependency evidence even when no AI reviewer is involved. If AI contributes, record the level it actually had. Where it lacked a required source:
    - in a change accepted by a person, the person who owns the missing check closes the gap and records the component, the question, the revision covered, and the evidence. The check stays pending until then;
    - in a source or dependency change that merges without a person, the AI review itself must cover the reach ([merging without a person](05-profiles.md#merging-without-a-person)).
- **Check both sides of a contract.** Follow a changed input through the provider and its consumers. Check what callers observe, including any errors they translate or ignore.

## The context statement

Every AI review round records in a few lines what it took into account, so a person can see at a glance how far to trust it, and steer it. For example:

```markdown
Context: level 2
Considered: billing-service @ a1b2c3 (full), api-gateway @ d4e5f6 (routes, auth middleware),
            architecture map §"Payment flow", decision "idempotent webhooks"
Related changes: frontend PR #812 (same feature)
Not available: production config for EU region; runtime not tested
Cross-component conclusions: gateway timeout (30 s) covers new retry path — OK;
            deployed frontend still sends old field; #812 updates the client.
            Open: frontend owner to confirm rollout order or verify provider accepts both fields.
```

- **Short:** a few lines, so a person can say "it looked at X, fine" or "it should also check Y".
- **Honest about gaps:** "Not available" matters as much as "Considered". It tells the human reviewer where to look.
- **Verifiable where possible:** an AI can claim to have read something it didn't. Where tooling allows, match the statement against what was actually accessed.
