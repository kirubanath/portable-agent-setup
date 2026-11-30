# The always-on dev machine

## The idea

All work runs on one cloud machine that is always on. The workspace, the repositories, the local app stack, the agent terminal server and the agents live there. The laptop and the phone are only windows into it.

Why this is better than a laptop:
- Agents keep working when you close the laptop or it goes offline.
- The phone can watch a run, answer a question or start a chat.
- Many agents and heavy test jobs need more cores and memory than a laptop has.
- One place holds the truth. Nothing is lost between two computers.

## The picture

```mermaid
flowchart LR
  subgraph Clients
    direction TB
    Laptop[Laptop with agent app]
    Phone[Phone with agent app]
  end
  subgraph Network
    direction TB
    Private[Private network, sync]
    Relay[App relay, async]
  end
  subgraph Machine[Dev machine, always on]
    direction TB
    Server[Agent terminal server, stateful]
    Agents[Claude and Codex agents]
    Desktop[Remote desktop]
    Stack[Local app stack in Docker]
    Jobs[Cleanup and guard jobs]
  end
  subgraph Storage
    direction TB
    Disk[Disk: workspace and chats]
    DB[Local database]
    Snap[Daily disk snapshots]
  end
  subgraph External
    direction TB
    Git[Git hosting]
    Servers[Staging and production]
    APIs[Model APIs]
  end
  Laptop --> Private
  Phone --> Relay
  Private --> Server
  Private --> Desktop
  Relay --> Server
  Server --> Agents
  Agents --> Stack
  Agents --> Disk
  Stack --> DB
  Jobs --> Disk
  Disk --> Snap
  Agents --> Git
  Agents --> Servers
  Agents --> APIs
```

## Size it

| Item | Start with | Why |
|---|---|---|
| Cores | 16 (`<CORES>`) | The load limits in the prompts come from the core count |
| Memory | 128 GB, a memory-optimized type | 64 GB froze with many agents. One large compiled test build can take 20 GB |
| Swap | 16 GB swap file, `vm.swappiness=10` | A memory spike becomes a slowdown, not a crash |
| Disk | 512 GB | Build caches grow by many GB each hour when agents build in many worktrees |
| Snapshots | Daily disk snapshot from the cloud provider | A bad night costs one day, not the machine |

Change the size later: stop the machine, change the instance type, start it. The private network does not use the public address, so a new one does no harm.

## Reach it: private network only

- Put the machine on a private mesh network (a VPN that gives each device a name). Open no port to the internet.
- Reach it by name over SSH. Sign the SSH in with the mesh network, so you need no keys on each device.
- Turn off key expiry for the machine on the mesh network. An expired key locks you out of an unattended machine.
- Run the agent terminal server as a user service on the private address. Pair the laptop and the phone with it. A pairing code is a credential. Never print it in a chat or a log.

## The remote desktop

Some tasks need a visible browser: a sign-in, a captcha, a two-factor code. A headless machine has no screen, so it runs a remote desktop.

- Run a virtual desktop session that is always on. Serve it over HTTPS on the private network only. Renew its certificate by a monthly timer.
- The owner opens the desktop in a browser tab, signs in one time in a headed browser, and the browser profile keeps the login.
- Never hard-code `DISPLAY`. Use a helper that prints the display of the live session. Example: `DISPLAY=$(<display-helper>) agent-browser --session <name> --headed --profile ~/.agent-browser/profiles/signed-in open <url>`.
- `dev-machine/dev-display.sh` reads `DISPLAY`, `XAUTHORITY` and the session bus from the live desktop session. Source it from the shell profile.

## What keeps it healthy

