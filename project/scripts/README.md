# Workspace scripts

These scripts belong to the planning workspace. Product scripts live in each repository.

| Script | Use |
|---|---|
| `heavy` | `bash scripts/heavy [--alone] -- <command>`. Waits for free memory and a low load, then runs the command. `--alone` runs it with no other heavy job beside it. Set `HEAVY_MEM_FLOOR_GB` (default 4) and `HEAVY_LOAD_MAX` to match the machine. Linux only. |
| `owner-script.template.sh` | The shape of a script that the owner runs. Copy it to `scripts/owner/<name>.sh`. |

## Rules for owner scripts

- **One clubbed command.** The owner runs one command for one step. Running it is the go. Chain the parts inside the script. Never ask the owner to run a list.
- **No prompt.** The script never asks a question and never waits for a key. A refusal prints NOT NOW and stops.
- **Read-only parts run first.** The script checks every input and the state of the target by name before its first write. A missing input stops the run at the start with one line that names it.
- **Never edited in place.** A script that the owner has seen does not change under the owner. Write the new version as a new file (`<name>.next.sh`). The parent swaps it in after a rehearsal.
- **Rehearsed in a clean environment.** Run it first with `env -i` and only the variables it needs. A default written as `${X-d}` does not assign the variable. Use `: "${X:=d}"`. A rehearsal calls every script by the same path and mode as the real run. It has a case for each allowed value of each input column.
- **One last good line.** The final line says OK, NOT NOW or FAILED. No best-effort procedure. No printed rollback. A fix goes forward through a landing.
- **A log for each run.** The script writes a log in `scripts/owner/logs/` with mode 600. The log holds no secret.
- Run a script on dev or staging for real only as a parent background job, after a rehearsal and one `check`.
