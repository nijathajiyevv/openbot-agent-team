# Agent spec card

Fill in one page before you build an agent. If you cannot fill it in, the job is not clear enough yet.

**Agent:** 
**Owner (a person):** 

## Goal

What it produces, in one sentence:

## Quality

| Measure | Minimum | Target |
|---|---|---|
| Correct results |  |  |
| Must always include |  |  |
| Longest time per item |  |  |

## Limits

| | |
|---|---|
| It may |  |
| It must never |  |
| It may, but only when |  |
| It hands over to a person when |  |

Good reasons to hand over: money above a limit, a message to someone outside, personal data, an error from a tool, or simply not being sure.

## Autonomy

| Level | Name | Meaning |
|---|---|---|
| 1 | Suggest | The agent suggests. A person decides and acts |
| 2 | Draft | The agent prepares. A person approves every output |
| 3 | Sample | The agent acts. A person checks a sample |
| 4 | Exceptions | The agent acts. A person sees only flagged cases |

Start at level 2 or lower. My rule of thumb for work that you can count: move up one level after 30 days with under 2% errors, and move down one level above 5%.

Some actions stay at level 2 whatever the numbers say: messages to people, payments, and anything that cannot be undone.

## Stop plan

How to switch it off, and how the work continues by hand:
