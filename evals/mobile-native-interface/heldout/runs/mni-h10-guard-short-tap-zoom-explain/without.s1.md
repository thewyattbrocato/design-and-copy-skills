iOS Safari automatically zooms in whenever you focus a form control (`<input>`, `<textarea>`, `<select>`) whose computed `font-size` is below **16px**, as a built-in readability aid.

**Clean fix:**
Set the input’s font size to at least `16px` (or `1rem`) on mobile:

```css
input[type="search"] {
  font-size: 16px;
}
```

If you need `14px` on desktop, scope the `16px` rule with a media query (e.g., `@media (pointer: coarse)` or a mobile breakpoint). Avoid `maximum-scale=1` in the viewport meta tag—it harms accessibility.
