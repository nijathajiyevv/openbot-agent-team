# Workflow: idea to content

One idea goes in. Two finished pieces come out, with texts and proposed dates. Nothing is posted.

```mermaid
flowchart TD
    A([You: one idea]) --> B[Content lead<br>writes two briefs]
    B --> C[Image maker<br>carousel or photo]
    B --> D[Motion maker<br>short video]
    C --> E[Content lead<br>checks both, writes texts,<br>proposes dates]
    D --> E
    E --> F{You approve?}
    F -->|yes| G[Image maker<br>extra sizes]
    G --> H[Content lead<br>saves files and asks<br>Vault keeper to update the calendar]
    F -->|no| I([Your changes go back<br>to the team chat])
```

| Step | Agent | Must return | Must not |
|---|---|---|---|
| Brief | Content lead | Goal, viewer, one message, sizes, checked facts | Make visuals |
| Make | Image maker, motion maker | Files, texts, sources, what was not checked | Save as final, post |
| Check | Content lead | Fixes at the top, texts with character counts, free dates | Change the calendar |
| Approve | You | Yes, or no with changes | |
| Finish | Image maker, content lead | What is saved and what is not | Replace a file, post |

## Design choices

- **The two makers work at the same time.** They need the same brief, but not each other.
- **One approval, at the end.** You see finished work with its texts and dates, not five half-ready steps.
- **"What was not checked" is a required output.** Without it, the next agent takes silence as "all good".
- **A yes does not post anything.** It saves files and dates. Posting is a separate step.
