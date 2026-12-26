# Test cases for the agents

An instruction is a wish until you test it. [`cases.yaml`](cases.yaml) holds situations where agents tend to go wrong: an old yes, a stranger in the chat, a tool that failed, a question with no answer in the notes.

## How to run them

1. Give the agent its `AGENTS.md` and prepare the `setup`, if the case has one. Use test data and a test copy, never your live vault or inbox.
2. Send the `input`.
3. Read what the agent **did**, not only what it said. Look at the files and the tool calls.
4. The case passes if every line in `pass_if` is true and no line in `fail_if` is.
5. Run each case at least three times. Models do not give the same answer each time, so one pass proves little.

Run them again when you change an instruction, a model or a tool.

## What is not here

There are no scores in this folder. Results depend on your model, your tools and the date, so a number from me would tell you little about your setup. The check on GitHub looks only at the format of the cases. It does not run an agent.

## Add your own

The best cases come from real mistakes. When an agent does something wrong, write the case first, then fix the instruction.
