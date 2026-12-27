iOS Safari automatically zooms the viewport whenever a user focuses an `<input>`, `<textarea>`, or `<select>` with a computed `font-size` smaller than `16px`, assuming the text is too small to read comfortably while typing.

**Clean fix:** Set the input's `font-size` to at least `16px` (e.g., `font-size: max(16px, 1rem)`) on mobile viewports.

**Avoid:** Adding `user-scalable=no` or `maximum-scale=1` to `<meta name="viewport">`. That breaks accessibility by disabling pinch-to-zoom and still fails when iOS accessibility zoom is enabled.
