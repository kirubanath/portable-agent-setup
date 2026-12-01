# Git worktrees and multi-repo cards

Isolate parallel or multi-sitting work in Git worktrees so branches never collide.

## Single-repo default flow

1. Detect the repository root (`REPO=$(git rev-parse --show-toplevel)`) and remote base branch (`BASE`, usually `origin/main` or `origin/master`).
2. Fetch current remote state before creating a worktree:
   ```bash
   git fetch origin
   ```
3. Place worktrees in a sibling `.worktrees/` folder outside or gitignored inside the project (`<parent>/.worktrees/<repo>-<slug>`):
   ```bash
   git worktree add -b feat/<slug> "../.worktrees/$(basename "$REPO")-<slug>" "$BASE"
   ```
   When running inside Orca and the owner uses Orca worktrees, follow the `orca-cli` skill instead.
4. Do all implementation, commits, and targeted checks inside that worktree path.

## Repository with no remote

When `git remote` prints nothing, use the local base branch (`main` or `master`) as `BASE`. Skip each `git fetch`, each push, and each `gh` command. The phase ends at `READY` with the branch name and head SHA, and the owner does the merge.

## Rebasing and landing

1. Before running final landing gates, fetch and rebase onto the latest remote base branch inside your worktree:
   ```bash
   git fetch origin && git rebase "$BASE"
   ```
2. Run the landing gates in `~/.agents/prompts/shared/verification.md`.
3. Default landing: push the branch (`git push -u origin feat/<slug>`) and open or update a draft pull request with `gh pr create --draft` (following the `pr` skill). In a programme, `build` does this step, and only when the **Push** line of `brief.md` allows it.
4. Direct local merge (only when `./repos.md` or the owner sets `main-direct`): fast-forward the primary checkout only when it has zero local edits. Never run `git stash` and never force-push.

## Cleanup after merge or close

Remove merged temporary worktrees and prune stale metadata:

```bash
git worktree remove "../.worktrees/$(basename "$REPO")-<slug>"
git worktree prune
```

## Optional multi-repo projects (`./repos.md`)

When a workspace spans multiple Git repositories, add `./repos.md` in the root. List each repo path, base branch, gate commands, and landing order. When `./repos.md` is absent, treat the current Git repository as the sole target.
