[← The Working](../04-working.md)

# PR #418 · Clarify the Close button

<!-- Fictional. The PR supplies owner, revision, checks and approval links. Local policy allows author acceptance. -->

ID: PR #418 · Status: released · Owner: Sam
Components: admin-ui · Updated: 2026-11-27

## Intent
Support staff mistook Close for Hide (#402). Make the notification explicit.

## Scope
The diff touches only the label and tooltip in two UI files. The close action stays unchanged.

## Current state
Deployment #77 live. Sam is tracking translations in #419.

## Evidence
CI #9132 on `9f2c41e` passed both required checks, the “Close and notify customer” snapshot and exactly one notification per close. Sam checked the diff. No separate review required for this copy edit.

## Decision
Sam accepted `9f2c41e` on 27 Nov with translations outstanding. Lee approved #77. On-call monitors support reports and can halt or revert if confusion increases.