| Job | When | What it does | File |
|---|---|---|---|
| Daily cleanup and disk watch | Systemd user timer, 04:00 | Archives merged clean worktrees as patches. Prunes Docker items older than 7 days. Caps the Docker build cache at 25 GB and the Go cache at 50 GB. Deletes logs older than 14 days. Warns above 70% disk. Empties every rebuildable cache above 80%. Lists agents that run more than 6 hours. Writes `~/logs/cleanup-<date>.md` | `dev-machine/daily-cleanup` and its two units |
| Nightly cleanup | Cron, 02:10 | Docker build cache older than 48 hours, dangling images | `dev-machine/cleanup.sh nightly` |
| Weekly cleanup | Cron, Sunday 02:40 | Unused images older than 7 days, the Go build cache. Skips when a build or test job runs | `dev-machine/cleanup.sh weekly` |
| Cache trim | Cron, every 6 hours | Go cache entries unused for 6 hours, Docker build cache older than 12 hours | `dev-machine/cache-trim.sh` |
| Memory guard | Always (earlyoom) | Kills the largest compiler or test binary before memory runs out. Protects the database, Docker, SSH and the agents | One config line, below |
| Safe restart | Nightly | Restarts after an update only when no agent works and the load is low. Automatic restart after updates is off | Write your own. The rule is the point |

None of these jobs touches a volume, a workspace, a chat or unmerged work.

Memory guard config in `/etc/default/earlyoom`:

```
EARLYOOM_ARGS="-m 6 -s 100 -r 0 --prefer (^(go|gcc|cc1|node|next-server|codex|esbuild)$|\.test$) --avoid ^(postgres|dockerd|containerd|sshd|claude|tmux)$"
```

Install the scripts: copy them to `~/.local/bin`, the units to `~/.config/systemd/user/`, and add the cron lines from each script header with `crontab -e`. Run `loginctl enable-linger $USER`, so user services run with nobody signed in. Fill `<WORKSPACE>` and `<BASE_BRANCH>` in `daily-cleanup`.

## Known traps and their fixes

| Symptom | Cause | Fix |
|---|---|---|
| Machine offline, the cloud health check fails | The network address lease ran out after a renewal failed during a memory spike | Mark the network card `critical: true` in netplan, so the address never expires. Add swap. Restart through the cloud console |
| Machine frozen, health checks pass | Many agents ran heavy jobs at once. Memory and swap filled. The kernel killed no process | A larger memory size, the memory guard, the load rule in the prompts |
| Overnight runs killed at 03:00 | Automatic restart after security updates | Turn it off. Use a safe restart that checks for working agents |
| Disk above 90% | The Go build cache grew to more than 200 GB from the build lanes. Go never trims it | The cache trim and the cleanup jobs above |
| Headless browser hangs 60 seconds, then fails | Chrome waits on a desktop portal when the shell has a display and a session bus | Start it with `env -u DISPLAY -u WAYLAND_DISPLAY DBUS_SESSION_BUS_ADDRESS=disabled:` |
| Browser: "Chrome exited early" | Ubuntu blocks the user namespaces of the Chrome sandbox | An AppArmor profile that allows them for the test browsers |
| Codex: "bwrap: loopback" errors, every command asks to leave the sandbox | The same block for the Codex sandbox | An AppArmor profile for `bwrap` |
| Question marks in place of symbols in the desktop terminal | The desktop session starts without a locale | Load the locale in the session start script. Set `LANG=C.UTF-8` in `~/.bashrc` |
| App stack down after a restart | The containers have no restart policy | A user service that starts the stack at boot |
| Codex cannot update itself | A system-wide install | Set the npm prefix to `~/.local` |
| `pkill` over SSH kills the SSH command | The pattern matches its own command line | Bracket the pattern: `pkill -f "[o]rca serve"` |

## New machine: checklist

1. Create the machine from the size table. Turn on daily disk snapshots.
2. Join the private network. Turn off key expiry. Check SSH by name.
3. Add the swap file and the kept network address. Install and configure earlyoom.
4. Turn off automatic restart after updates. Add a safe restart.
5. Install the tools in `MACHINE.md`, section (a). Then run `./install.sh personal --apply` and `./install.sh machine --apply`.
6. Add the AppArmor profiles for the test browsers and `bwrap`. Check `agent-browser` and one Codex command.
7. Set up the remote desktop, its certificate timer and the display helper. Sign in one time in a headed browser.
8. Start the agent terminal server as a user service. Pair the laptop and the phone.
9. Install the cleanup, cache trim and daily cleanup jobs. Run `systemctl --user enable --now daily-cleanup.timer`. Read the first report.
10. Copy the workspace, start the local app stack as a boot service, and sign in to each tool.
11. Restart the machine one time. Check that the services, the stack and the desktop come back by themselves.
