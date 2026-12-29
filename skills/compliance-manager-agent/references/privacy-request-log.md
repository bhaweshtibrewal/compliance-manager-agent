# Privacy request log and identity checks

## Log (no personal data in the log itself)

| Id | Type | Received (UTC) | Identity verified | Deadline | Acknowledged | Answer sent | Evidence |
|---|---|---|---|---|---|---|---|
| PR-001 | access / deletion / correction / objection | `<time>` | yes, how / no, waiting | `<from the clock script>` | `<time>` | `<time>` | `<path to record>` |

## Identity verification rules

- Match the request to the account: it comes from the account's sign-in email, or the person signs in to confirm.
- Ask for no more data than you need. Never ask for an identity document when a sign-in proves it.
- If the requester acts for someone else, ask for proof of authority. Log only that it was checked.
- Release or delete nothing until identity is verified. The clock may keep running, so ask quickly.
- Record how identity was verified, not the data used.

## Weekly duties review (template)

```
Weekly duties review | week of <date>
Next 30 days: <duty id> | <due> | <owner> | <status>
Open clocks: <event or request id> | <deadline> | <internal target> | <on track / at risk>
Gaps by age: <gap id> | <days open> | <owner> | <decision due>
Needs a ruling: <row> for the head of legal agent
```
