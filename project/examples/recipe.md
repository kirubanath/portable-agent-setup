# Codex task 12-code: new Pay now button markup

Read-only context: <WORKSPACE>/billfold-pay-12/pkg/mail/render.go lines 195-221, <WORKSPACE>/billfold-pay-12/pkg/mail/pay_button_test.go.
You own only these files: pkg/mail/render.go (function BuildPayNowButton only), pkg/mail/pay_button_test.go, the vendored copies of pkg/mail/render.go under services/api/vendor and services/worker/vendor (made by the vendor command). Touch nothing else.
Worktree: <WORKSPACE>/billfold-pay-12, branch pay-12-pay-now-button. Use `git -C` on every git command.
Make the smallest change that meets the pass lines. Nothing beyond the named files. No new word. No fallback line of text.

## Steps
1. Edit BuildPayNowButton in pkg/mail/render.go. Keep the empty-link rule, the escaping and the label. Replace only the Sprintf format string with exactly this (keep the `%%` and `%s` rules of Sprintf):
   `<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="width:100%%;border-collapse:collapse;"><tr><td align="left" style="padding:16px 0;"><table role="presentation" align="left" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;"><tr><td bgcolor="#1B7A2E" style="background-color:#1B7A2E;border-radius:6px;mso-padding-alt:12px 28px;"><a href="%s" style="display:inline-block;padding:12px 28px;background-color:#1B7A2E;color:#FFFFFF;font-size:16px;line-height:24px;font-weight:700;text-decoration:none;border-radius:6px;">%s</a></td></tr></table></td></tr></table>`
   PASS when: `git -C <worktree> diff --stat` shows render.go with 1 line changed.
2. Edit TestBuildPayNowButton in pkg/mail/pay_button_test.go. Change the expected strings to the new markup: `align="left"` (replaces `align="center"`), `padding:12px 28px`, `background-color:#1B7A2E`, `color:#FFFFFF`, `font-size:16px`, `font-weight:700`. Add `align="center"` to the forbidden list. Keep the link count at one. Add no new test function.
   PASS when: `cd <worktree>/pkg && go test -count=1 ./mail/` prints `ok`.
3. Run `cd <worktree> && make vendor`. Then `git -C <worktree> status --short`.
   PASS when: status lists only render.go, the test file, and render.go under the two services' vendor folders. If other vendor files change, run `git -C <worktree> checkout -- <that file>` for each other file and say so.
4. Run `cd <worktree> && make vendor-check; echo EXIT=$?`.
   PASS when: the last line is `EXIT=0`.
5. Run (after the load check below): `cd <worktree>/services/api && GOFLAGS=-p=4 go test -mod=vendor -count=1 ./internal/invoices/ -run 'PayNow|PayLink'`.
   PASS when: it prints `ok` and no test is skipped. If a test prints SKIP, quote it.
   If a test needs a database: use the lane 3 database. Never use the shared database. A test that fails only because it checks the old markup: change that expected string only in a named file, else hard stop.
6. Run `git -C <worktree> diff --stat` and `git -C <worktree> status --short`. Do not commit.
   PASS when: only the named files changed.

## Write the report
File: <WORKSPACE>/tasks/codex/12-code-report.md, with each step number, command, last 20 lines of real output, PASS or FAIL, the diff stat, anything that did not match, and "Rulings taken".
Write in Simplified Technical English: short active sentences, no semicolons.

## Finish
Send `worker_done` once, with the exact command of your dispatch preamble, `--outcome succeeded` or `failed`, `--report-path` the report. Then end your turn.

## Rulings you take yourself
- `make` reading `.env` is the Makefile's business. Do not read or print .env files.
- If make fails with an sh syntax error: rerun with `SHELL=/bin/bash`.
- A tool missing in the worktree's `.tmp/bin/`: link it from `<REPO_PATH>/.tmp/bin/`.
- Before each heavy job run `uptime` and `free -g`. Start only if load is under 14 and available memory is above 32 GB. Otherwise wait 30 seconds and read again.
- A PASS line that differs only in wording or count while the thing plainly passed: quote the real line and mark PASS.

## Hard stops (escalate and wait for the reply)
A guard refusal (exit 77). A PASS line that still fails after its retry. A change needed outside the owned files. Anything that pushes, deploys, sends or writes to staging or production. Never `git stash`. Never push.
