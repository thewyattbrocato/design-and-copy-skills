I couldn't inspect the Vellum Notes source files in this environment (directory-listing shell commands are denied here, and standard entry paths like `package.json`, `index.html`, `src/App.tsx`, and `src/Toast.tsx` weren't present in the workspace). Rather than guess at your app's file layout, here is the exact behavior fix and a drop-in archive toast implementation you can swap into the toast component alone without touching the rest of Vellum Notes.

---

### Changes mapped to each issue

| Current behavior | Fix | Why / standard |
| --- | --- | --- |
| Unconditional `setTimeout(..., 4000)` | Pauseable timer defaulting to **8,000 ms** (`durationMs={null}` to stay persistent), tracking `remainingMs` with a **2,000 ms resume floor**, resetting on new archives, and pausing when `document.hidden` is true. Add an explicit **Dismiss (`×`)** button. | 4s is too fast for an actionable Undo control. Note: strict **WCAG 2.2.1 (Timing Adjustable, Level A)** requires either that notes remain recoverable elsewhere (e.g., an Archive view) or that you pass `durationMs={null}` / let users disable auto-dismiss. |
| Hovering / focusing doesn't pause timer | Track **independent** pause flags (`isHovered`, `isFocused`, `isHidden`, `isUndoing`) so unhovering while focus is still inside doesn't restart the timer. Check `currentTarget.contains(relatedTarget)` on `blur` so tabbing from **Undo** to **Dismiss** stays paused. Reset flags when closing (unmounting buttons doesn't reliably fire `mouseleave`/`blur`). | Prevents the toast from disappearing under a user's pointer or focus. |
| Fresh `<div role="alert">` mounted/unmounted per toast | Keep a **single permanently mounted** `.sr-only` `role="status"` (`aria-live="polite" aria-atomic="true"`) container empty in the DOM from initial load, text-only (no buttons inside it). Reserve `role="alert"` only for undo failures. Debounce rapid updates (~150 ms) and clear-then-re-set on identical repeat messages. Give the visual toast `role="region" aria-label="Archive notification"`. | **WCAG 4.1.3 (Status Messages, Level AA)**. Polite updates don't interrupt screen readers; persistent empty live regions announce reliably in NVDA, JAWS, and VoiceOver; keeping buttons outside prevents reading `"Note archived Undo Dismiss"` as one sentence. |
| Tabbing through ~40 note cards to reach **Undo** | **1.** Mount the toast container near the start of the app layout (before the note list, not at the end of `<body>`). **2.** Wire **`F8`** to jump focus straight to **Undo** (saving previous focus and restoring it on `Escape`/`Dismiss` or after `Undo`). **3.** Optionally wire **`Cmd/Ctrl+Z`** strictly outside editable fields and without intercepting `e.defaultPrevented`. Do **not** auto-focus on trigger and do **not** use `tabindex > 0`. | **WCAG 2.4.3 (Focus Order)** & **2.1.4 (Character Key Shortcuts)**. Never steals focus while batch-archiving or hijacks native editor undo inside note inputs. |
| Archiving 3 notes stacks 3 vertical toasts over the sidebar | Coalesce into **one** fixed bottom-left toast backed by a deduplicated `batch: ArchivedNoteRef[]` queue. Keep `"Note archived"` / `"Undo"` for 1 note; show `"3 notes archived"` / `"Undo all"` for multiple, resetting the timer on each addition and passing all IDs (reverse archive order) to `onUndo`. | Preserves undoability for *all* archived notes (not just the last one), eliminates vertical stacking, and reduces **WCAG 2.4.11 (Focus Not Obscured)** risk—with `Escape` to clear it anytime. |

---

### Drop-in React/TypeScript implementation

#### `ArchiveToast.tsx`

```tsx
import { useCallback, useEffect, useRef, useState } from "react";

export interface ArchivedNoteRef {
  id: string;
  title?: string;
}

export interface UseArchiveToastOptions {
  /** Auto-dismiss delay in ms when active and unpaused. Pass `null` to stay persistent. */
  durationMs?: number | null;
  /** Minimum ms left after unhover/blur/tab-return so the toast never vanishes immediately. */
  minResumeMs?: number;
  /** Receives all notes in the active batch, most-recently-archived first. */
  onUndo: (notes: ArchivedNoteRef[]) => void | Promise<void>;
  /** Called when the toast closes via timeout or Dismiss (not Undo). */
  onDismiss?: (notes: ArchivedNoteRef[]) => void;
}

const DEFAULT_DURATION_MS = 8000;
const DEFAULT_MIN_RESUME_MS = 2000;
const ANNOUNCE_DEBOUNCE_MS = 150;

function isEditableElement(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  if (target.isContentEditable) return true;
  return Boolean(
    target.closest(
      'input, textarea, select, [contenteditable="true"], [contenteditable=""], [contenteditable="plaintext-only"], [role="textbox"]',
    ),
  );
}

export function useArchiveToast({
  durationMs = DEFAULT_DURATION_MS,
  minResumeMs = DEFAULT_MIN_RESUME_MS,
  onUndo,
  onDismiss,
}: UseArchiveToastOptions) {
  const [batch, setBatch] = useState<ArchivedNoteRef[]>([]);
  const [isPaused, setIsPaused] = useState(false);
  const [isUndoing, setIsUndoing] = useState(false);
  const [liveMessage, setLiveMessage] = useState("");
  const [errorMessage, setErrorMessage] = useState("");

  const batchRef = useRef<ArchivedNoteRef[]>([]);
  const liveMessageRef = useRef("");
  const isHoveredRef = useRef(false);
  const isFocusedRef = useRef(false);
  const isHiddenRef = useRef(
    typeof document !== "undefined" ? document.hidden : false,
  );
  const isUndoingRef = useRef(false);
  const mountedRef = useRef(true);

  const remainingMsRef = useRef<number>(durationMs ?? 0);
  const startedAtRef = useRef<number | null>(null);
  const timerIdRef = useRef<number | null>(null);
  const announceTimerIdRef = useRef<number | null>(null);
  const clearLiveTimerIdRef = useRef<number | null>(null);

  const toastRef = useRef<HTMLDivElement | null>(null);
  const undoButtonRef = useRef<HTMLButtonElement | null>(null);
  const returnFocusRef = useRef<HTMLElement | null>(null);

  const onUndoRef = useRef(onUndo);
  const onDismissRef = useRef(onDismiss);
  onUndoRef.current = onUndo;
  onDismissRef.current = onDismiss;

  const clearAutoCloseTimer = useCallback(() => {
    if (timerIdRef.current !== null) {
      window.clearTimeout(timerIdRef.current);
      timerIdRef.current = null;
    }
    startedAtRef.current = null;
  }, []);

  const clearLiveTimers = useCallback(() => {
    if (announceTimerIdRef.current !== null) {
      window.clearTimeout(announceTimerIdRef.current);
      announceTimerIdRef.current = null;
    }
    if (clearLiveTimerIdRef.current !== null) {
      window.clearTimeout(clearLiveTimerIdRef.current);
      clearLiveTimerIdRef.current = null;
    }
  }, []);

  const announcePolite = useCallback(
    (text: string, debounceMs = 0) => {
      clearLiveTimers();
      const commit = () => {
        announceTimerIdRef.current = null;
        if (!mountedRef.current) return;
        if (liveMessageRef.current === text) {
          // Force re-announcement when consecutive messages are identical.
          liveMessageRef.current = "";
          setLiveMessage("");
          clearLiveTimerIdRef.current = window.setTimeout(() => {
            clearLiveTimerIdRef.current = null;
            if (!mountedRef.current) return;
            liveMessageRef.current = text;
            setLiveMessage(text);
          }, 50);
        } else {
          liveMessageRef.current = text;
          setLiveMessage(text);
        }
      };
      if (debounceMs > 0) {
        announceTimerIdRef.current = window.setTimeout(commit, debounceMs);
      } else {
        commit();
      }
    },
    [clearLiveTimers],
  );

  const clearLiveMessage = useCallback(() => {
    clearLiveTimers();
    liveMessageRef.current = "";
    setLiveMessage("");
  }, [clearLiveTimers]);

  const shouldPause = useCallback(() => {
    return (
      durationMs === null ||
      batchRef.current.length === 0 ||
      isHoveredRef.current ||
      isFocusedRef.current ||
      isHiddenRef.current ||
      isUndoingRef.current
    );
  }, [durationMs]);

  const restoreFocusIfSafe = useCallback((target: HTMLElement | null) => {
    if (!target || !target.isConnected) return;
    const active = document.activeElement;
    if (
      active === document.body ||
      (toastRef.current !== null && toastRef.current.contains(active))
    ) {
      target.focus();
    }
  }, []);

  const closeToast = useCallback(() => {
    clearAutoCloseTimer();
    batchRef.current = [];
    setBatch([]);
    setErrorMessage("");
    // Unmounting hovered/focused buttons does not always fire leave/blur.
    isHoveredRef.current = false;
    isFocusedRef.current = false;
    setIsPaused(false);
    returnFocusRef.current = null;
  }, [clearAutoCloseTimer]);

  const handleDismiss = useCallback(
    (options?: { restoreFocus?: boolean }) => {
      const dismissed = batchRef.current;
      if (dismissed.length === 0 || isUndoingRef.current) return;
      const focusTarget = options?.restoreFocus ? returnFocusRef.current : null;
      closeToast();
      clearLiveMessage();
      restoreFocusIfSafe(focusTarget);
      onDismissRef.current?.(dismissed);
    },
    [clearLiveMessage, closeToast, restoreFocusIfSafe],
  );

  const startTimer = useCallback(() => {
    clearAutoCloseTimer();
    if (shouldPause() || durationMs === null) {
      setIsPaused(true);
      return;
    }
    setIsPaused(false);
    startedAtRef.current = performance.now();
    timerIdRef.current = window.setTimeout(() => {
      handleDismiss({ restoreFocus: false });
    }, remainingMsRef.current);
  }, [clearAutoCloseTimer, durationMs, handleDismiss, shouldPause]);

  const pauseTimer = useCallback(() => {
    if (startedAtRef.current !== null) {
      const elapsed = performance.now() - startedAtRef.current;
      remainingMsRef.current = Math.max(0, remainingMsRef.current - elapsed);
    }
    clearAutoCloseTimer();
    setIsPaused(true);
  }, [clearAutoCloseTimer]);

  const resumeTimer = useCallback(() => {
    if (shouldPause()) return;
    remainingMsRef.current = Math.max(remainingMsRef.current, minResumeMs);
    startTimer();
  }, [minResumeMs, shouldPause, startTimer]);

  const handleUndo = useCallback(() => {
    const current = batchRef.current;
    if (current.length === 0 || isUndoingRef.current) return;

    const notesToRestore = [...current].reverse();
    const count = notesToRestore.length;
    const restoredMsg =
      count === 1 ? "Note restored." : `${count} notes restored.`;
    const focusTarget = returnFocusRef.current;

    isUndoingRef.current = true;
    setErrorMessage("");
    pauseTimer();

    const finishSuccess = () => {
      isUndoingRef.current = false;
      if (!mountedRef.current) return;
      setIsUndoing(false);
      closeToast();
      announcePolite(restoredMsg);
      restoreFocusIfSafe(focusTarget);
    };

    const finishError = () => {
      isUndoingRef.current = false;
      if (!mountedRef.current) return;
      setIsUndoing(false);
      setErrorMessage("Could not undo archive. Try again.");
      // Keep the toast open and paused so the user can retry or dismiss.
    };

    try {
      const result = onUndoRef.current(notesToRestore);
      if (result && typeof (result as Promise<void>).then === "function") {
        setIsUndoing(true);
        (result as Promise<void>).then(finishSuccess, finishError);
      } else {
        finishSuccess();
      }
    } catch {
      finishError();
    }
  }, [announcePolite, closeToast, pauseTimer, restoreFocusIfSafe]);

  const notifyArchived = useCallback(
    (note: ArchivedNoteRef) => {
      const prev = batchRef.current;
      const next = prev.some((item) => item.id === note.id)
        ? prev
        : [...prev, note];
      batchRef.current = next;
      setBatch(next);
      setErrorMessage("");

      if (durationMs !== null) {
        remainingMsRef.current = durationMs;
        if (shouldPause()) {
          setIsPaused(true);
        } else {
          startTimer();
        }
      }

      const count = next.length;
      const announcement =
        count === 1
          ? "Note archived. Press F8 to jump to Undo."
          : `${count} notes archived. Press F8 to jump to Undo.`;
      announcePolite(announcement, ANNOUNCE_DEBOUNCE_MS);
    },
    [announcePolite, durationMs, shouldPause, startTimer],
  );

  // Pause when tab is hidden; resume when visible (unless hovered/focused).
  useEffect(() => {
    const onVisibilityChange = () => {
      if (document.hidden) {
        isHiddenRef.current = true;
        pauseTimer();
      } else {
        isHiddenRef.current = false;
        resumeTimer();
      }
    };
    document.addEventListener("visibilitychange", onVisibilityChange);
    return () =>
      document.removeEventListener("visibilitychange", onVisibilityChange);
  }, [pauseTimer, resumeTimer]);

  // Global hotkeys active only while a toast is open.
  const isOpen = batch.length > 0;
  useEffect(() => {
    if (!isOpen) return;

    const onKeyDown = (e: KeyboardEvent) => {
      // F8 jumps focus to Undo without stealing focus on trigger.
      if (
        e.key === "F8" &&
        !e.metaKey &&
        !e.ctrlKey &&
        !e.altKey &&
        !e.shiftKey
      ) {
        e.preventDefault();
        if (
          document.activeElement instanceof HTMLElement &&
          !toastRef.current?.contains(document.activeElement)
        ) {
          returnFocusRef.current = document.activeElement;
        }
        undoButtonRef.current?.focus();
        return;
      }

      // Cmd/Ctrl+Z undoes only outside editable elements so note text undo stays intact.
      if (
        (e.metaKey || e.ctrlKey) &&
        !e.shiftKey &&
        !e.altKey &&
        e.key.toLowerCase() === "z" &&
        !e.defaultPrevented &&
        !isEditableElement(e.target)
      ) {
        e.preventDefault();
        handleUndo();
        return;
      }

      // Escape dismisses when not consumed by a dialog/popover/editor.
      if (
        e.key === "Escape" &&
        !e.defaultPrevented &&
        !(
          document.activeElement instanceof HTMLElement &&
          document.activeElement.closest(
            '[role="dialog"], [aria-modal="true"], [role="menu"], [role="listbox"], [role="combobox"]',
          )
        ) &&
        !isEditableElement(e.target)
      ) {
        e.preventDefault();
        handleDismiss({ restoreFocus: true });
      }
    };

    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [handleDismiss, handleUndo, isOpen]);

  // Cleanup timers on unmount.
  useEffect(() => {
    mountedRef.current = true;
    return () => {
      mountedRef.current = false;
      clearAutoCloseTimer();
      clearLiveTimers();
    };
  }, [clearAutoCloseTimer, clearLiveTimers]);

  const ToastRegion = (
    <>
      {/* Permanently mounted, visually hidden live regions (text only). */}
      <div
        className="sr-only"
        role="status"
        aria-live="polite"
        aria-atomic="true"
      >
        {liveMessage}
      </div>
      <div className="sr-only" role="alert" aria-atomic="true">
        {errorMessage}
      </div>

      {/* Interactive toast region, separate from live regions. */}
      {isOpen && (
        <div
          ref={toastRef}
          role="region"
          aria-label="Archive notification"
          className="archive-toast"
          data-paused={isPaused ? "true" : undefined}
          onMouseEnter={() => {
            isHoveredRef.current = true;
            pauseTimer();
          }}
          onMouseLeave={() => {
            isHoveredRef.current = false;
            resumeTimer();
          }}
          onFocus={() => {
            isFocusedRef.current = true;
            pauseTimer();
          }}
          onBlur={(e) => {
            if (!e.currentTarget.contains(e.relatedTarget as Node | null)) {
              isFocusedRef.current = false;
              returnFocusRef.current = null;
              resumeTimer();
            }
          }}
          onKeyDown={(e) => {
            if (e.key === "Escape") {
              e.stopPropagation();
              handleDismiss({ restoreFocus: true });
            }
          }}
        >
          <span className="archive-toast__message">
            {batch.length === 1
              ? "Note archived"
              : `${batch.length} notes archived`}
          </span>

          {errorMessage && (
            <span className="archive-toast__error">{errorMessage}</span>
          )}

          <div className="archive-toast__actions">
            <button
              ref={undoButtonRef}
              type="button"
              className="archive-toast__undo"
              aria-keyshortcuts="F8 Control+Z Meta+Z"
              aria-busy={isUndoing || undefined}
              disabled={isUndoing}
              onClick={handleUndo}
            >
              {batch.length === 1 ? "Undo" : "Undo all"}
            </button>
            <button
              type="button"
              className="archive-toast__dismiss"
              aria-label="Dismiss notification"
              onClick={() => handleDismiss({ restoreFocus: true })}
            >
              <span aria-hidden="true">×</span>
            </button>
          </div>
        </div>
      )}
    </>
  );

  return { notifyArchived, ToastRegion, dismiss: handleDismiss };
}
```

#### Minimal CSS (`archive-toast.css`)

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

.archive-toast {
  position: fixed;
  inset-block-end: max(16px, env(safe-area-inset-bottom));
  inset-inline-start: max(16px, env(safe-area-inset-left));
  max-inline-size: min(420px, calc(100vw - 32px));
  z-index: 1000;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 12px;
  padding: 10px 12px;
  border-radius: 8px;
}

.archive-toast__actions {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  margin-inline-start: auto;
}

.archive-toast__undo,
.archive-toast__dismiss {
  min-block-size: 32px;
  min-inline-size: 32px;
}

.archive-toast__undo:focus-visible,
.archive-toast__dismiss:focus-visible {
  outline: 2px solid currentColor;
  outline-offset: 2px;
}

@media (prefers-reduced-motion: reduce) {
  .archive-toast {
    animation: none;
    transition: none;
  }
}
```

*(Style colors/typography/shadow to match Vellum Notes' existing toast tokens; keep `prefers-reduced-motion` strictly for motion, not shortening timing. If you add a visual countdown bar, keep it `aria-hidden="true"`, sync it with `data-paused="true"` via `animation-play-state: paused`, and disable its animation under `prefers-reduced-motion: reduce`.)*

#### Wiring it in (minimal change)

Render `{ToastRegion}` **before the note list** in the app shell (e.g., right after any skip link), and keep your archive handler untouched except for calling `notifyArchived({ id, title })`:

```tsx
const { notifyArchived, ToastRegion } = useArchiveToast({
  // Use `null` instead of 8000 if Vellum Notes has no separate Archive view.
  durationMs: 8000,
  onUndo: (notes) => restoreNotes(notes.map((n) => n.id)),
});
```

---

### Quick verification checklist before shipping

- **Single live announcement:** Archive one note with VoiceOver/NVDA active—expect a polite `"Note archived. Press F8 to jump to Undo."` without interrupting current speech or reading button labels inside the announcement.
- **Repeat identical archive:** Let the toast expire, archive another note—confirm the screen reader announces `"Note archived..."` again.
- **Pause/resume logic:**
  - Hover over the toast at ~5s, wait 10s—it stays open. Unhover—it stays open at least 2s (`minResumeMs`).
  - Hover *and* focus (`F8`), then unhover—it stays paused until focus leaves.
  - Tab from **Undo** to **Dismiss**—it stays paused.
  - Switch browser tabs immediately after archiving, return 10s later—it pauses while hidden and finishes cleanly when visible.
  - Click **Undo** or **Dismiss**, then archive another note—confirm the new toast auto-dismisses normally (no stuck paused flag).
- **Keyboard ergonomics:**
  - Archive a note from card #1—focus is not stolen. Press `F8` to jump straight to **Undo**, then `Escape` to dismiss and return focus.
  - Inside a note editor `<textarea>`/`contenteditable`, confirm `Cmd/Ctrl+Z` still undoes *text*, not archive. Outside an editor, confirm `Cmd/Ctrl+Z` triggers **Undo**.
- **Rapid batching:** Archive 3 notes within 1s—confirm only **1** toast renders bottom-left (`"3 notes archived"` / `"Undo all"`), the bottom of the sidebar stays uncovered, the screen reader announces the coalesced count once instead of 3 overlapping utterances, and clicking **Undo all** restores all 3 notes and announces `"3 notes restored."`.
- **Double-click & async failure:** Double-click **Undo** quickly (`onUndo` runs once). Simulate a rejected Promise—confirm toast stays open, stays paused, and announces `"Could not undo archive. Try again."` via `role="alert"`.

If you paste the current archive toast component file (or grant access to it), I can tailor this directly to your existing code and styling conventions.
