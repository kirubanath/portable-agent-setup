# Optional companion: wait for other lanes before starting

This document is not an entry prompt. It applies only when the owner attaches it in the same message as `prompts/phase.md`. Its attachment means the phase must not begin until other runs have landed on `<BASE_BRANCH>`. The session waits and spends nothing. It starts itself when the other runs are in.

## What this changes

Exactly one thing: when Stage 1 begins. Everything else in the phase contract stands. Every other attached companion governs its own concern unchanged. In particular, this document grants no authority. With `prompts/unattended.md` also attached, the run proceeds into Stage 2 on its own when the gate opens. Without it, the gate opening is simply when the ordinary Stage 1 briefing is posted.

## The field

- **WAIT_FOR** (required): the lanes to wait for, by their labels, for example `WAIT_FOR: P1, P2, P3, P4`. If it is missing from the owner's message, ask once and wait.
- **WAIT_FIRST** (optional, default 4 hours): how long to sleep before the first poll, when the lanes are not already in.
- **WAIT_EVERY** (optional, default 30 minutes): the poll interval after that.

The gate gives up after twelve hours of polling. It wakes you to report. It does not wait forever.

## Before you wait, derive only the gate inputs

Read only the named lane documents and their final handoff/ledger locators. Use them to fill the gate table below. This is metadata for the wait. It is not Stage 1. Before the gate opens, do not create a worktree, do not inspect product code, and do not preflight the stack. Those checks would become stale while the prerequisite lanes change the code. First derive and validate the inputs. Then run one bounded background gate command. All phase understanding and preflight happen after its explicit gate-open result.

## How to know a lane has finished

Two signals are required. Neither signal is sufficient alone.

- **Its work is on freshly fetched `origin/<BASE_BRANCH>`.** Freshly fetch and prune remote references. Then prove ancestry of every available local and remote lane tip. A stale local tip must not hide newer remote work. When both refs are absent, use only one of two things. The first is a tip already proven landed while its final marker was observed. The second is the exact final commit named by its receipt. A missing branch is not proof. Someone could have deleted it without landing. An unavailable revision or failed fetch keeps the gate closed.
- **Its final ledger entry is written.** Every phase document ends with a testing task. That task appends a line to its ledger document. That task is the last task. So that line is the one marker that cannot appear while the lane is still working.

These other candidates each fail in a way that costs a night:

- **The worktree being gone** is cosmetic cleanup at the very end of the ritual. A lane that lands and skips it has still landed. A gate that requires it waits forever.
- **The checklist in `tasks/todo-phase-<lane>.md` having no unchecked box** is written by the lane itself. A run that dies just after its merge leaves a box unticked. Then the gate hangs.
- **The per-task ledger entries** are appended as each task lands. So they appear long before the lane is done. Only the final testing entry marks the end.

A tip observed before the final marker is not retained as final proof. Available unlanded work invalidates remembered proof. A final marker must identify the current lane completion. It must not identify an older run or quoted example. If its identity is uncertain, keep the gate closed and report that evidence gap. The gate proves revision ancestry and the written completion signal. It does not prove live acceptance. It does not prove deployment. It does not prove that a stale marker accurately describes later code.

Log the unchecked count from the lane's checklist anyway. Read it together with a branch that is still open. The two together show the difference between two lanes. One lane is progressing. The other lane stopped and is waiting for the owner. The count reads `na` when a lane names its checklist something other than `tasks/todo-phase-<label>.md`. This costs nothing, because the count gates nothing.

## Deriving the three values per lane

For each lane in WAIT_FOR, open its phase document, normally in `docs_<name>/phases/`. Read these three values:

- **its branch**, named in the Landing row of the header table,
- **the file its last task appends to**, named in the Ledger block of that task,
- **the first words of that entry**, for example `- Phase P1 testing`.

If a document does not state one of the three, say so in one line and ask. Never invent a branch name or a marker. Use the currently named ledger/handoff path. Do not use a historical foundation path or a copied example. A completed lane can have its branch already removed. In that case, also derive the exact landed commit from its final receipt. Never substitute an unrelated `<BASE_BRANCH>` commit. A phase can land directly on `<BASE_BRANCH>` with no branch. Then the branch test is trivially true, and its ledger marker alone carries the gate. Say so when you report.

## The gate

Fill the table from the values above. Run the gate command once, in the background, after you derive these gate inputs and before Stage 1. It checks immediately, so re-sending the same kickoff line after a stop is safe. Then it sleeps and polls. It exits only when every lane is in.

