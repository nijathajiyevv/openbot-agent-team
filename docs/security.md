# Security

An agent with your files, your browser and your inbox can do real damage by mistake. An instruction lowers the risk. It does not remove it.

## Two kinds of protection

| Soft: the agent is told | Hard: the agent cannot |
|---|---|
| "Ask before you send" | The app has no permission to send |
| "Do not open the private vault" | The folder is not available to that agent |
| "Never print a key" | The key is in a vault that enters it for the agent |
| "Work on a copy" | Git history and a backup |

Use a soft rule for behavior. For anything that you could not forgive, add a hard one.

## Checklist for a new agent

- [ ] It has only the apps that its job needs. A shopping agent does not need your mailbox.
- [ ] Its permission level is the lowest that works.
- [ ] Keys and passwords are in a password store, not in its instructions.
- [ ] Everything that it can delete also exists somewhere else.
- [ ] You know how to stop it, and you have tried it once.

## The dangerous mix

Be careful when one agent has all three:

1. access to private data
2. text from strangers, such as emails, web pages or group chats
3. a way to send something out

Together they allow somebody to hide an instruction in an email and get your data back. Take away one of the three, or put a person's approval on the third.

## Published by mistake?

Change the key first. Then clean the repository.
