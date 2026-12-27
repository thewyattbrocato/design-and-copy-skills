iOS Safari automatically zooms the viewport whenever a user focuses an `<input>`, `<textarea>`, or `<select>` with a computed `font-size` below `16px`, assuming the text is too small to read comfortably on a phone.

**Clean fix:** Set the input's `font-size` to at least `16px` (e.g., `font-size: max(16px, 1rem)`) on mobile viewports—you can keep `14px` on desktop via a media query if needed.

**Avoid:** Adding `user-scalable=no` or `maximum-scale=1` to `<meta name="viewport">`. That breaks pinch-to-zoom accessibility and Safari ignores it when accessibility zoom is enabled.
