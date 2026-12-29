# Worked example: one access request, end to end

Everything here is invented. Company A sells a team app to EU and Indian customers.

1. **Received.** Monday 09:10 London, a user writes to the privacy address asking for a copy of their data. Logged as
   PR-014, type access. No name or email in the log.
2. **Which clock?** The calendar row D-01 (own privacy notice: acknowledge within 2 working days) and the EU access
   row from the jurisdiction starter (confirmed by the head of legal agent: one month).
3. **Deadlines.**

```
python3 scripts/clock.py --start "2026/03/02 09:10" --tz Europe/London 1m
```

   Deadline Thursday 2 April 09:10. Internal target half way, around 17 March.
4. **Acknowledge.** Draft sent by the named privacy contact at 11:00 the same day. Evidence: the sent message time.
5. **Identity.** The request came from the account's sign-in email. Verified by match. Logged: "verified, sign-in
   email match".
6. **Export.** An authorised engineer runs the export after a dry run on 12 March. Evidence: the job log id.
7. **Answer sent** 13 March, well before the internal target. PR-014 closed with the evidence path.
8. **Weekly review** shows PR-014 as closed and no open clocks.
