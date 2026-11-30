PASS WITH NOTES

# Phase 12 check: the Pay now button in the invoice email

- Worktree: `<WORKSPACE>/billfold-pay-12`
- Head: `9a2f4c1d7e3b5a60c8d2e4f1a9b7c3d5e6f80a12`
- Base: `origin/main` `5e8b1f3a90c4d27e6b1a3f5c8d9e0b2a4c6f7d81`
- Inputs: the phase file, the lead report and `git diff origin/main...HEAD`. The check read no history of the phase.
- Accepted decision, not a finding: the button colour is green `#1B7A2E` with white text.

## Verdict per point

### 1. No on-screen word changed: CONFIRMED

- The label comes from `PayNowLabel` (`pkg/mail/render.go:204`, `"Pay now"`). The diff does not change this line.
- The format string at `pkg/mail/render.go:218` changes only attributes and inline styles. The label stays `%s` with `PayNowLabel`.
- The diff adds no fallback line of text.

### 2. The link target and its escaping are the same: CONFIRMED

- `escaped := html.EscapeString(link)` is not changed (`pkg/mail/render.go:217`).
- The link is `<a href="%s"` with `escaped` before and after the change. The function has one link.
- The test keeps the assertion `href="https://pay.example.test/inv?a=1&amp;b=&#34;quoted&#34;"`.

### 3. The HTML is safe for Gmail and Outlook: CONFIRMED

- The new markup has inline `style` attributes only.
- It has no `class` attribute, no `<style>`, no `<script>`, no `<img>` and no `var(`. The test forbids these strings and also `align="center"`.
- The cell has `bgcolor="#1B7A2E"` and `background-color:#1B7A2E`. The link has `color:#FFFFFF`.
- The cell has `mso-padding-alt:12px 28px` for Outlook. Outlook does not show `border-radius`, so the corners are square in Outlook. This is acceptable.

### 4. The same HTML for each caller, and the vendored copies: CONFIRMED

- Each caller outside `vendor/` calls `mail.BuildPayNowButton`. Callers: `services/api/internal/invoices/send.go:88`, `reminders.go:141`, `services/worker/internal/jobs/dunning.go:203`. The diff changes no caller.
- `cmp pkg/mail/render.go services/<s>/vendor/example.org/billfold/pkg/mail/render.go` gives no difference for `api` and `worker`.

### 5. No file changed outside the named files: CONFIRMED

- `git diff --name-only origin/main...HEAD` gives 4 files: `pkg/mail/pay_button_test.go`, `pkg/mail/render.go` and the two vendored copies of `render.go`.
- Note: `make vendor` left 6 untracked files in the worktree (`go.work`, `go.work.sum` and `.swp` files under `vendor/`). They are not in the commit. Remove them when you clean the worktree.

### 6. Rerun of the tests and the vendor check on the head: CONFIRMED, with one test that fails only for the missing database

- `uptime` before the run: load average 6.10 for 1 minute. This is under 14.
- Command: `cd pkg && GOFLAGS=-p=4 DATABASE_URL=postgres://localhost:1/none go test -count=1 -v ./mail/...`
- Result: 118 `--- PASS` lines, 1 `--- FAIL` line, 0 `--- SKIP` lines. `--- PASS: TestBuildPayNowButton`.
- The one failure: `TestSeedRunsOverTheView` (`pkg/mail/seed_view_test.go:27`), "connect: connection refused". This test fails, not skips, when no database is available. The diff does not touch this test. It is a missing-database failure, not a fault of this change.
- `make vendor-check`: output "Vendored copies are current.", exit 0.

### 7. Ancestry and commit count: CONFIRMED

- `git merge-base --is-ancestor origin/main HEAD` returns 0.
- `git rev-list --count origin/main..HEAD` gives `1`.

## Notes for the build chat

1. Remove the 6 untracked files that `make vendor` made when you clean the worktree (point 5).
2. `TestSeedRunsOverTheView` needs a database. CI gives one. Green CI on the pull request is the proof for `pkg/mail` as a whole (point 6).
