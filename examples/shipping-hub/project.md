<!-- working-theory-project: v1 -->
# Shipping hub · A first manifest export

28 November 2026 · Based on the [component map](component-map.md) and [kit change record](workings/HUB-512-kit-keepalive.md). Source checkouts, deployment settings and live traffic were outside this first pass.

## Purpose and state

Shops, support tools and AI assistants use the hub to reach carriers and company systems. **How can a three-minute manifest export finish through a gateway that cuts idle connections after one minute?** Start with this question to see how the shared hub and an individual connector work together.

## System map

| Follow the request | What to look for | Source |
|---|---|---|
| Client → gateway → router | The client calls `/v1/calls`. The router authenticates the client and checks action permissions. | [Request path](component-map.md#how-they-connect) |
| Router → RabbitMQ → `conn-manifests` | The router sends a message on the connector's queue. The connector uses the Python kit. | [Components](component-map.md#components) and [export test](workings/HUB-512-kit-keepalive.md#testing) |
| Connector → router → client | Kit 2.4.0 sends progress every 20 seconds by default, or a heartbeat event if the client didn't ask for progress. The router forwards it, keeping the stream active. | [Keepalive behavior](workings/HUB-512-kit-keepalive.md#intent) |

## Working agreements

The [map lists the owners](component-map.md#components) for the kits and router. The [network team owns the gateway limit](component-map.md#outside-our-control). A kit release reaches a connector only when that connector upgrades.

## Verification and operation

Start with `long_call_keeps_stream_alive` in the kit conformance suite. For the same three-minute request, expect progress events for a client that asks for progress and heartbeat events for one that doesn't. Both calls should finish behind a proxy with a 60-second idle timeout. The [first review](workings/HUB-512-kit-keepalive.md#review) found that only the first case worked before the fix.

The [test record](workings/HUB-512-kit-keepalive.md#testing) reports passing CI and a three-minute manifest export through the real gateway in shared `dev`. The test body and local setup command were unavailable. Check which assertions distinguish the two paths before relying on coverage. No checks were rerun for this guide.

## Decisions and handover

The [kit decision](workings/HUB-512-kit-keepalive.md#scope) explains why the team chose progress events. For a first task, **find out whether the deployed manifest connector has the fix**. Follow [the canary rollout](workings/HUB-512-kit-keepalive.md#current-state) to HUB-521. Compare the deployed image from `hub-deploy/connectors/conn-manifests` with that build's resolved `kit-python` version. The development result alone leaves production coverage open.
