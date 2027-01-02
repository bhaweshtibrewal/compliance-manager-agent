<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Compliance Manager Agent: When a legal clock starts, know every deadline and who must act by when. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Compliance Manager: see your legal deadlines before they pass

AI compliance tracking agent: an AI agent skill for any AI assistant or agent.

<h3>When a legal clock starts, know every deadline and who must act by when.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.3" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/compliance-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of clock.py: a leak noticed at 14:05 gives a 6 hour deadline in India, 72 hours in the EU and 30 days in California, each with its rule." width="100%"></picture></p>

</div>

**Compliance Manager Agent** is a free, open-source AI agent skill. It turns a leak, an access request or a deletion into exact deadlines with the rule behind each, keeps a calendar of legal duties, files evidence and names gaps with owners. Not legal advice. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>The first hour, in order</h3>

<img align="right" src="assets/row-1.svg" alt="The first hour, in order: quoted from the worked example" width="470">

You get what to do now and what decides the rest.

<br clear="all">

<h3>A clock for one access request</h3>

<img align="right" src="assets/row-2.svg" alt="A clock for one access request: quoted from the worked example" width="470">

It logs the request without a name, finds the deadline and plans an earlier target.

<br clear="all">

<h3>Evidence for every step</h3>

<img align="right" src="assets/row-3.svg" alt="Evidence for every step: quoted from the worked example" width="470">

Each step records what proves it happened, such as the sent message time or the job log id.

<br clear="all">

**What it won't do:** drafting the legal documents or choosing the legal position (use the [Head of Legal Agent](https://github.com/bhaweshtibrewal/head-of-legal-agent)) or contract clauses (use the [Contracts Manager Agent](https://github.com/bhaweshtibrewal/contracts-manager-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Compliance Manager agent helps when a legal clock is running, and before one starts. Not legal advice.

1. **Clock table.** How long, by which rule, with link and date read, for five places and four kinds of event.
2. **Deadlines by script.** An event to a date and time in UTC and local time, with an earlier internal target.
3. **The first hour.** Stop the harm, save the proof, find out which clocks are real.
4. **Drafts with gaps.** For the regulator, for the people and one line for the lawyer.
5. **Privacy requests.** A log without names, a check of who asks and the places to look.
6. **Launch check.** What stops a launch and which legal pages follow from what the product does.
7. **Calendar.** One row per duty with its rule and its proof.
8. **The clocks people forget.** Your own contracts, your host and the weekend.

It drafts and files. A person sends.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/compliance-manager-agent
cd compliance-manager-agent/skills/compliance-manager-agent
python3 scripts/clock.py --start "2026/03/04 14:05" --tz Europe/London --event breach --regimes eu,in,ca | head -16
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/compliance-manager-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only compliance-manager-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by
every crew member) and `.crew/compliance-manager-agent.md` if they exist, asks at most 3 short questions with defaults
and offers to save the answers. They are where their users live, which time zone they work in and whether a customer
contract promises a shorter time. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/compliance-manager-agent/SKILL.md` plus 8 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Write down the start of the clock first: time, zone, who noticed. In UTC and in local time.
- A time limit has its rule, its link and the date it was read. Without them it is "not confirmed", also when you are sure.
- Open the link before anybody acts on a row. Laws change after the date in the table.
- "Not in the table" never means "no deadline".
- The case where no clock starts is written down too, with the reason and the proof.
- Done means proof on file: a sent message with its time, a receipt, a log.
- Never call a company "compliant". Say what was done.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Going live tomorrow. List the duties that kick in on day one plus any we cannot meet yet."
- "A user emailed asking for a copy of all their data. Start the clock."
- "We may have leaked an API key at 14:05. Which notices are due and when?"
- "Build our compliance calendar."
- "Run the weekly duties review."

## Example prompts

```text
Build our compliance calendar. We have users in the EU, the UK and India.

A user emailed asking for a copy of all their data. Start the clock and log it.

We may have leaked an API key at 14:05 London time. Which clocks start, and when are they due?

Run the weekly duties review.
We launch our public site next week. Check the legal pages, children's data and email unsubscribe. Then build the claim ledger.
```

</details>

<details>
<summary><b>What it does not do</b></summary>

## What the script does not do

`clock.py` has time limits for the EU, the UK, India, California and Australia, each with the rule, the link and the date it was read. What we could
not read at the source is marked in the output. It does not know whether a rule applies to you, holidays or what you promised in
your contracts. General information, not legal advice.

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Compliance Manager Agent is one folder in the open Agent Skills format (`skills/compliance-manager-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/compliance-manager-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install compliance-manager-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/compliance-manager-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only compliance-manager-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/compliance-manager-agent
mkdir -p ~/.agents/skills && cp -R compliance-manager-agent/skills/compliance-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Compliance Manager Agent?

Compliance Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It keeps a calendar of legal duties, starts clocks the moment an event occurs, files evidence and names gaps with owners. Not legal advice.

### Does Compliance Manager Agent work with my AI assistant?

Yes. Compliance Manager Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Compliance Manager Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Compliance Manager Agent installed?

Run `npx skills add bhaweshtibrewal/compliance-manager-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Compliance Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install compliance-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/compliance-manager-agent
/plugin install compliance-manager-agent@compliance-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/compliance-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/compliance-manager-agent
cp -R compliance-manager-agent/skills/compliance-manager-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/compliance-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/compliance-manager-agent/SKILL.md          the workflow (Agent Skills format)
skills/compliance-manager-agent/scripts/clock.py  deadlines in UTC and local time
skills/compliance-manager-agent/references/playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
tests/                            offline tests: python3 tests/run_all.py
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
python3 tests/run_all.py   # the tests: standard library only, no network
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/compliance-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/compliance-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Compliance%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/compliance-manager-agent/edit/main/skills/compliance-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Compliance Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
