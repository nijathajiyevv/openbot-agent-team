# Routines

A routine is work that an agent does on a schedule. Nobody is watching when it runs, so its text must be clearer than a chat message.

## Rules for a routine

1. **Write it for a reader who knows nothing.** No "as before", no "the usual file".
2. **Name the tool, the place and the output.**
3. **Say when to stay silent.** A weekly "nothing new" teaches you to ignore the message that matters.
4. **No question can be answered at 6 in the morning.** If the routine needs a decision, it reports and stops.
5. **Read-only by default.** If it must change something, it prepares the change and waits.

## Weekly vault check

- **Agent:** vault librarian
- **When:** Saturday, 06:00
- **If the computer was off:** run once when it is back

```text
Run the weekly read-only check on both vaults. Use your own Git copies, not the live vaults.
Update each copy from the remote. Read each vault's CLAUDE.md. Do all checks in your AGENTS.md
and skip the paths on the keep list. Post the report in the format from AGENTS.md, one block per vault.
Do not change, commit or push anything. Do not ask questions.
If there are no errors and nothing to review, send nothing.
```

## Weekly content review

- **Agent:** content lead
- **When:** Monday, 09:00
- **If the computer was off:** skip, the next one covers it

```text
Read the content calendar and list the posts that are 6 to 8 days old. Read their results with the
skill content-results. Write only the numbers that the page shows. Report: best, worst, likely reason,
one change to test, and how many posts each average has. Prepare the calendar changes as a diff.
Do not save them before the owner approves. If a page needs a sign-in, name it and go on.
```

## Price watch

- **Agent:** shopping researcher
- **When:** every day, 09:00, until the owner says stop

```text
Open the saved product link. Record the price, delivery cost and stock with today's date.
Compare with the last price, the first price and the lowest price.
Report only if the total changed by 3% or more, the stock changed, or the link is dead.
If the page does not open, record "check failed" and do not reuse the old price. Otherwise send nothing.
```
