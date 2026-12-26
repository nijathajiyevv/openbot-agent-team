# Setup

You need [OpenBot](https://openbot.run) and an account with at least one model provider that it supports. The agent files are plain Markdown, so most of this also works in another tool that reads `AGENTS.md`.

## Start with one agent

Do not build the whole team on the first day.

1. Choose work that you do every week and can describe in five steps.
2. Fill in the [agent spec card](../templates/agent-spec-card.md).
3. In OpenBot, create an agent. Use the `name` and `description` from the `card.yaml` file. Other agents read the description to decide who gets a task, so write it for them.
4. Put the text from `AGENTS.md` in the agent's instructions. OpenBot keeps it in a file named `AGENTS.md` in the agent's own folder.
5. Connect only the apps that the card lists.
6. Choose the permission level. OpenBot can give an agent full access to your computer. Choose a narrower level when the job allows it.
7. Try three cases from [`evals`](../evals/README.md) before you give it real work.

## A sensible order

| Step | Add | Why now |
|---|---|---|
| 1 | Vault keeper | The team needs a memory first |
| 2 | One maker or researcher | A result that you can see and judge |
| 3 | Vault librarian with a weekly routine | Read-only, so it is a safe first schedule |
| 4 | Content lead and a shared channel | Only when two agents need the same brief |
| 5 | Orchestrator in a chat app | Last, because it opens a door to all others |

## Where private details go

The files here say "listed in your private settings". Keep names, phone numbers, addresses and account names in your own copy only. If you publish your version, run:

```bash
python tools/privacy_scan.py .
```

## Add a skill

A skill is a folder with a `SKILL.md` file. In OpenBot, ask an agent to create a skill from the folder, and then choose which agents may use it. Read a skill before you install it: it is a set of instructions that your agent will follow.
