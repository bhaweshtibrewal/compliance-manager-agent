# Launch readiness checklist

Run before a public launch, entry to a new market or a release that changes data flows. Each "no" becomes a gap with
an owner.

## People and contacts

- [ ] A named contact for privacy requests and complaints is published where the law requires.
- [ ] A backup contact exists for when the main one is away.
- [ ] Any required local representative is appointed or the gap is recorded.

## Documents

- [ ] The privacy notice matches what the product collects today.
- [ ] The subprocessor list matches the vendors in use.
- [ ] The terms and data terms carry the right company details.

## Clocks and processes

- [ ] An incident response plan names every clock and its owner.
- [ ] A way to receive, log and answer privacy requests exists.
- [ ] A way to receive and log authority requests exists.
- [ ] Any periodic notice users must receive has a working sender.

## Evidence

- [ ] Backups run and a restore was tested.
- [ ] Logs needed by law are arriving where they should and are kept as long as required.
- [ ] Consent works as described in each region.

## Output

```text
Launch: <name>   Checked: <date>
Ready: <list>
Gaps: <id> <what is missing> | risk | owner | decision by
```

## Public claims and feature status

- [ ] Every feature named on a public page has a status (Live or Rolling out) in one status file.
- [ ] The status flips in that file, not by editing pages.
- [ ] Only Live features are charged for.
- [ ] Every "works with" claim names a runtime or stack that was actually tested; untested ones are not claimed.
