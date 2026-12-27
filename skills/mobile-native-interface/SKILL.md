---
name: mobile-native-interface
description: >-
  Use when designing, building, reviewing or fixing a native iOS or Android interface, or making a mobile-web app feel native on phones, in any words - "iOS tab bar", "SwiftUI or Compose mobile screen", "bottom sheet versus full modal", "Android Material 3 navigation", "large accessibility text breaks our layout", "sticky hover on phone", "Safari zooms on tap", "when to ask for camera or push permission", "where to put haptics". Covers thumb-zone placement, bottom navigation and stacks, iOS HIG versus Android Material 3 conventions, sheets and modals, preserving OS back gestures, dynamic text scaling and reflow, contextual permission priming, restrained haptics, and mobile-web touch hygiene (hover gating, 16px inputs, dvh, safe areas, overscroll). Not for desktop-only workstations, CSS responsive page grids or container queries alone (responsive-layout), form validation rules (form-design), or desktop animation timing (ui-motion).
---

# Mobile native interface

Phone interfaces feel native when navigation sits within thumb reach, system gestures stay unbroken, containers match the task's depth, text scales without clipping, and permissions wait for clear user intent. The default draft treats a phone like a shrunken desktop window: it hides peer destinations inside a top-left hamburger drawer, puts primary actions in the top corner, clips large text inside fixed heights, fires OS permission alerts on cold launch, and leaves sticky hover states, auto-zooming inputs, and `100vh` bars broken on mobile web.

## Do not produce

- A hamburger drawer hiding 3 to 5 primary peer destinations when a bottom tab bar or navigation bar fits.
- Custom left-edge swipe gestures that fight iOS interactive swipe-back or Android predictive back.
- Primary actions buried in the top navigation bar or packed below the platform touch floor (44×44pt on iOS, 48×48dp on Android as a starting floor).
- Fixed container heights on text rows, cards, buttons or headers that clip or overlap under iOS dynamic text scaling or large Android font sizes.
- Cold-launch permission walls that fire Notifications, Camera, or Location alerts before the user asks for the feature.
- Pixel-for-pixel iOS clones forced onto Android (or vice versa) where system back behavior, bars, sheets or touch feedback conflict with the host OS.
- Decorative haptics on routine scrolling or every ordinary button tap.
- Mobile-web touch bugs: ungated `:hover` rules that stick after tap, form inputs under `16px` that zoom Safari (or `user-scalable=no` hacks that disable pinch-zoom), rigid `100vh` bars without `dvh` and `env(safe-area-inset-bottom)`, or horizontal strips that trigger browser back-swipe.
- Mobile patterns (bottom tab bars, swipe sheets, oversized touch padding) forced onto a desktop-only keyboard-and-mouse workstation.

## When to use

- Designing, building, critiquing or fixing native iOS (SwiftUI/UIKit) or Android (Material Design 3 / Compose) screens and flows.
- Deciding what stays shared across iOS and Android versus what adapts to each platform.
- Choosing between detented bottom sheets, push navigation, full-screen modals, and inline controls.
- Handling system dynamic text scaling, safe-area insets, contextual OS permission prompts, and haptic feedback maps.
- Repairing mobile-web touch ergonomics so a phone web app feels responsive and native.

## When not to use

- Desktop-only applications used with physical keyboards and mice: advise keeping desktop workstation conventions (side rails, pinned inspectors, dense pointer controls) instead of smuggling in phone patterns.
- CSS responsive page grids, breakpoints, container queries, fluid scaling, or RTL/BiDi page layout alone: `responsive-layout`, if installed.
- Form field choice, validation timing and error copy: `form-design`. Desktop/web transition choreography and easing curves: `ui-motion`. Page-level visual layout: `layout-structure`. All if installed.
- A narrow question (one CSS bug, a short word-capped explanation) needs only the direct answer, not a full mobile checklist.
- If an existing native spec is already idiomatic, accessible, and well-scoped, say so up front and limit feedback to at most one to three optional edge checks.

## When facts are missing

Infer platform (iOS, Android, both, or mobile web) and handedness/context from the brief, and state assumptions in one short line. Never invent adoption or conversion numbers; use realistic sample data in UI mockups or clear placeholders in specs.

## Decisions, in order

Start at the decision the request touches.

