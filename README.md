# OpenBot Agent Team

[![check](https://github.com/nijathajiyevv/openbot-agent-team/actions/workflows/check.yml/badge.svg)](https://github.com/nijathajiyevv/openbot-agent-team/actions/workflows/check.yml)

**How I run a small team of AI agents that prepare the work while I make the decisions.**

I use [OpenBot](https://openbot.run) to run several AI agents side by side. Each has one job, its own instructions and its own limits. This repository is the general version of that setup: the agent files, two workflows, scheduled routines, skills, test cases and a chat bridge. Names, accounts and private details are removed, and all examples are made up.

> OpenBot here means the desktop and server app from [openbot.run](https://openbot.run) ([source](https://github.com/openbot-hub/openbot)). Other projects have the same name.

## The team

```mermaid
flowchart TD
    You([You]) <-->|chat| O[Orchestrator]
    O --> K[Vault keeper]
    O --> S[Shopping researcher]
    O --> C[Content lead]
    C --> I[Image maker]
    C --> M[Motion maker]
    C --> V[Video editor]
    C <-->|calendar and facts| K
    K --- N[(Notes vault)]
    L[Vault librarian] -.->|weekly check| N
```

| Agent | Job | Waits for your yes before |
|---|---|---|
| [Orchestrator](agents/orchestrator/AGENTS.md) | Takes chat messages, answers or passes them on | Anything that reaches others or cannot be undone |
| [Vault keeper](agents/vault-keeper/AGENTS.md) | Answers from the notes, edits them | Every change to a note |
| [Vault librarian](agents/vault-librarian/AGENTS.md) | Checks the notes every week | Any fix |
| [Content lead](agents/content-lead/AGENTS.md) | Plans, briefs, writes, checks, learns | Publishing, calendar changes |
| [Image maker](agents/image-maker/AGENTS.md) | Carousels, photo posts, covers | Publishing, replacing a file |
| [Motion maker](agents/motion-maker/AGENTS.md) | Animated explainer videos | Publishing, spending credits |
| [Video editor](agents/video-editor/AGENTS.md) | Turns recordings into finished videos | Publishing, replacing a file |
| [Shopping researcher](agents/shopping-researcher/AGENTS.md) | Finds products, watches prices | Contacting a seller. It never buys |

## Five ideas behind it

1. **People decide, agents prepare.** Reading and drafting are free. Anything that reaches a person, costs money or cannot be undone needs a yes, and that yes covers only what was shown.
2. **One agent, one job.** Short instructions, few tools, and mistakes that are easy to trace.
3. **One source of truth.** Agents share a [notes vault](https://github.com/nijathajiyevv/obsidian-ai-vault), and its rules live inside it.
4. **Say what was not checked.** Every handover includes it. A false "done" is the worst answer an agent can give.
5. **Test the behavior, not the wording.** The [test cases](evals/README.md) describe situations where agents go wrong.

The longer version, with the cost of each idea, is in [Principles](docs/principles.md).

## Use it

1. Read one agent, such as the [vault keeper](agents/vault-keeper/AGENTS.md).
2. Copy [`agents/_template`](agents/_template/AGENTS.md) or an agent that is close to your job.
3. Follow [Setup](docs/setup.md). Start with one agent, not eight.
4. Read [Security](docs/security.md) before you connect an inbox.

The agent files are plain Markdown. They also work as a starting point in other tools that read `AGENTS.md`.

## What is inside

| Folder | What it holds |
|---|---|
| [`agents/`](agents) | One folder per agent: instructions, and a card with model, autonomy level and limits |
| [`workflows/`](workflows) | [Idea to content](workflows/idea-to-content.md), [recording to content](workflows/recording-to-content.md) and the [team rules](workflows/team-rules.md) |
| [`routines/`](routines/README.md) | Scheduled work, with the full text of each routine |
| [`skills/`](skills) | Methods that any agent can use: [inbox triage](skills/inbox-triage/SKILL.md), [content results](skills/content-results/SKILL.md) |
| [`evals/`](evals/README.md) | 15 test cases for agent behavior |
| [`bridges/telegram/`](bridges/telegram/README.md) | A signed bridge from a Telegram bot to an agent, with tests |
| [`templates/`](templates/agent-spec-card.md) | A one-page spec to fill in before you build an agent |
| [`tools/`](tools) | A check that every agent has its limits written down, and a privacy scanner |

## Check it

```bash
pip install -r requirements.txt
python tools/check_team.py
python -m unittest discover -s tests
node --test bridges/telegram/worker.test.mjs
```

GitHub runs the same checks on every push. They test the files and the bridge. They do not run an AI model.

## About

Built by [Nijat Hajiyev](https://github.com/nijathajiyevv), founder of [Nexus Adv](https://nexusadv.com). I build AI systems that take over admin work, and I start with the process, not the tool: *map the work before you automate it.*

License: [MIT](LICENSE). Not affiliated with OpenBot.
