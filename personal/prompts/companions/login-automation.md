# Companion: bounded local test sign-in

Attach alongside `~/.agents/prompts/session.md`, `phase.md`, or `acceptance-loop.md` **only** when the owner authorizes automated sign-in against a local development server.

## Stage 1 read-only inventory

List the local test roles needed by the task before Stage 2. Check that each role comes from the local seed guide or an owner-named environment variable, and state that no remote host receives credentials.

## Strict execution bounds

1. **Localhost only:** automate sign-in only on `localhost` or `127.0.0.1`. Never type third-party, OAuth, staging, or production logins. Inherit an already-signed-in browser profile only when authorized, or ask the owner to sign in manually.
2. **Zero secret exposure:** pass documented local test values directly inside the browser command. Never print passwords, tokens, cookies, or session state to chat, logs, or committed files.
3. **Named session reuse and cleanup:** sign in once per role in a named session (`agent-browser --session <name>`), reuse it across checks, and close the session before reporting.
4. **Stop on MFA, CAPTCHA, or lockouts:** retry a failed local sign-in at most once, then ask the owner to sign in manually.
