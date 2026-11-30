# Brief

This file states what the build chat runs now. It lists the phases in order with lane and migration block. It lists what waits for the owner. It states the limits of the machine. It states what is not in this run.

Read the card for the repository first.

## Limits

- Checkpoint time (report written, run continues): <CHECKPOINT_TIME>
- A build chat runs until the brief has no work left. It never stops at a clock time. At the checkpoint time in the brief it writes the report and continues. It restarts itself at its limit. It stops early only when something is broken that a restart cannot cure, or when the parent or the owner says stop. In the day it holds a landing while the owner is looking at a lane (the parent says so) and keeps the load rule.
