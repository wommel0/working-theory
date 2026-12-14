# Component map: Shipping hub

<!-- Example: the component map of the shipping hub example (see README.md). Fictional names, numbers, and contacts. -->

Owner: Priya, with each component's owner · Last checked: 2026-11-28 · Change by PR, like any change

What each component does, how they connect, and where to look next. A short page of pointers for people and agents. Details live behind the links.

## Components

| Component | Purpose | Lives in | Owner · backup | Provides | Consumes | Deployed and configured in | Docs |
|---|---|---|---|---|---|---|---|
| `auth` | Authenticates clients through the corporate identity provider; exchanges their token for short-lived tokens scoped to one connector | `auth` | Lena · Omar | token exchange API | identity provider (OIDC), `registry` | `hub-deploy/auth` | `auth/README.md`, ADR-003 |
| `router` | The single entry for clients: authenticates, authorizes each call, routes it to the connector | `router` | Lena · Priya | client API `/v1/calls` (HTTP, streamed responses) | `auth`, `registry`, `rabbitmq` | `hub-deploy/router` | ADR-001, ADR-002 |
| `registry` | Registry of connectors, action permissions per tenant, routing | `registry` | Omar · Lena | config API; change events on `CONFIG` | — | `hub-deploy/registry` | `registry/schema/` |
| `rabbitmq` | RabbitMQ: request and reply between router and connectors; event and audit exchanges | `hub-deploy/rabbitmq` | Priya · Tom | queues `hub.call.<connector>`; exchanges `AUDIT`, `CONFIG` | — | Kustomize overlays per environment | ADR-002 |
| `kit-ts`, `kit-python`, `kit-java` | The kits, how a connector joins: auth handshake, registration, messaging, health, error mapping | `kit-ts` (reference), `kit-python`, `kit-java` | Omar (TS, Java), Tom (Python) · each other | packages, same version numbers in all three | `kit-contract` | package registries | `kit-contract/CONTRACT.md` |
| `kit-contract` | The shared behavior all three kits must follow, and the conformance suite that checks it | `kit-contract` | Omar · Tom | `CONTRACT.md`; conformance suite, required in each kit's CI | — | not deployed | `CONTRACT.md` (draft, see [HUB-512](workings/HUB-512-kit-keepalive.md#review)) |
| `conn-*` | Connectors: one per carrier or company system, built on a kit | `conn-*`, about 20; each one's id is its repository name, such as `conn-claims` | per `CODEOWNERS` | actions | a kit; their carrier or company system | `hub-deploy/connectors/<name>` | each README |
| `hub-deploy` | GitOps for everything above | `hub-deploy` | Priya · Yusuf | — | — | Flux | `hub-deploy/README.md` |

## How they connect

1. A client reaches the router through the corporate gateway.
2. The router validates the client's token with `auth`, checks the action permission in `registry`, and exchanges the token for one scoped to the target connector.
3. It sends the call on RabbitMQ (`hub.call.<connector>`). The connector's kit validates the scoped token and answers on the reply queue.
4. Every call is recorded on the `AUDIT` exchange, with payloads masked. Configuration changes go out on `CONFIG`, and the router applies them without a restart.

## Deliberate decisions

- **One router as the only entry** — one place for authentication, authorization, and audit, so connectors stay simple (ADR-001).
- **RabbitMQ request and reply instead of HTTP to each connector** — connectors need no inbound network path or ingress of their own, and scale and redeploy alone (ADR-002).
- **A token exchange per connector** — a leaked connector token can't call other connectors (ADR-003).
- **Long calls are kept alive by progress events** — the corporate gateway cuts silent streams after 60 s (ADR-004, from [HUB-512](workings/HUB-512-kit-keepalive.md)).
- **The TypeScript kit is the reference** — the others follow its behavior where the draft contract leaves behavior open. The team has yet to record this choice in an ADR.

## Assumptions

What the design relies on but nothing enforces. Reviewers check changes against these; a change that breaks one is a finding.

- **Connectors keep no state between calls** — a restart or a second replica must not lose anything (check: each connector's README).
- **Traffic reaches connectors only through the router** — action permissions are checked nowhere else (check: RabbitMQ vhost permissions in `hub-deploy/rabbitmq`).
- **Configuration reaches the router within 10 s** — rolling back a permission relies on it (check: metric `config_lag_seconds`).
- **Every connector runs the current or previous kit minor** — the router can't drop an old message format before that holds (check: kit versions per connector in `hub-deploy`).

## Outside our control

Systems others operate that set limits for ours.

| System | Operated by (contact) | Limit that matters here | How to check or change it |
|---|---|---|---|
| Corporate internet gateway | network team (`#network`) | idle timeout 60 s, so a stream without data is cut; request body at most 10 MB; new public paths only by ticket, about five working days | We can't read its configuration. Ask in the channel; limits last confirmed 2026-11-26. |
| Identity provider | identity team (`#identity`) | access tokens live 60 minutes; token endpoint at most 50 requests per second per client | the identity team's admin docs; changes by request |
| Kubernetes cluster | cluster team (`#cluster`) | namespace quota of 64 CPUs; egress to company systems only through allowlisted proxies | `kubectl describe quota`; egress allowlist by ticket |

## Environments

| Environment | Purpose | Shared with | Notes |
|---|---|---|---|
| `dev` | integration, smoke and version-skew tests; people reproduce review findings here (read access for review agents is only proposed) | all connectors and the whole team | not isolated, so AI test runs stay at T1 |
| `test-isolated` (planned) | AI test runs at T2 for new connectors | nobody | synthetic data; company systems stubbed |
| `prod` | production | — | staged rollout: one router replica or one tenant first |

## Context gaps found in reviews

| Date | What was missing | Found in | Added here |
|---|---|---|---|
| 2026-11-26 | The gateway's idle timeout, which cuts long calls | HUB-512, review round 1 | Outside our control |
| 2026-11-19 | Whether the claims system honors the caller's permissions for API calls | HUB-530, review round 1 | Pending: the claims system's API owner in Outside our control (Yusuf, HUB-530) |
