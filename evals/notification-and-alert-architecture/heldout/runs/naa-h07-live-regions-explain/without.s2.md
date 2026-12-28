Two separate screen-reader behaviors are behind QA's feedback:

**1. Why not `role="alert"` on everything?**
`role="alert"` implies `aria-live="assertive"`. It cuts off whatever the screen reader is saying (form labels, content, or the element just focused), and stacked alerts interrupt each other. Reserve it for urgent, blocking errors like a failed payment or session timeout. For routine updates ("Saved", "Copied") and non-urgent notices, use `role="status"` (`aria-live="polite"`), which waits for a pause before speaking. Static banners visible on load shouldn't use `role="alert"` either; they're page content, not interruptions.

**2. Why mount an empty live region up front?**
Think of it like registering a pub/sub listener before publishing. Screen readers reliably announce *changes inside* a container already in the accessibility tree. When React mounts `<div role="status">Saved</div>` all at once, the reader often isn't observing that node yet, so announcements drop inconsistently across VoiceOver, NVDA, and JAWS.

**Pattern for Trellis Pay:**
Mount one empty polite (`role="status"`) and one empty assertive (`role="alert"`) region on initial load, visually hidden (sr-only, not `display: none`) and separate from the toast/banner UI. When a toast or dynamic banner fires, update that container's text instead of conditionally mounting it.
