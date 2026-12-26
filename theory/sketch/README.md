# Sketch: iterate to find out what to build

**Sketch v0.2.0 · 26 Dec 2026**

Use Sketch when the team still needs to decide what to build. Pick a question and say what evidence would change your mind. A conversation, a rough prototype or two alternatives tried with users may be enough. Stopping is a valid result.

Choose feedback and coaching that fit the question. Apply the [safeguards](#safeguards) from the start. The [shared principles](../shared.md) explain what colleagues need when they depend on the result.

## Why a separate mode

Sketch helps the team try and discard ideas. [Proof](../proof/README.md) establishes the evidence and ownership needed to accept a production change.

What separates the two is what happens to the code, not how it feels to try it. Sketch code enters the product only after a [review of what to keep](#hand-over-to-proof). An [early version](../proof/05-profiles.md#how-finished-it-has-to-be) built in Proof is the product, even if it is still rough.

When intent is clear, start in Proof. The [kickoff](../proof/01-flow.md#kickoff) can be a line or two, but check clearance before sending material to an agent. Both modes can use [improvement rounds](#the-ai-improvement-round).

## Principles

Build only what someone needs to answer the question. Keep written agreements for contracts and constraints others depend on. Invite the people who can clarify the question early, then give the decision owner enough evidence to choose the next step.

## The loop

```mermaid
flowchart TD
    I[Frame the question] --> P[Build a version or variants]
    P --> F[Get feedback: self, AI improvement round, colleagues, users]
    F --> D{Decide}
    D -->|Next iteration| P
    D -->|New question| I
    D -->|Stop| S([Record and close])
    D -->|Ready to build| H[Hand over to Proof]
```

### Frame the question

- The idea owner, often the developer, states the idea and, with the AI, writes the **question** for this round: what we want to learn, which feedback source can answer it, and which answer would make us stop or change direction. Say the question and the stopping answer before building, and repeat them to whoever tries the result.
- Keep it high level. Scope, architecture, and test plans come later, in Proof, once the direction holds.
- Name who should look early: users or customers, and colleagues from operations, security, support, or sales.

### Build a version

- **Anyone who can steer an agent can build:** developer, designer, product owner, domain expert. How quickly the next version can be tried matters more than who builds it.
- **Build variants when the question is open.** Make only as many as the decision owner can compare in the round.
- **Use realistic but safe data:** synthetic or anonymized, integrations stubbed, no production credentials ([safeguards](#safeguards)).
- **Time-box each round.** If a version takes much longer than the box, the question is probably too big.

#### Where the sketch lives

- **On a branch** when the question needs the existing product and the project uses git. Change the product in place instead of copying it. A separate worktree lets other work continue.
- **In its own folder or outside the code** when the question can be answered apart from the product.
- **As a copy** only without version control.

A branch separates code, not effects, so the [safeguards](#safeguards) still apply. Keep the Sketchbook where it survives the branch. Don't merge a sketch branch as it is.

### Get feedback

Choose the source by the question, and combine them as the exploration matures.

| Source | Answers best | Typical speed | Notes |
|---|---|---|---|
| **Developer trying it** | Does it work, does it feel right, is the approach viable? | Minutes | Default after every iteration |
| **[AI improvement round](#the-ai-improvement-round)** | What could be better, what was missed, what are the alternatives? | Minutes | Proposals only; the decision owner decides |
| **Colleagues** | Operational, security, support, and commercial fit | Hours to days | The early lookers named in the framing |
| **Users or customers** | Is it worth having, does it fit their work? | Days | The strongest signal on value; needs agreements and [safeguards](#safeguards) |
| **Use of a released increment** | What people actually do | Days to weeks | A production release, so it goes through Proof, for example behind a flag |

With users or customers:

- **For back-end and platform work, the users are the consuming teams.** The prototype is often an interface: a draft API, a mock service, or a sample client they try against their own code.
- **Adjust during the session where possible.** Show the prototype in a session or as a link. An agent can change a label, a flow, or a screen while the customer watches, and their reaction to the change is feedback too.
- **Capture feedback close to the source:** session notes, recordings or transcripts (with consent), usage traces. The AI can summarize, but keep the raw material linked; summaries smooth over the surprising parts.

### The AI improvement round

Once an iteration works, the developer can ask for an improvement round before deciding the next step.

- **Who proposes:** a fresh session, preferably a different or stronger model than the builder. Models rate their own output highly, and a fresh context sees what the building conversation took for granted.
- **What it looks at:** the current version against the question: usability and flow, simplifications, missed cases and error paths, alternative approaches, first-time-user stumbles, and, where relevant, performance, accessibility, and operability.
- **What it returns:** a short, ranked list, capped at about five. Each proposal has a reason, the expected benefit, a rough effort, and whether it stays within the current question. Proposals, not code changes.
- **The decision owner chooses** which improvements to pursue. Keep only consequential deferrals. Taking a proposal outside the current question is a deliberate change of direction.
- **Stop** when a round yields nothing worth taking, or the question is answered. Polishing a prototype beyond its question is waste.
- **Tune it.** Note which kinds of proposals get taken, and drop or reword the prompt for kinds that are almost always rejected.

The same round works inside Proof's [build loop](../proof/01-flow.md#build-loop), where proposals stay within the agreed scope. There it is part of building, not a replacement for the review loop.

### Decide

- **Return to the question.** Did this round answer it, and is it still the question? Feedback often drifts to another one. Notice it and choose.
- **After each round, the decision owner decides:** next iteration, new question, stop, or hand over to Proof. For an exploration the developer runs alone, that is the developer.
- **Share decisions others depend on.** For private trials, personal notes are enough. When others need the result, use an existing ticket or the [Sketchbook](templates/sketchbook.md). Share the question, observation, decision and uncertainty. For a handover include a version they can inspect and a next step.
- **Keep the record findable,** like a Working, where people and agents look for earlier work in the same area. Stopped explorations matter as much as handed-over ones: they show what was tried and why it was dropped. Before starting, look for earlier explorations of the same idea.
- **If rounds keep circling the same question,** the blocker is usually a decision between people, not a missing version. Settle it with whoever can.

### Hand over to Proof

- **State what to build and why, with its evidence:** the question answered, who or what answered it, and any assumption the next decision depends on. For example: "Two support agents found the right account using the prototype. Whether the lookup saves time on live cases remains open."
- **Carry it into the Working.** The same ticket can serve both purposes. Put the desired behavior and how to recognize it in Intent, constraints in Scope and a link to the observation in Evidence. Leave open assumptions visible in Current state. If the records are separate, point the exploration’s Decision to the change. Keep implementation progress there and lasting behavior in the project docs.
- **Start from the learning, and decide about the code part by part.** Knowing the answer, would you write it this way? Keep what you would, rework or rewrite what you wouldn't, and drop the rest. Decide before other code builds on it, because that is when a rewrite is cheapest. Be strictest with data shapes, interfaces and module boundaries. What you keep goes through the same review and acceptance as any other change.
- **Hand large results over as several reviewable changes,** not one.

## Safeguards

Prototypes are low-risk only if their effects are contained. Always:

- isolated from production systems; synthetic or anonymized data by default;
- no production credentials; external services stubbed or sandboxed;
- only material cleared for an AI tool reaches it, including recordings, transcripts and usage traces ([data sent to AI tools](../proof/07-change-categories.md#data-sent-to-ai-tools)).

When people other than the developer use the prototype, also:

- clearly marked as a prototype, so it isn't mistaken for a commitment or quietly kept running as a product;
- no real customer data unless agreed and protected;
- consent for recording feedback sessions, and a retention rule for recordings and transcripts;
- a clear end: switched off when the exploration closes. If people want to keep using it, that is a reason to hand over to Proof, not to keep it running.

## Roles

| Role | Who | Responsibility |
|---|---|---|
| **Idea owner** | Often the developer; also a product owner, designer, domain expert, or customer-facing colleague | Frames the question, keeps the Sketchbook |
| **Builder** | Whoever steers the agent this round | Builds versions and variants within the safeguards |
| **AI (improver)** | A fresh session, preferably another or stronger model | Proposes ranked improvements; doesn't change code |
| **Early lookers** | Operations, security, support, sales, as named in the framing | Raise concerns while change is cheap |
| **Users / customers** | The people the result is for, when the question needs them | Try the prototype and react |
| **Decision owner** | The developer for explorations they run alone; **[decide per project]** when customers or larger investments are involved | Decides next iteration, new question, stop, or hand over |

## Measuring whether it helps

| Measure | What it shows |
|---|---|
| Time from idea to first working version, and to first feedback from the source that matters | Whether exploration is actually fast |
| Rounds per idea, and decisions per round | Whether rounds end in decisions or drift |
| Improvement proposals taken, deferred, rejected | Whether improvement rounds are tuned or noisy |
| Ideas stopped or redirected after feedback | Whether feedback changes anything |
| Intent changes after handover (returns to exploration, major scope changes in Proof) | Whether exploration settled the intent it handed over |
| Use of shipped features by the users they were for | Whether the result was worth building |
| Time and AI spend per exploration | What the mode costs |

Judge an exploration by what the team learned, stopped, changed, or saw people use, not by how many versions it built ([Proof measuring](../proof/06-measuring.md)).

## Open questions

- **[decide per project]** Who owns the decision when customers or larger investments are involved, and who may hand over to Proof.
- **[decide per project]** Which customers can be involved this early, and under which agreements (confidentiality, data protection, expectations).
