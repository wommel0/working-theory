<!-- Working Theory document template 0.1.0 · for proof-qed · from Proof v0.1.0, 01-flow.md › QED (feed lessons back). Usually a few lines at the end of the Working. Use it standalone after an incident or a change with many lessons. The developer decides each action. -->

# Lessons: <change id>

| Lesson | Kind | Proposed action | Where it goes | Decided |
|---|---|---|---|---|
| | agent instruction / test or check / lasting knowledge / context gap / follow-up | | | take / skip, [who] |

Kinds:
- **Agent instruction.** Is the correction a personal preference, optional coaching or a shared constraint? Only propose changing shared instructions when others rely on the answer. A shared instruction change is an AI setup change, reviewed like code. Propose removing a superseded or conflicting line as readily as adding one.
- **Test or check:** from a defect or incident, so it can't silently return.
- **Lasting knowledge:** an architecture decision or a changed relationship, which goes to the architecture map or an ADR.
- **Context gap:** context a reviewer lacked, which goes to the architecture map.
- **Follow-up:** a deferred point that becomes a ticket.

## Proposed agent-instruction changes

Keep each line short; long instruction files are followed less. Lines go through review like code. They go into the agent instructions file in settings › Lessons. Check the effective file, imports and directory scope for each intended agent.

- add / remove / replace: "<line>" — needed [n] times in this change — for [effective instructions path]

## Follow-ups created

- [ticket link] — [from open point …]
