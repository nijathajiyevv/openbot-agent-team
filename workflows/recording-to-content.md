# Workflow: recording to content

You record once. The team makes one edited video and two more pieces from the same message.

```mermaid
flowchart TD
    A([You: a recording]) --> B[Content lead<br>reads the transcript, writes the brief]
    B --> C[Video editor<br>edits a copy]
    C --> D[Image maker<br>carousel version]
    C --> E[Motion maker<br>animated version]
    C --> F[Content lead<br>checks all three, writes texts]
    D --> F
    E --> F
    F --> G{You approve?}
    G -->|yes| H[Image maker<br>extra sizes]
    H --> I[Content lead<br>saves files, prepares the calendar]
    G -->|no| J([Your changes go back<br>to the team chat])
```

## Design choices

- **The edit comes first.** The other two pieces use the corrected transcript, so a wrong word is fixed once.
- **No new facts.** The carousel may only say what the video says, unless the maker gives a source.
- **Each version is planned as its own piece.** A cut-down copy of the video is not a carousel.
- **Different weeks.** Three versions of one idea do not go out in the same week.
