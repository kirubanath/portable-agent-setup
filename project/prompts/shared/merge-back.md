# Worktree creation and merge-back

This is the single procedure to create a worktree, work in it, and land it on `<BASE_BRANCH>`. If the card of the repository in `prompts/shared/repos.md` sets a different landing (a pull request, a merge script), the card wins. Never force-push at any step.

## Create

Set up once. Replace `<task>` with the short kebab-case task name:

```bash
git -C "<REPO_PATH>" fetch origin
git -C "<REPO_PATH>" worktree add "<WORKSPACE>/<REPO>-<task>" -b feat/<task> origin/<BASE_BRANCH>
printf '<REPO>-<task>/\n' >> "<WORKSPACE>/.git/info/exclude"
```

Do all work and commits inside the worktree directory. During the work, the `-C` path on every git command is the worktree:

```bash
git -C "<WORKSPACE>/<REPO>-<task>" status --short --branch
```

Push the branch as a remote backup when useful (`git push -u origin HEAD` from the worktree). Never commit on `<BASE_BRANCH>` in the main checkout. Never push `<BASE_BRANCH>` until merge time.

If the task needs its own running stack, create the worktree with the lane tooling of the repository, not with the bare command. Use the lane commands of the repository for its lifecycle (create, up, down, clean). The merge ritual below is unchanged.

## The merge ritual

Merge back only when the work is verified.

1. Rebase the branch onto current `origin/<BASE_BRANCH>`:

   ```bash
   git -C "<WORKSPACE>/<REPO>-<task>" fetch origin
   git -C "<WORKSPACE>/<REPO>-<task>" rebase origin/<BASE_BRANCH>
   ```

2. If the rebase brought in new migrations from another stream, renumber your migrations to keep the sequence contiguous (current maximum plus one). Re-prove migrate up, down, up.
3. If generated artifacts conflicted, take either side. Then regenerate from the merged sources and run the check command.
4. Re-run the focused verification on the rebased branch.
5. Land it:

   ```bash
   git -C "<REPO_PATH>" checkout <BASE_BRANCH>
   git -C "<REPO_PATH>" pull --rebase origin <BASE_BRANCH>
   git -C "<REPO_PATH>" merge --ff-only feat/<task>
   git -C "<REPO_PATH>" push origin <BASE_BRANCH>
   ```

   If `--ff-only` refuses, `origin/<BASE_BRANCH>` moved again. Go back to step 1 and loop.
6. Clean up:

   ```bash
   git -C "<REPO_PATH>" worktree remove "<WORKSPACE>/<REPO>-<task>"
   git -C "<REPO_PATH>" branch -d feat/<task>
   ```

   If you pushed a backup branch, delete it too (`git -C "<REPO_PATH>" push origin --delete feat/<task>`). Remove the `<REPO>-<task>/` line from `<WORKSPACE>/.git/info/exclude`. Retire a lane with the down and clean commands of the repository.

## Parallel addenda

These apply only when the phase prompt carries LANE and MIGRATION_START. In that case, another agent runs a different phase at the same time.

Lane setup (the owner or the first agent runs this once per phase pair):

```bash
printf '<REPO>-<a>/\n<REPO>-<b>/\n' >> "<WORKSPACE>/.git/info/exclude"
```

Then create each lane, bring up its isolated stack and read its ports with the lane commands of the repository. A fresh lane database needs a migrate and a seed once.

Rules while both phases run:

- Export the database URL of your lane before you run tests, migrations or seeds. Both test harnesses honor it.
- Your migration numbers start at MIGRATION_START. Use only your block.
- Do not run migrations or the shared-database suites while the other agent might run them. If you cannot be isolated, ask the owner before each.
- You share one machine with the other agent. Memory is the one resource that does not queue. A machine short of memory kills a process outright. Before a long or memory-heavy command, run it through `bash "<WORKSPACE>/scripts/heavy" -- <command>`. Follow the load limits of the workspace `AGENTS.md`.
- At most three lane stacks run on this machine at once. A full scenario run has the machine to itself. If a fourth stack is needed, the owner pauses one lane first (the down command keeps its volumes).
- Push your BRANCH, not `<BASE_BRANCH>`. When your phase is verified, report that it is ready to land. The first phase to finish lands through the merge ritual above, even while the other still runs. The later phase then follows the "other phase merged first" path below. Never do two merges at once.
- At merge time, merge hand-written files only. For every generated artifact, take either side and regenerate as in step 3 above. If the other phase merged first, do these steps before you push: rebase, renumber your migrations to stay contiguous, regenerate, and re-verify.

After both phases are in, bring down and clean both lanes with the lane commands of the repository.
