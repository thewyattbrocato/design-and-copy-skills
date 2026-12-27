iOS Safari automatically zooms the viewport whenever a user focuses an `<input>`, `<textarea>`, or `<select>` with a computed `font-size` below `16px`, trying to make small text readable while typing.

**Clean fix:** Set the search input’s `font-size` to at least `16px` (e.g., `font-size: max(16px, 1rem)`) on mobile viewports, keeping `14px` only at desktop breakpoints if needed.

**Avoid:** Adding `user-scalable=no` or `maximum-scale=1` to `<meta name="viewport">`. That breaks pinch-to-zoom accessibility and is ignored in modern Safari when accessibility zoom is enabled.
