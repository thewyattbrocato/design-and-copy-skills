No, I wouldn't. Status colors need to mean something at a glance, and brand colors are chosen for identity. Your red makes this sharper: `#d93a35` is nearly the same as a typical error red, so anything "on-brand red" will read as **failed**.

Use a conventional set instead, always with an icon and a text label:

| Status | Color | Icon |
|---|---|---|
| Running | blue `#257de0` | spinner or half-filled circle |
| Succeeded | green `#0aac23` | check |
| Failed | red `#dc3c3d` | ✕ |
| Waiting for approval | amber `#fbb315` | pause or person |

- **Icons and labels matter.** Red and green are hard to tell apart for many colorblind people.
- **Keep label text in your normal text color** and let the icon or dot carry the status color. Amber in particular is very faint on white (about 1.8:1), so give its icon a dark glyph or outline.
- **Separate failed from your buttons by shape.** The two reds will look alike, and you won't fix that by nudging the shade. Keep solid red fills for buttons, and show failure as an ✕ icon with "Failed", not as a solid red pill that looks clickable.
- **Watch red buttons near deployments.** A red "Deploy" or "Approve" button can read as danger or as an error. On those screens, consider a neutral dark primary button.

Your brand can still show up in the header, logo, navigation highlights and primary actions elsewhere. It will stand out more if it isn't also doing status duty.

These values are for a white background and come from a reference palette, with its blue borrowed for "running". I haven't run a colorblindness check on this exact set of four. If you have a dark mode or an off-white surface, I can check them against it and mock up the status rows next to your red button.
