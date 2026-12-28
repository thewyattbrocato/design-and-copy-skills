I couldn't inspect or edit Vellum Notes directly here—shell commands are blocked by a deny rule in this environment and no app files were found at the standard workspace entry points—so below is the exact behavior fix and a drop-in React/TypeScript reference implementation (matching the `<div role="alert">` JSX style in your prompt; adapt the state/event wiring if Vellum Notes uses another framework).

### What changes (and why)

| Current behavior | Fixed behavior | Why |
| --- | --- | --- |
| Unconditional `setTimeout(() => closeToast(), 4000)` | `8000` ms default (configurable), tracking remaining time on pause with a `2000` ms minimum grace floor on resume; paused when `document.visibilityState === 'hidden'`; timers cleared on unmount/undo/dismiss. | Gives users realistic time to notice and act, avoids instant vanish after hover/focus ends, and prevents tab-switch loss. **WCAG 2.2.1 note:** if archiving has no permanent **Archived** view to restore from later, drop auto-dismiss entirely so Undo never expires. |
| Mounts a fresh `<div role="alert">` per toast and unmounts on timeout | Single **persistently mounted** `sr-only` `<div role="status" aria-live="polite" aria-atomic="true">`, separate from the visual toast card and its buttons; announcements are debounced (`200` ms), cleared on dismiss, and announce `"Note restored."` / `"N notes restored."` on undo. | Screen readers reliably announce mutations inside an *existing* live region, not freshly mounted nodes. `role="status"` (`polite`) avoids interrupting speech for a reversible confirmation, and separating the buttons prevents mashed-up `"Note archived Undo"` announcements. Clearing on dismiss ensures back-to-back single archives re-announce. |
| Hover/focus don't pause; keyboard users Tab through ~40 cards to reach `"Undo"` | Independent pause flags for hover (`pointerenter`/`pointerleave`), focus (`onFocus`/`onBlur` with `currentTarget.contains(relatedTarget)` guard), and tab visibility, all reset when the toast closes. No focus stealing on archive and no positive `tabindex`. Adds **`F8`** to jump straight to `"Undo"` (restoring prior focus on `Escape`/dismiss) and **`Ctrl+Z` / `Cmd+Z`** global undo guarded against editable fields. | Keeps the toast interactive under WCAG 1.4.13 (hoverable, persistent, dismissible) without hijacking focus during rapid triage or breaking native undo inside inputs/editors. |
| 3 rapid archives stack 3 vertical toasts over the bottom of the sidebar | Coalesces rapid archives into **one single bottom-left toast**: `"Note archived"` + `"Undo"` for 1 note, `"3 notes archived"` + `"Undo all"` (`aria-label="Undo archiving 3 notes"`) for 2+. Resets remaining duration to full (without unpausing if paused). Adds an explicit `×` dismiss button, `pointer-events: none` wrapper, and `safe-area-inset-*` offsets. | Constant footprint prevents covering the sidebar; coalescing + ascending-index restore keeps all 3 notes recoverable in one action with original ordering preserved. |

---

### Drop-in implementation (`ArchiveToast.tsx`)

