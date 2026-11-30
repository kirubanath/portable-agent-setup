# Companion: bounded local test sign-in

Attach alongside `~/.agents/prompts/session.md`, `phase.md`, or `acceptance-loop.md` **only** when the owner authorizes automated sign-in against a local development server.

## Strict bounds

1. **Localhost only:** automate sign-in only on `localhost` or `127.0.0.1`. Never enter credentials on staging, production, OAuth third-party providers, or external domains.
2. **Zero secret exposure:** read local test logins only from the local seed guide or an owner-named environment variable. Pass values directly inside the browser command and never print them to chat, logs, or files.
3. **Named session reuse:** sign in once in a named session (`agent-browser --session <name>`) and reuse session state across checks in the same task.
4. **Stop on MFA, CAPTCHA, or lockouts:** never retry a failed sign-in more than once. Ask the owner to sign in manually if the first retry fails, and close the named session when finished.
