# Environment change ledger

- Record every environment change at the moment you make it, in `tasks/env-ledger-<task>.md`. Record what changed, why, the exact revert command, and status.
- Restore everything at the end and prove each restoration. Update the status of the entry as you do.
- An entry survives only by the explicit decision of the owner, marked "retained by owner decision".
- Two things are out of bounds regardless of ledgering: anything irreversible, and imported source records that the runbooks say never to change.
