# Worked example: a leaked key at 14:05, then an access request

Everything here is invented. The deadlines are what the script prints from the table read on 31 Dec 2026.

## Part 1: "I may have leaked an API key"

Company A is one founder in London with a small booking app. At 14:05 she sees that the key to her database was in a public code
paste for twenty minutes. She has users in the EU, in India and in California. Run inside `skills/compliance-manager-agent/`:

```text
$ python3 scripts/clock.py --start "2026/03/04 14:05" --tz Europe/London --event breach --regimes eu,in,ca
Clock started: Wed 04 Mar 2026 14:05 UTC | Wed 04 Mar 2026 14:05 GMT

IN  6h  deadline Wed 04 Mar 2026 20:05 GMT | Wed 04 Mar 2026 20:05 UTC
    internal target Wed 04 Mar 2026 17:05 GMT
    Report the cyber incident to CERT-In, if its kind is on the list in Annexure I.
    CERT-In directions of 28 Apr 2022, (ii). https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf

EU  72h  deadline Sat 07 Mar 2026 14:05 GMT | Sat 07 Mar 2026 14:05 UTC
    internal target Fri 06 Mar 2026 02:05 GMT
    Tell the regulator, unless a risk to people is unlikely.
    GDPR Art. 33(1). https://gdpr-info.eu/art-33-gdpr/

CA  30d  deadline Fri 03 Apr 2026 14:05 BST | Fri 03 Apr 2026 13:05 UTC
    internal target Thu 19 Mar 2026 13:35 GMT
    Tell the people in California.
    Civil Code 1798.82(a)(2)(A). https://california.public.law/codes/civil_code_section_1798.82

EU  no fixed time
    Tell the people, if the risk to them is high.
    GDPR Art. 34(1), without undue delay. https://gdpr-info.eu/art-34-gdpr/

IN  no fixed time
    Tell the people and the Data Protection Board. In force from about mid May 2027.
    DPDP Rules 2025, rule 7, without delay. A fuller report within 72 hours. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf
    NOT READ AT THE SOURCE by us: open it before you rely on it.

CA  no fixed time
    Over 500 people: send a copy to the Attorney General within 15 days after you told them.
    Civil Code 1798.82(f). https://california.public.law/codes/civil_code_section_1798.82

The table was read on 31 Dec 2026. Does the rule apply to you? A lawyer confirms. Your own contracts may promise less time.
```

**The first hour, in this order:**

1. **14:12: a new key, the old one is dead.** Written down with the time.
2. **Was the key used?** The host's log for those twenty minutes, saved as a file. This decides everything below.
3. **Log says no other address used it.** Then a risk to people is unlikely. No notice to an EU regulator. She writes down why, with the
   log. The GDPR asks for this record too (Art. 33(5), check it at the link).
4. **Log says somebody read the table of customers.** Then the clock is real, and the first one is not the famous one: 20:05 the same day for India, if
   the kind of incident is in Annexure I.

**Ready to send for the regulator, with holes left open.** The first report may have gaps:

```text
DRAFT, not sent. We became aware on 4 March 2026 at 14:05 UTC that a database key was public from about 13:45 to 14:05.
The key was replaced at 14:12. Data that could be read: names, email addresses and bookings of about <number> people, <number> of them in
<country>. No passwords and no payment data were in that table. The log shows <what>. We are still checking <what> and will add it by <date>.
Contact: <name, address>.
```

**For the people, if the risk is high:** "On 4 March somebody could read your name, email address and bookings for about twenty minutes. Your
password and card were not in there. You may get mails that look like ours: we never ask for your password. Questions: <address>."

**What a lawyer is asked, in one line:** "One key, twenty minutes, about <number> people in the EU, India and California, log attached: which of these
four do I send, and is this text enough?" That is a short call and not a project.

## Part 2: one access request, end to end

Company A sells a team app to EU and Indian customers.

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
