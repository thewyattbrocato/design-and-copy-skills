Routine backup success shouldn't interrupt users. A 3am push wakes people for non-actionable news and trains them to mute notifications, so real failures get missed. A blocking modal steals focus when no decision is needed, and red signals an error, making users think the backup failed.

Keep successful backups silent instead: update a "Last backup" timestamp and status in the backup view, or log it in history. Reserve persistent errors, push, and email strictly for failures that need action. If users want confirmation, offer an opt-in digest respecting quiet hours.
