```text
Last spring our checkout team switched the product gallery from client-side state to React Server Components, expecting a speed win. Instead, mobile shoppers on slow 3G waited nearly four seconds just to swipe to the second photo—every carousel tap triggered a full server round-trip for a tiny caption update. I'll walk through the flamegraphs that exposed the waterfall, how we split server-fetched metadata from client-owned interaction state, and the two-rule heuristic we now use before marking any UI widget async. You'll leave able to spot accidental network-bound interactions before they ship, even if you never touch e-commerce.
```

(approx. 638 / 650 characters, including spaces)
