Both prevent teammates from unexpectedly losing work:

- Cmd+Z: People expect undo to revert their own edit, not the room's. With global undo, fixing a typo can silently erase someone else's change elsewhere in the note. Scope Cmd+Z strictly to the local user's recent edits.
- Restore snapshot: Append the older state as a new top version (e.g., "Restored version from Tue 14:20 by [Name]") instead of deleting newer ones. Deleting intervening history wipes the audit trail for superseded edits and makes an accidental rollback irreversible. Appending keeps every version intact so anyone can reverse it in one click.
