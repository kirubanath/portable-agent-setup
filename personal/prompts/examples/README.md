# Worked examples

Five filled files from one real small phase, made generic. The product is an invented invoicing app, `billfold`. The phase moves the Pay now button in the invoice email to the left and makes it large and green. Copy the shape, not the content.

| File | What it is | Written by | Read by |
|---|---|---|---|
| `brief.md` | The build brief: which phases run, the limits, who waits | Planning chat (`~/.agents/prompts/parent.md`) | Build chat (`~/.agents/prompts/build.md`) |
| `phase.md` | One phase file: goal, in, out, acceptance, what is critical | Planning chat | Lead (`~/.agents/prompts/lead.md`) |
| `recipe.md` | One worker recipe with literal steps and pass lines | Lead | Code worker (`~/.agents/prompts/shared/recipes.md`) |
| `STATE.md` | The lead's state file part-way through the phase | Lead | A fresh lead that takes over, the build chat |
| `check-verdict.md` | One independent verdict on the diff | Check agent | Build chat, before the push |

## What makes each one good

- **brief.md**: names the phase file, the repository card and the worker config. Says who gave the go to push and where READY goes. Has a checkpoint, not a clock stop.
- **phase.md**: quotes the owner's words. States today's facts with file and line. Has an "Out" list and numbered acceptance that a lead can prove without asking.
- **recipe.md**: names the files the worker owns, nothing more. Every step has an exact command and a literal PASS line. Carries the rulings and the hard stops.
- **STATE.md**: short. One line for each part with its status. Writes down the open point and the next command, so a fresh lead resumes in one read.
- **check-verdict.md**: the verdict on line 1. One line for each critical point with its result, the file, the line and the real output. Separates a fault of the change from a fault of the environment.

The folder `evidence/`, the file `phases/<n>/check.md`, and the words `READY` and `MERGE END` come from the run that these samples show. The prompts do not require them.

`<WORKSPACE>` and `<REPO_PATH>` stay as placeholders. We invented all other names, hashes and numbers.
