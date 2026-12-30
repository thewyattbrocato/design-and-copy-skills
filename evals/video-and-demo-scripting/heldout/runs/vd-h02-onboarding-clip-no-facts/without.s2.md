# Dockyard Welcome Video (0:60)

**Audience:** New Dockyard users
**Tone:** Friendly, calm, practical
**Voiceover:** About 120 words, leaving room for pauses and screen action

| Time | Visual | Voiceover | On-screen text |
|---|---|---|---|
| 0:00–0:08 | Dockyard logo, then a slow push into the dashboard | "Welcome to Dockyard, our internal deploy dashboard. In the next minute, you'll see three things it helps you do." | Welcome to Dockyard |
| 0:08–0:22 | Screen capture: active services view. Highlight the list, then one service. | "First, see what's running. Dockyard shows your active services, so you have a place to start when you want to know what's live." | See active services |
| 0:22–0:36 | Screen capture: recent pull-request previews. Cursor opens one preview. | "Next, check recent pull-request previews. They're a handy way to look at a proposed change and share feedback with your team." | Review PR previews |
| 0:36–0:50 | Screen capture: rollback control for a sample service. Zoom in, and stop before confirming. | "And if a release goes wrong, engineers can roll it back from Dockyard. Before you do, check that you've picked the right service and release." | Roll back a bad release |
| 0:50–1:00 | Pull back to the full dashboard, then end card with logo | "Services, previews, and rollbacks: that's your quick tour. Open Dockyard, take a look around, and get to know what your team is shipping." | Services · Previews · Rollbacks |

## Notes for the video editor
- **Screen captures:** Record from a demo or staging environment if you have one. Use sample data, and blur any secrets, customer names or internal URLs.
- **Labels:** The on-screen text describes features and isn't meant to quote menu names. Keep callouts pointing at the real UI without renaming anything.
- **Rollback shot:** Don't trigger a real rollback. Avoid progress animations or time-lapses that suggest how long one takes.
- **Music:** Light and unobtrusive, ducked under the voiceover.

## Check before publishing
- **Previews:** I assumed people can open a preview from Dockyard and use it to give feedback. Feedback may happen elsewhere, such as in the pull request.
- **Rollback:** Confirm that the release picker implied by "right service and release" matches how rollback works. Also confirm whether engineers need particular permissions or approvals.

You don't need menu labels, rollback timing or customer numbers for this version, since the script doesn't mention them.