```bash
W="<WORKSPACE>"; M="<REPO_PATH>"
LOG='<WORKSPACE>/tmp/wait-for-lanes-<phase-name>.log'  # replace with this phase's unique log path
FIRST=14400   # WAIT_FIRST in seconds
EVERY=1800    # WAIT_EVERY in seconds
# Fill actual rows: label|branch or - for main-direct|current ledger path|exact final marker|landed SHA or -
# Derive these values from the named lane documents and final receipts. No historical example rows are defaults.
LANES=''
[ -n "$LANES" ] || { echo 'GATE INPUT ERROR: fill the actual lane table'; exit 2; }
case "$LOG" in *'<'*|*'>'*) echo 'GATE INPUT ERROR: replace the log placeholder'; exit 2 ;; esac
case "$FIRST:$EVERY" in *[!0-9:]*|:*|*:) echo 'GATE INPUT ERROR: timings must be integers'; exit 2 ;; esac
[ "$EVERY" -gt 0 ] || { echo 'GATE INPUT ERROR: positive polling interval required'; exit 2; }
PROOFS=$(mktemp -d /tmp/lane-proof.XXXXXX) || exit 2
trap 'rm -rf "$PROOFS"' EXIT
ready() {
  git -C "$M" fetch -q --prune origin || { echo 'GATE ERROR: fetch failed' >> "$LOG"; return 2; }
  local out=0 count=0 label br file marker receipt_sha tip local_tip remote_tip landed led un extra
  while IFS='|' read -r label br file marker receipt_sha extra; do
    [ -z "$label" ] && continue
    count=$((count + 1))
    case "$label" in *[!A-Za-z0-9_-]*) echo 'GATE INPUT ERROR: invalid label' >> "$LOG"; return 2 ;; esac
    [ -n "$br" ] && [ -n "$file" ] && [ -n "$marker" ] && [ -n "$receipt_sha" ] && [ -z "$extra" ] || return 2
    case "$receipt_sha" in -) ;; *[!0-9a-fA-F]*) return 2 ;; *) [ "${#receipt_sha}" -ge 7 ] && [ "${#receipt_sha}" -le 40 ] || return 2 ;; esac
    [ -f "$W/$file" ] || { echo "GATE ERROR: ledger missing for $label" >> "$LOG"; return 2; }
    led=0
    awk -v marker="$marker" 'index($0,marker)==1 { found=1 } END { exit !found }' "$W/$file" && led=1
    landed=0; tip=''; local_tip=''; remote_tip=''
    if [ "$br" = - ]; then
      landed=1  # explicitly main-direct; final completion marker is still required
    else
      local_tip=$(git -C "$M" rev-parse --verify "refs/heads/$br^{commit}" 2>/dev/null) || local_tip=''
      remote_tip=$(git -C "$M" rev-parse --verify "refs/remotes/origin/$br^{commit}" 2>/dev/null) || remote_tip=''
      if [ -n "$local_tip$remote_tip" ]; then
        landed=1
        for tip in "$local_tip" "$remote_tip"; do
          [ -z "$tip" ] && continue
          git -C "$M" merge-base --is-ancestor "$tip" origin/<BASE_BRANCH> 2>/dev/null || landed=0
        done
        # Only remember a proven landed tip observed with the final marker.
        # Any available unlanded work invalidates an earlier remembered proof.
        if [ "$landed" = 1 ] && [ "$led" = 1 ]; then
          printf '%s' "${remote_tip:-$local_tip}" > "$PROOFS/$label"
        else
          rm -f "$PROOFS/$label"
        fi
      else
        if [ "$receipt_sha" != - ]; then tip=$receipt_sha;
        elif [ -f "$PROOFS/$label" ]; then tip=$(cat "$PROOFS/$label"); fi
        if [ -n "$tip" ] && git -C "$M" merge-base --is-ancestor "$tip" origin/<BASE_BRANCH> 2>/dev/null; then landed=1; fi
      fi
      if [ "$receipt_sha" != - ]; then
        git -C "$M" merge-base --is-ancestor "$receipt_sha" origin/<BASE_BRANCH> 2>/dev/null || landed=0
      fi
    fi
    un=$(grep -c -- '- \[ \]' "$W/tasks/todo-phase-$label.md" 2>/dev/null) || un=na
    printf '%s %-4s landed=%s ledger=%s unchecked=%s\n' "$(date +%H:%M)" "$label" "$landed" "$led" "$un" >> "$LOG"
    [ "$landed" = 1 ] && [ "$led" = 1 ] || out=1
  done <<EOF
$LANES
EOF
  [ "$count" -gt 0 ] || return 2
  return "$out"
}
poll() {
  ready; result=$?
  [ "$result" -ne 2 ] || { echo "GATE ERROR: do not begin; see $LOG"; exit 2; }
  return "$result"
}
: > "$LOG"
if ! poll; then
  sleep "$FIRST"
  deadline=$((SECONDS + 43200))
  until poll; do
    [ "$SECONDS" -lt "$deadline" ] || { echo "GATE TIMEOUT: do not begin; see $LOG"; exit 1; }
    remaining=$((deadline - SECONDS)); pause=$EVERY
    [ "$pause" -le "$remaining" ] || pause=$remaining
    sleep "$pause"
  done
fi
echo 'GATE OPEN: every lane in WAIT_FOR has landed and has its final marker'
```

One background command, one wake. Never poll in the foreground. Never wake yourself early to look. While the command runs, this session costs nothing. Name the exact phase-specific `LOG` path when you start the wait. The owner can read that file at any time, because the command writes it. You do not write it.

## When it wakes you

`GATE OPEN` means begin. Run the phase contract from the top, with whatever the other attached companions say about the Stage 1 gate.

`GATE ERROR` or `GATE INPUT ERROR` means do not begin. Preserve the exact failing input or check and report it. `GATE TIMEOUT` means do not begin. Read the log. Say in one line which lanes are still out. Say in the same line whether their unchecked counts have moved since the first poll. Then wait for the owner. A lane whose count has not moved for hours has stopped and needs the owner.

## Expect the code to have moved, and do not stop for it

Your phase file was written before the lanes you waited for changed the same code. File and line references, counts, string positions and the exact shape of what you are about to edit will not match. That is the work you waited for landing. It is not a contradiction. It is never a reason to stop. Find each thing by searching for the thing itself. Correct the phase file as you go. Carry on. The escape hatch is for a fact that makes a task impossible or wrong.

## What this does not change

Nothing else. The phase file is still the plan. The stop conditions are still the stop conditions of the phase file. The landing rules are unchanged. This document authorizes no edit, no login, no deployment and no push that the contract and the other companions did not already authorize.
