# Changelog

All notable changes to Compliance manager are listed here. Versions follow semantic versioning.

## v0.5.3

- Fixed: `clock.py` ignored `--tz` when the start time had its own offset, such as `14:05+00:00`. The local time was missing and a deadline in days could be an hour off after a clock change. It uses the zone you give now.
- Fixed: an `internal_target` in the profile that is not a number, such as `25%`, was replaced by 0.5 without a word. It stops now and says so.
- Fixed: a profile saved with a byte order mark lost its first line, so the time zone could fall back to UTC without a word. It is read now. A profile that is not UTF-8 stops the run with the reason.

## v0.5.2

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.1

- The page has a new title: "Compliance Manager: see your legal deadlines before they pass". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `references/clock-table.md`. Time limits for a breach, an access request, a deletion and an opt-out in the EU, UK, India, California and
  Australia, each with its rule, a link and whether we could read it at the source on 31 December 2026.
- New: `clock.py --event breach --regimes eu,in` takes the durations from that table. `15b` counts business days.
- Fixed: `clock.py --target 50` printed an internal target years after the deadline. A target outside 0 to 1 is refused now, in the
  profile file too.
- Fixed: a start like "31/01/2026 10:00" or "2:05 PM", or a zone like IST, ended in a page of error text. It says in one line what to write now.
  A start without a time of day is refused, because it was read as midnight.
- New: the worked example starts with a leaked key, with drafts for the regulator, the people and the lawyer.
- Changed: a founder without a legal team is the default. `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `compliance-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
