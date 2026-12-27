Both come down to preventing silent data loss in multiplayer:

*Cmd+Z:* Users expect undo to reverse _their_ edit, not a teammate's. A room-wide stack silently wipes edits someone else made (even off-screen) and makes two people hitting undo fight each other. Scope undo to each user's own operations, keeping concurrent edits intact.

*Restore snapshot:* Deleting newer versions turns a restore into permanent data loss. If someone picks the wrong snapshot, changes their mind, or needs a line from a later draft, it's gone. Append the restored state as a new latest version so restores stay reversible and auditable.