```tsx
import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type FocusEvent,
  type KeyboardEvent,
} from 'react';

export interface ArchivedNote {
  id: string;
  /** Original index in the active list, used to restore order cleanly on batch undo. */
  index?: number;
}

interface UseArchiveToastOptions {
  onRestore: (notes: ArchivedNote[]) => void;
  /** Omit auto-dismiss (pass null) if there is no permanent Archived view. */
  durationMs?: number | null;
}

const DEFAULT_DURATION_MS = 8000;
const MIN_RESUME_MS = 2000;
const ANNOUNCE_DEBOUNCE_MS = 200;

function isEditableTarget(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  return (
    target.isContentEditable ||
    Boolean(target.closest('input, textarea, select, [role="textbox"]'))
  );
}

export function useArchiveToast({
  onRestore,
  durationMs = DEFAULT_DURATION_MS,
}: UseArchiveToastOptions) {
  const [items, setItems] = useState<ArchivedNote[]>([]);
  const [announcement, setAnnouncement] = useState('');
  const [isPaused, setIsPaused] = useState(false);

  const itemsRef = useRef<ArchivedNote[]>([]);
  const onRestoreRef = useRef(onRestore);
  const toastRef = useRef<HTMLElement | null>(null);
  const undoButtonRef = useRef<HTMLButtonElement | null>(null);
  const previousFocusRef = useRef<HTMLElement | null>(null);

  const timerRef = useRef<number | null>(null);
  const announceTimerRef = useRef<number | null>(null);
  const startedAtRef = useRef<number | null>(null);
  const remainingRef = useRef<number>(durationMs ?? 0);

  const hoverRef = useRef(false);
  const focusRef = useRef(false);
  const hiddenRef = useRef(
    typeof document !== 'undefined' && document.visibilityState === 'hidden'
  );

  onRestoreRef.current = onRestore;

  const clearTimer = useCallback(() => {
    if (timerRef.current !== null) {
      window.clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  }, []);

  const clearAnnounceTimer = useCallback(() => {
    if (announceTimerRef.current !== null) {
      window.clearTimeout(announceTimerRef.current);
      announceTimerRef.current = null;
    }
  }, []);

  const isAnyPauseActive = () =>
    hoverRef.current || focusRef.current || hiddenRef.current;

  const resetInteractionState = useCallback(() => {
    clearTimer();
    clearAnnounceTimer();
    startedAtRef.current = null;
    remainingRef.current = durationMs ?? 0;
    // Reset so the next toast never starts stuck paused when hidden under the cursor.
    hoverRef.current = false;
    focusRef.current = false;
    setIsPaused(false);
  }, [clearAnnounceTimer, clearTimer, durationMs]);

  const dismiss = useCallback(
    (restoreFocus: boolean) => {
      const wasFocusInside = Boolean(
        toastRef.current?.contains(document.activeElement)
      );
      itemsRef.current = [];
      setItems([]);
      resetInteractionState();
      // Clearing resets the live region so a repeat "Note archived" re-announces.
      setAnnouncement('');

      if (restoreFocus && wasFocusInside) {
        const prev = previousFocusRef.current;
        previousFocusRef.current = null;
        if (prev && prev.isConnected && prev !== document.body) {
          prev.focus();
        }
      } else {
        previousFocusRef.current = null;
      }
    },
    [resetInteractionState]
  );

  const startTimer = useCallback(
    (minDelayMs = 0) => {
      clearTimer();
      if (durationMs === null || itemsRef.current.length === 0) return;
      if (isAnyPauseActive()) {
        setIsPaused(true);
        return;
      }
      const delay = Math.max(remainingRef.current, minDelayMs);
      remainingRef.current = delay;
      startedAtRef.current = Date.now();
      setIsPaused(false);
      timerRef.current = window.setTimeout(() => {
        timerRef.current = null;
        startedAtRef.current = null;
        dismiss(false);
      }, delay);
    },
    [clearTimer, dismiss, durationMs]
  );

  const pauseTimer = useCallback(() => {
    if (startedAtRef.current !== null) {
      remainingRef.current = Math.max(
        0,
        remainingRef.current - (Date.now() - startedAtRef.current)
      );
      startedAtRef.current = null;
    }
    clearTimer();
    setIsPaused(true);
  }, [clearTimer]);

  const scheduleAnnouncement = useCallback(
    (message: string) => {
      clearAnnounceTimer();
      announceTimerRef.current = window.setTimeout(() => {
        announceTimerRef.current = null;
        setAnnouncement(message);
      }, ANNOUNCE_DEBOUNCE_MS);
    },
    [clearAnnounceTimer]
  );

  const notifyArchived = useCallback(
    (note: ArchivedNote) => {
      if (itemsRef.current.some((existing) => existing.id === note.id)) return;
      const next = [...itemsRef.current, note];
      itemsRef.current = next;
      setItems(next);

      remainingRef.current = durationMs ?? 0;
      startedAtRef.current = null;
      startTimer();

      const count = next.length;
      scheduleAnnouncement(
        count === 1
          ? 'Note archived. Press F8 to reach Undo.'
          : `${count} notes archived. Press F8 to reach Undo all.`
      );
    },
    [durationMs, scheduleAnnouncement, startTimer]
  );

  const undo = useCallback(() => {
    if (itemsRef.current.length === 0) return;
    const batch = [...itemsRef.current];
    const wasFocusInside = Boolean(
      toastRef.current?.contains(document.activeElement)
    );

    itemsRef.current = [];
    setItems([]);
    resetInteractionState();

    // Sort ascending by original index when known so splicing won't shift positions.
    const ordered = batch.every((n) => typeof n.index === 'number')
      ? [...batch].sort((a, b) => a.index! - b.index!)
      : [...batch].reverse();

    onRestoreRef.current(ordered);
    setAnnouncement(
      batch.length === 1 ? 'Note restored.' : `${batch.length} notes restored.`
    );

    if (wasFocusInside) {
      const prev = previousFocusRef.current;
      previousFocusRef.current = null;
      if (prev && prev.isConnected && prev !== document.body) {
        prev.focus();
      }
    } else {
      previousFocusRef.current = null;
    }
  }, [resetInteractionState]);

  const handlePointerEnter = useCallback(() => {
    hoverRef.current = true;
    pauseTimer();
  }, [pauseTimer]);

  const handlePointerLeave = useCallback(() => {
    hoverRef.current = false;
    startTimer(MIN_RESUME_MS);
  }, [startTimer]);

  const handleFocus = useCallback(() => {
    focusRef.current = true;
    pauseTimer();
  }, [pauseTimer]);

  const handleBlur = useCallback(
    (event: FocusEvent<HTMLElement>) => {
      // Ignore focus moving between Undo and Dismiss inside the same toast.
      if (event.currentTarget.contains(event.relatedTarget as Node | null)) {
        return;
      }
      focusRef.current = false;
      startTimer(MIN_RESUME_MS);
    },
    [startTimer]
  );

  const handleKeyDown = useCallback(
    (event: KeyboardEvent<HTMLElement>) => {
      if (event.key === 'Escape') {
        event.preventDefault();
        dismiss(true);
      }
    },
    [dismiss]
  );

  useEffect(() => {
    const onVisibilityChange = () => {
      if (document.visibilityState === 'hidden') {
        hiddenRef.current = true;
        pauseTimer();
      } else {
        hiddenRef.current = false;
        startTimer(MIN_RESUME_MS);
      }
    };

    const onGlobalKeyDown = (event: globalThis.KeyboardEvent) => {
      if (itemsRef.current.length === 0 || event.defaultPrevented) return;

      // F8 jumps directly to Undo without stealing focus on trigger.
      if (
        event.key === 'F8' &&
        !event.metaKey &&
        !event.ctrlKey &&
        !event.altKey &&
        !event.shiftKey
      ) {
        event.preventDefault();
        if (!toastRef.current?.contains(document.activeElement)) {
          previousFocusRef.current =
            document.activeElement instanceof HTMLElement
              ? document.activeElement
              : null;
        }
        undoButtonRef.current?.focus();
        return;
      }

      // Ctrl+Z / Cmd+Z undoes the pending archive when not typing in a field.
      if (
        event.key.toLowerCase() === 'z' &&
        (event.metaKey || event.ctrlKey) &&
        !event.shiftKey &&
        !event.altKey &&
        !isEditableTarget(event.target)
      ) {
        event.preventDefault();
        undo();
      }
    };

    document.addEventListener('visibilitychange', onVisibilityChange);
    window.addEventListener('keydown', onGlobalKeyDown);
    return () => {
      document.removeEventListener('visibilitychange', onVisibilityChange);
      window.removeEventListener('keydown', onGlobalKeyDown);
      clearTimer();
      clearAnnounceTimer();
    };
  }, [clearAnnounceTimer, clearTimer, pauseTimer, startTimer, undo]);

  return {
    items,
    announcement,
    isPaused,
    toastRef,
    undoButtonRef,
    notifyArchived,
    undo,
    dismiss,
    handlers: {
      onPointerEnter: handlePointerEnter,
      onPointerLeave: handlePointerLeave,
      onFocus: handleFocus,
      onBlur: handleBlur,
      onKeyDown: handleKeyDown,
    },
  };
}

interface ArchiveToastProps {
  toast: ReturnType<typeof useArchiveToast>;
}

export function ArchiveToast({ toast }: ArchiveToastProps) {
  const count = toast.items.length;

  return (
    <>
      {/* Always mounted so screen readers reliably announce text updates */}
      <div
        role="status"
        aria-live="polite"
        aria-atomic="true"
        className="sr-only"
      >
        {toast.announcement}
      </div>

      {/* Interactive toast stays separate from the live region */}
      {count > 0 && (
        <div className="archive-toast-viewport">
          <section
            ref={toast.toastRef}
            role="region"
            aria-label="Archive notification"
            data-paused={toast.isPaused || undefined}
            className="archive-toast"
            {...toast.handlers}
          >
            <span className="archive-toast-message">
              {count === 1 ? 'Note archived' : `${count} notes archived`}
            </span>

            <div className="archive-toast-actions">
              <button
                ref={toast.undoButtonRef}
                type="button"
                aria-keyshortcuts="Control+Z Meta+Z"
                aria-label={
                  count === 1 ? 'Undo' : `Undo archiving ${count} notes`
                }
                onClick={toast.undo}
              >
                {count === 1 ? 'Undo' : 'Undo all'}
              </button>

              <button
                type="button"
                aria-label="Dismiss notification"
                onClick={() => toast.dismiss(true)}
              >
                ×
              </button>
            </div>
          </section>
        </div>
      )}
    </>
  );
}
```

