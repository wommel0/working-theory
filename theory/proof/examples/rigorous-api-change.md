[← The Working](../04-working.md)

# Example: a rigorous Working

<!-- Fictional. A cross-component change on the rigorous profile: an API field replaced while a deployed client still sends the old one. -->

ID: BILL-231 · PR #807 · Status: accepted and released to stage 1
Components: billing-service, api-gateway, frontend · Owner: Mia · Updated: 2026-11-26
Developer: Mia · Automated step: none · Decision owner: Jonas (tech lead) · AI tools/models: builder model A; reviewers model C (stronger), model D (other family)

## Intent
A provider retry confirmed one payment twice (INC-58). Confirm once per payment, even on retry. Both deployed and new clients must complete checkout.

## Scope
The six-file billing-service diff introduces `idempotency_key` and preserves `request_id`. The current frontend still sends the old field. The gateway must tolerate the retry window. Keep response format and payment states unchanged. Jonas decided to keep both fields for one release because the teams lack a common deployment window. Priya, the release owner, confirmed the sequence.

## Current state
Billing is live in stage 1. Next: frontend #812 once billing is stable. EU expansion waits for the regional configuration check, owned by Priya. Mia owns BILL-240 to remove the old field only after migration.

## Evidence
- Model C found the deployed client would fail on the first revision, which led to keeping both fields.
- On `7c1d0b4`, CI #5521 passed the duplicate-webhook and legacy-field tests and contract suite. Staging checkout run 311 passed. The diff matched Scope. Required reviewers C and D passed after the fix at [context level 2](../02-context-window.md#context-levels), using the service, gateway routes and client contract. They lacked EU runtime configuration.
- Jonas checked the legacy mapping and test. The EU configuration check stays pending; stage 1 doesn't serve the EU region.

## Decision
Jonas accepted `7c1d0b4` on 26 Nov for stage 1. Priya authorized deployment #2093 for stage 1. Roll out billing first, then frontend #812; the on-call lead can stop the rollout. Watch duplicate confirmations and failures. Revert billing before switching clients if necessary. After client rollout revert clients first or keep the compatible provider. Reconcile any duplicate transactions separately.
