iOS Safari automatically zooms in on focused form inputs with a computed `font-size` below `16px` to keep text legible while typing.

**Clean fix:** Set the input's `font-size` to at least `16px` (`1rem`) on mobile viewports (e.g., `input { font-size: 16px; }`).

**Avoid:** Setting `maximum-scale=1` or `user-scalable=no` in the viewport `<meta>` tag—it hurts accessibility for users who rely on pinch-to-zoom. If a 14px visual size is strictly required, render at `16px` and shrink it with `transform: scale(0.875)`, though native `16px` is cleaner and more readable.
