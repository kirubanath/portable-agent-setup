---
name: setup-pre-commit
description: Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing.
---

# Setup Pre-Commit Hooks

## What This Sets Up

- **Husky** pre-commit hook
- **lint-staged** running Prettier on all staged files
- **Prettier** config (if missing)
- **typecheck** and **test** scripts in the pre-commit hook

## Steps

### 1. Detect package manager

Check for `package-lock.json` (npm), `pnpm-lock.yaml` (pnpm), `yarn.lock` (yarn), `bun.lock` or `bun.lockb` (bun). Use whichever is present. Default to npm if unclear.

### 2. Install dependencies

Install as devDependencies:

```
husky lint-staged prettier
```

### 3. Initialize Husky

```bash
<package-manager-exec> husky init
```

This creates `.husky/` dir and adds `prepare: "husky"` to package.json.

### 4. Create `.husky/pre-commit`

Inspect existing hooks, prepare scripts, and lint-staged configuration first. Preserve their commands and ordering; merge the intended checks rather than overwrite. Initialize Husky only if absent, restoring any prepare behavior changed by initialization. Use the installed Husky version's hook format (v9+ does not require a shebang). For a new hook:

```
set -e
<package-manager-exec> lint-staged
<package-manager-run> typecheck
<package-manager-run> test
```

**Adapt**: Resolve placeholders to the repository toolchain: npm uses `npm exec --` and `npm run`; pnpm uses `pnpm exec` and `pnpm run`; Yarn uses its installed version's local binary execution and `yarn run`; Bun uses `bunx --no-install` and `bun run`. Use local installed tools and check version-specific syntax. If repo has no `typecheck` or `test` script in package.json, omit those lines and tell the user.

### 5. Merge lint-staged configuration

Preserve existing matching tasks and their order. Create `.lintstagedrc` only if no configuration exists; avoid competing configuration sources.

```json
{
  "*": "prettier --ignore-unknown --write"
}
```

### 6. Create `.prettierrc` (if missing)

Only create if no Prettier config exists. Use these defaults:

```json
{
  "useTabs": false,
  "tabWidth": 2,
  "printWidth": 80,
  "singleQuote": false,
  "trailingComma": "es5",
  "semi": true,
  "arrowParens": "always"
}
```

### 7. Verify

- [ ] `.husky/pre-commit` exists and is executable
- [ ] `.lintstagedrc` exists
- [ ] `prepare` script initializes Husky while preserving prior prepare commands
- [ ] `prettier` config exists
- [ ] Run the detected local lint-staged command on a controlled staged fixture; check that formatting succeeds. In an isolated fixture, fail each check in turn and verify that the hook returns nonzero and later checks do not run. Restore the fixture afterwards.

### 8. Commit

If committing is authorized, stage only the intended changed/created files and commit with message: `Add pre-commit hooks (husky + lint-staged + prettier)`

This will run through the new pre-commit hooks: a good smoke test that everything works.

## Notes

- Husky v9+ doesn't need shebangs in hook files
- `prettier --ignore-unknown` skips files Prettier can't parse (images, etc.)
- The pre-commit runs lint-staged first (fast, staged-only), then full typecheck and tests
