# Phase 12: the Pay now button in the invoice email is clear to see

Ordered on 14 May 2026 on the owner's word. The owner said at about 11:40: "the pay now link in the email is too far right. And it's not even visible and it's in black." "It needs to be properly visible right?"

thinking: not set (the default)

## Goal

In each invoice email with a pay link, the Pay now button is at the left, under the text. The button is large. It has the primary button colour of the product. This holds in a light mail client and in a dark mail client.

## Repository

- `billfold` (GitHub `example-org/billfold`). Use a new worktree off `origin/main` (3c41e07ab at 06:17 UTC on 14 May 2026). Follow the card `billfold` in `prompts/shared/repos.md`.
- This phase has no migration.
- The phase lands as one draft pull request.

## The facts

Read `evidence/2026-05-14-feedback-pay-now-button.md` first.

- One function makes the button for each caller: `BuildPayNowButton`, `pkg/mail/render.go:212-219`.
- Today the markup centres the button. It is a table of width 100% with `align="center"`.
- Today the button is near black. The background is `#171717`. The text is `#FAFAFA`.
- Today the button is small. The text is 14px. The padding is 4px 12px.
- The api and worker services hold vendored copies of the function.
- The test `pay_button_test.go` expects the centred markup.

## In

1. `BuildPayNowButton`.
   - Make a left-aligned table cell. Use inline styles only. The markup must be safe for Gmail and Outlook.
   - Use the background and the text colour of the primary button of the pay page. Find the colour in the pay page code. Name the file and the line in the report. Do not invent a colour.
   - Make the text bold and 16px. Set the padding to about 12px 28px. Add a rounded corner as the pay page button has.
   - Add the attributes that keep the colours in a dark mail client, where inline styles allow it. Put a `bgcolor` attribute on the cell. Put a colour on the link.
2. The vendored copies. Use the vendor command of the repository. Then run `make vendor-check`.
3. The test. Change it to the new markup.

## Out

- A new on-screen word. The button keeps its words. Add no fallback line of text.
- The pay page.
- The email text.
- Any other email element.
- The pay link itself.

## Acceptance

- (a) The function gives the same HTML for each caller.
- (b) The tests of the changed packages pass. The runner skips zero tests.
- (c) `make vendor-check` returns 0.
- (d) One look for the owner: `Progress/looks/phase-12/index.html` in this folder.
  - It has four captures of one sample email.
  - Each capture shows before and after side by side.
  - The captures are in a light and in a dark colour scheme, at a desktop width and at a phone width.
  - Make the captures from the real HTML of the function in a local page. Label the page 'Sample email'.
  - Use one browser session. Close it before the report.

## What is critical

The email goes to the customers of live companies. One check agent reads the diff. The check agent looks at these points:

- No word changed.
- The link target is the same.
- The HTML is valid for a mail client.
- The diff changes no file outside the named files.

## What proves it

1. The tests.
2. The captures.
3. The check verdict on line 1 of `phases/12/check.md`.
4. Green CI.

## The owner's steps

None before the release. After the release: one look at a new email of the demo company.