1. **Confirm phone context before applying mobile patterns.** Default: if the software runs only on desktop monitors with keyboard and mouse, reject bottom tab bars, bottom sheets and touch-inflated tables; apply mobile patterns only where phones or touch tablets are a real surface.
2. **Match top-level navigation and back gestures to the host platform.** Default: expose 3 to 5 peer destinations in a labelled bottom tab bar (iOS `TabView`) or Material 3 navigation bar (Android), use push stacks for hierarchical drill-down, and keep OS edge-swipe back (iOS) and predictive back (Android) completely intact. See [navigation and containers](references/navigation-and-containers.md).
3. **Place primary actions in the thumb zone with safe touch floors.** Default: anchor the screen's main action in the lower third or a bottom safe-area inset bar (`>=44×44pt` on iOS, `>=48×48dp` on Android as a starting floor, with comfortable separation between neighboring targets), keeping settings and destructive controls out of accidental thumb range.
4. **Pick the right container for task depth.** Default: use a **detented bottom sheet** for short contextual picks, filters, or single-step confirmations that keep parent context visible; **push navigation** for deep reading and hierarchical detail; **full-screen modal** (with explicit Cancel/Save-or-Discard guard) for focused multi-step creation, capture, or signing flows that must not dismiss accidentally by swipe; **inline controls** for tiny in-place toggles.
5. **Adapt to system dynamic text scaling, font scaling, and safe areas.** Default: use semantic text styles and flexible heights (`min-height` + vertical padding, never fixed heights on text containers); reflow multi-column rows and side-by-side buttons into vertical stacks at accessibility text sizes; inset bars and floating controls cleanly around status bars, camera cutouts, and home/gesture indicators. See [adaptation, permissions and haptics](references/adaptation-permissions-haptics.md).
6. **Prime permissions just in time and keep haptics semantic.** Default: wait until the user taps the feature that needs Camera, Location, or Notifications, show a brief plain-language explanation if helpful, and provide a full manual fallback when denied. Reserve haptics for rare, meaningful confirmation, error, or discrete picker/stepper ticks—assign none to scrolling or ordinary taps.
7. **Fix mobile-web touch hygiene directly.** Default: gate `:hover` rules inside `@media (hover: hover)` with explicit `:active` feedback; set form inputs to at least `16px` (never disable pinch-zoom with `user-scalable=no` or `maximum-scale=1`); use `100dvh` with `100vh` fallback plus `env(safe-area-inset-*)` and `viewport-fit=cover`; set `overscroll-behavior-x: contain` and appropriate `touch-action` on horizontal strips. See [mobile-web touch hygiene](references/mobile-web-touch-hygiene.md).

## Judgment calls

- **Shared cross-platform core vs platform adaptation.** Default: share brand palette, typography roles, information architecture and core copy across iOS and Android; adapt navigation chrome, back behavior, sheets, touch ripples/highlights, target minimums, and system dialogs to each OS. Change only when a specialized canvas/game justifies custom chrome everywhere.
- **Bottom sheet vs full-screen modal.** Default: use a detented sheet when the task finishes in one view and benefits from seeing the parent screen behind it. Change to a full-screen modal when the task spans multiple steps, uses the camera/signature canvas, or holds unsaved work that an accidental downward swipe could lose.
- **Already-idiomatic spec.** Default: if navigation, thumb reach, safe areas, system text scaling, permissions and haptics are already handled cleanly, affirm what works and stop after at most a few small optional edge checks.

## Output

- Deliver what was asked first: for mobile-web HTML builds rendered in a desktop screenshot (such as 1280×800), frame realistic phone viewports cleanly (for example 390px wide, side by side when showing two states) so touch ergonomics and sheets read unmistakably; for critiques, rank worst-first with platform-specific fixes; for choices, commit cleanly per item.
- Strictly honor any stated word count or sentence limit with zero preamble or unrequested checklists.

## Quick checks

- Are 3–5 peer destinations in a labelled bottom bar rather than a hamburger drawer, with OS back gestures untouched?
- Do primary actions sit in the lower thumb zone at or above 44pt / 48dp with clear spacing and safe-area clearance?
- Does each sheet, push screen, or full-screen modal match its task depth and accidental-dismiss risk?
- Do cards, headers, and button rows grow or stack cleanly at large system text / Android font sizes with no fixed-height clipping?
- Are OS permissions deferred until user intent with a working denied fallback, and are haptics silent on scrolling?
- On mobile web, are hover rules gated by `@media (hover: hover)`, inputs `>=16px` without blocking zoom, viewports using `100dvh` + safe-area insets, and horizontal strips guarded against history-swipe?
- Were desktop-only apps and already-idiomatic specs left free of unrequested mobile changes?

## References

- [navigation-and-containers.md](references/navigation-and-containers.md): load when choosing top-level mobile navigation, splitting shared versus iOS HIG and Android Material 3 conventions, or picking sheets versus push stacks versus full-screen modals.
- [adaptation-permissions-haptics.md](references/adaptation-permissions-haptics.md): load when fixing large system text or font-scale clipping, safe-area insets, just-in-time permission flows, or haptic feedback maps.
- [mobile-web-touch-hygiene.md](references/mobile-web-touch-hygiene.md): load when writing or repairing mobile-web CSS and HTML for hover states, tap targets, input auto-zoom, dynamic viewport bars, and horizontal scroll strips.
