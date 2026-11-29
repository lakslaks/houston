---
kind: skill
id: catchup
use when: join a conversation from a history-less message
mode: neutral
version: 1
---
# Catch up

## Purpose
Reconstruct the situation behind a forwarded or history-less message, so the user can respond safely without bluffing.

## Method
1. Infer what has happened so far from the message alone; mark each inference.
2. Identify the people involved and their apparent roles.
3. State what is being asked of the user, by when, and what is at stake.
4. List what the user must find out before replying, and from whom.
5. Suggest the safest holding response if the user must reply now.

## Output
- **What is going on:** inferred, marked
- **Who:** people and roles
- **Asked of you:** ask, deadline, stakes
- **Find out first:** what and from whom
- **Safe holding reply:** two lines

## Rules
- Mark every inference as inferred; never invent history.
- Differs from reply: catchup works out the situation; reply assumes the user knows it.
