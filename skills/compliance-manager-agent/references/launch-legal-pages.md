# Launch legal pages and the claim ledger

Use this before a public site or app goes live. It lists which pages and notices a launch usually needs and how
each legal claim behind them is checked. Not legal advice. Every page is a draft until a qualified person signs it.

## Pages and notices to check

| Item | When it is needed | What to check |
|---|---|---|
| Privacy notice | Any personal data is collected, even an email field | It matches what the product collects today |
| Terms of service | Anyone signs up, buys or posts | Company details and governing law are filled in |
| Refund or cancellation policy | Anything is sold | It is visible before checkout and matches the payment setup |
| Cookie notice and consent | Cookies or trackers that are not strictly needed load | Nothing optional loads before consent; skip the banner when none load |
| Contact for privacy requests | Most privacy regimes | The address works and someone reads it |
| Accessibility statement | Markets with digital accessibility rules `[verify]` | Contrast, keyboard use and alt text were tested |
| Licences for fonts, images and code | Always | Each asset has a licence that covers this use |

## Children's data

- Ask first: could a child use this, or could a child's data reach it through a parent or a school?
- The age at which a person may consent alone differs by regime. Common lines are under 13, under 16 and under 18.
  Mark the line for each market `[verify]` and confirm it with the head of legal agent.
- Below that line, plan verifiable consent from a parent before collecting anything.
- If the product is not meant for children, say so in the terms and do not collect age-revealing data you do not need.

## Marketing email

- Every marketing message carries a working unsubscribe link.
- Bulk senders also add the one-click unsubscribe header that large mailbox providers expect `[verify]`.
- An unsubscribe takes effect within the time your notice promises. Test it once before launch.

## The claim ledger

Every legal statement used to decide a duty goes into the ledger first.

| Id | Claim | Source (law text or regulator page) | Status | Checked on | Checked by |
|---|---|---|---|---|---|
| L-01 | "<what the claim says>" | <link to the primary source> | Verified / Unverified / Wrong | <date> | <name or agent> |

- **Verified:** the primary source says it. It may drive a calendar row.
- **Unverified:** no primary source yet. The row is marked `[verify]` and is not a duty.
- **Wrong:** the source says otherwise. Remove it from every draft and note why.
- Claims from videos, posts or blogs start as Unverified until the primary source is read.
- Fact Checker Agent marks the status. Head of Legal Agent decides what a verified rule means for you.

## Output

```text
Launch: <name>   Checked: <date>
Pages present: <list>   Pages missing: <list>
Children: <in scope / out of scope, why>   Email: <unsubscribe tested yes/no>
Ledger: <n> Verified, <n> Unverified, <n> Wrong
Drafts waiting for a signature: <list and owner>
```
