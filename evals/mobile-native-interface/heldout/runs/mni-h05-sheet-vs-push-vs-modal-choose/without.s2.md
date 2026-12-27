### 1. Filtering a list of 40 lab results by year and test category
**Pattern:** Detented bottom sheet

Filtering is a transient, secondary task tied directly to the list underneath, so a detented bottom sheet keeps the lab results visually anchored in the background while giving users thumb-friendly controls and the ability to expand to a taller detent if categories wrap. Using a navigation push or full-screen modal breaks spatial context and turns a quick refinement into a heavy detour. Conversely, inline expansion above the list pushes the lab results off-screen and clutters the scrolling viewport.

---

### 2. Opening a multi-section visit summary with doctor notes, vitals, and two downloadable PDFs
**Pattern:** Push onto the navigation stack

A visit summary is primary, hierarchical content that benefits from a full scrollable viewport, standard platform back-navigation (iOS edge-swipe, Android system back), and a clear path for drilling further into the two downloadable PDFs. Placing dense, multi-section medical records inside a detented bottom sheet cramps readability and creates frustrating conflicts between scrolling content and accidentally dragging the sheet closed. A full-screen modal is also a poor fit because it implies a temporary task rather than a browsable record, making child views like PDF previews feel awkward to layer on top.

---

### 3. Completing a 3-step pre-visit check-in that scans an insurance card and captures a consent signature
**Pattern:** Full-screen modal

A multi-step, high-stakes flow involving a camera viewfinder and a freehand signature needs an uninterrupted, full-bleed canvas with explicit progress and cancel controls (including a confirm-discard prompt). A detented bottom sheet leaves too little room for card scanning and invites accidental swipe-to-dismiss gestures—especially while drawing a signature. Pushing onto the navigation stack is equally risky, as casual back-swipes or persistent bottom tabs can easily pull the user out of the flow and cause lost progress.

---

### 4. Choosing one of 3 saved local pharmacies when refilling a prescription
**Pattern:** Inline expansion

With only three options, expanding the pharmacy row in place lets the user compare addresses and pick a location in one tap while keeping the rest of the prescription refill summary visible. Pushing a new screen or presenting a full-screen modal for three rows creates a mostly empty view and adds unnecessary navigation friction. Even a bottom sheet introduces an extra overlay and dismissal step for a lightweight selection that fits cleanly within the existing form.
