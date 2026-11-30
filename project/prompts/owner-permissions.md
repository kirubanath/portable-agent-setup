# Owner permissions for parent chats

This file records what the owner allowed, in the owner's own words, with the date. Attach it to each new parent chat beside `prompts/parent.md`. It adds to the section "Owner scripts and safety" of `prompts/parent.md`. It does not replace it.

## How to use this file

- Read it at the start. Act on it without a new question to the owner.
- It covers the parent chat of each programme. A build chat, a lead, a fix agent and a Codex worker get no permission from this file.
- This file is a record for agents. It does not change the permission system of Claude Code. If the permission system refuses an action, do not work around it. Give the owner the one command and one line that says the system refused it.
- Add a new entry only with the owner's exact words and the date. Never widen an entry.

## What the owner allowed

Each entry has this shape: the date, the owner's exact words, the context, and the scope.

1. <DATE>, owner's words: "<exact words>". Context: <what the permission system refused or what the parent asked>. Scope: <the programme and the exact actions>.

## What stays with the owner

- A product decision: what a live user sees, a choice between two behaviours, on-screen words.
- A message to a client or to a person outside the company.
- Access for a person, and each action that the permission system refuses.
- Reading or printing `.env` files, keys, tokens, company ids or customer values is never allowed.
