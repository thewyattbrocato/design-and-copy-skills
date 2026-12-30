**Not for the statuses.** Your brand color is red, and on a deploy dashboard red means "something broke". If status colors come from the brand palette, a healthy screen can look alarming and a real failure can blend in with your buttons. Keep the brand red for actions, and use conventional status colors that people can read without learning them.

| Status | Text and icon | Pill background | Icon and label | Contrast (est.) |
|---|---|---|---|---|
| Running | `#1d5bbf` blue | `#e8f0fc` | spinner, "Running" | about 5.5:1 |
| Succeeded | `#17692f` green | `#e6f4ea` | check, "Succeeded" | about 6:1 |
| Failed | `#a8132f` deep crimson | `#fde8ec` | ✕, "Failed" | about 6:1 |
| Waiting for approval | `#855300` amber | `#fdf0d2` | pause, "Waiting for approval" | about 5.5:1 |

**Keeping "Failed" apart from your buttons:** a different shade alone won't do it, since both still read as red. Shape and wording do most of the work:
- **Buttons:** solid `#d93a35`, white text, verb labels such as "Deploy" or "Approve".
- **Failed:** pale pill, dark crimson text, ✕ icon, never styled like a button.

**Where to be on-brand:** the main buttons, logo, navigation accent and empty-state illustrations. You could also tint your grays very slightly warm so the whole dashboard feels related to the red.

One risk to check in your mockups: a red "Approve" button beside a waiting deployment can read as "Reject" or "danger". If it does, make the approval buttons dark neutral and keep red for "Deploy". The ratios above are my estimates for text on each pill, so verify them with a contrast checker, along with a grayscale view of the status list.