### Minimal CSS

```css
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip-path: inset(50%);
  white-space: nowrap;
  border: 0;
}

.archive-toast-viewport {
  position: fixed;
  left: max(1rem, env(safe-area-inset-left));
  bottom: max(1rem, env(safe-area-inset-bottom));
  z-index: 50;
  max-width: min(360px, calc(100vw - 2rem));
  pointer-events: none;
}

.archive-toast {
  pointer-events: auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
}

.archive-toast-actions button {
  min-width: 2rem;
  min-height: 2rem;
}

/* If you include an optional countdown bar or entrance animation: */
.archive-toast[data-paused="true"] .archive-toast-progress {
  animation-play-state: paused;
}

@media (prefers-reduced-motion: reduce) {
  .archive-toast,
  .archive-toast-progress {
    transition: none;
    animation: none;
  }
}
```

---

### Narrow integration checks once you wire it in

- **Mount `<ArchiveToast toast={toast} />` once** at the app root (keeping it mounted across route/note switches so the `role="status"` node never unmounts).
- **Focus when archiving a card**: when a keyboard user activates "Archive" on a note card and that card unmounts, ensure focus moves to the next (or previous) note card rather than dropping to `<body>`—don't steal focus into the toast.
- **Keep archived notes restorable elsewhere**: if Vellum Notes already has an Archived view, the `8000` ms timer is fine; if Undo is the *only* way to recover an archived note, pass `durationMs: null` so recovery never times out.
- **Sidebar bottom clearance (WCAG 2.4.11)**: coalescing to one toast already eliminates vertical stacking; if the toast can still overlap the last focused sidebar item when scrolled all the way down, add `scroll-padding-bottom` (or matching bottom padding) on the sidebar scroll container as a quick CSS follow-up.
- **Quick manual QA**:
  1. Archive 1 note → `"Note archived"` + `"Undo"` appears bottom-left; VoiceOver/NVDA announces politely without interrupting.
  2. Archive 3 notes within 1 second → single toast updates to `"3 notes archived"` + `"Undo all"`; clicking `"Undo all"` restores all 3 in their original order and announces `"3 notes restored."`
  3. Hover at ~2 s, focus inside at ~3 s, unhover while still focused → stays open; blur → stays open at least `2000` ms (or remaining time, whichever is longer).
  4. Press `F8` right after archiving → focuses `"Undo"`; press `Escape` → dismisses and returns focus. Press `Ctrl+Z`/`Cmd+Z` in the note list → undoes immediately; press it inside a note editor/search input → keeps normal text undo.
  5. Switch browser tabs for 10 s immediately after archiving → toast is still waiting when you return.

If you paste the existing toast component (and archive handler) or grant access to the repo, I can tailor the exact diff to match Vellum Notes' code and conventions.
