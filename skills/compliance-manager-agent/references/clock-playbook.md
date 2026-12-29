# Clock playbook

What to do in the first hour after an event that may start legal deadlines. Not legal advice: the clocks named here
are common examples. Confirm the real ones for your company with a qualified lawyer.

## Step 1: write it down

```text
Event id: <id>
Noticed at: <UTC> / <local time>
Noticed by: <role>
Kind: incident / authority request / privacy request / complaint
What we know: <facts only, no personal data>
```

## Step 2: list every clock it may start

A security incident often starts several at once. Common examples to check:

- A notice to a national cyber security agency. Some countries require it within hours of noticing.
- A notice to a data protection regulator for a personal data breach. Under the EU GDPR this is 72 hours from
  becoming aware, where the breach is likely to risk people's rights.
- Notices to affected customers, as your data terms promise.
- Notices to affected individuals where the risk is high.
- Notices your own vendors or insurers require.

## Step 3: work back from the earliest deadline

- Set an internal target well before the legal deadline.
- Name one owner per notice.
- Draft each notice now, even with gaps. Mark unknowns and send updates later if the law allows it.

## Step 4: escalate

Tell the decision maker at once if any deadline is less than a working day away. Bring the drafts.

## Step 5: evidence

For each notice, file what was sent, to whom, when and by whom.

## Worked example: "an API key may have leaked at 14:05"

Everything here is invented. Company A's engineer notices at 14:05 London time that a cloud API key was pasted into a
public code paste.

1. **Write it down.** Event E-07, noticed 14:05 London, kind: incident. What we know: one key, exposed for about 20
   minutes, key revoked at 14:12.
2. **Does a clock start?** Only if personal data was reachable with that key. Ask security: what could the key read?
   - **If the key could read only build logs with no personal data:** no regulator or user clock starts. Log the
     decision, the reason and who confirmed it. Check your data terms: some promise customers a notice for any
     security incident. That is your own clock.
   - **If the key could read the customer database:** a breach clock may start, if access is likely. Run the deadlines.
3. **Run the deadlines** (only in the second case):

```
python3 scripts/clock.py --start "2026/03/04 14:05" --tz Europe/London 72h 24h
```

   The 72h line is the regulator deadline where the regime sets one. The 24h line is your own customer promise. Each
   line prints an internal target at half the time.
4. **Draft** the regulator notice and the customer notice now, with unknowns marked. A named human sends.
5. **Evidence:** the access logs showing whether the key was used, the revocation time, the sent notices.

The case where no clock starts matters as much. Write down why, with the evidence, so the decision can be checked.
