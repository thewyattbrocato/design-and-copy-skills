iOS Safari automatically zooms in when focusing any form input with a computed `font-size` below `16px`, assuming the text is too small to read comfortably on mobile.

**Clean fix:** Set the input’s `font-size` to at least `16px` (or `1rem`) on mobile viewports—you can keep `14px` on desktop via a media query (e.g., `@media (min-width: 768px)`).

Avoid setting `maximum-scale=1` or `user-scalable=no` in the viewport meta tag: it harms accessibility by blocking pinch-to-zoom, and modern iOS ignores `user-scalable=no` anyway.
