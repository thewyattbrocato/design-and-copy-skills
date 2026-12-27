I can’t inspect or edit the Vellum Notes repository files from here — `run_command` is blocked by a deny rule so I can’t list the directory, and common entry paths (`package.json`, `index.html`, `src/App.tsx`, `src/components/ArchiveToast.tsx`, `src/Toast.tsx`, etc.) returned `file does not exist`. The local skill files under `~/.claude/skills/` (`interface-behavior`, `ux-microcopy`) hit the same deny rule.

If you share the toast component’s exact path or paste its code, I can apply a minimal patch directly to it. Below is the exact behavior fix and a drop-in React/TypeScript reference implementation (adaptable to any framework) that addresses all five issues without touching the rest of the app.

---

### Changes to Make

| Current behavior | Fix |
| --- | --- |
| Mounts/unmounts a fresh `<div role="alert">` per toast | Keep **one permanently mounted, visually hidden `<div role="status" aria-live="polite" aria-atomic="true">`** separate from the visual toast card. Archive confirmation is routine, not an error, so it should be `polite` (`role="status"`), never `assertive` (`role="alert"`). Reserve `role="alert"` only for failures (e.g., archive request failed). |
| `setTimeout(() => closeToast(), 4000)` unconditionally removes the toast | Extend auto-dismiss to **`8000ms`** (8–10s range for actionable toasts) and track **remaining time** with independent pause reasons (`'hover'`, `'focus'`, `'hidden'`). Do **not** auto-dismiss at all if archiving permanently deletes the note — under **WCAG 2.2.1 (Timing Adjustable)**, an auto-dismissed Undo toast is only safe when archived notes remain recoverable in an Archive view. |
| Hover or focus does not pause the timer | Pause on `pointerenter` (guard `e.pointerType !== 'touch'` to avoid stuck hover on touch screens), `focus` inside the toast, and `document.visibilityState === 'hidden'`. In `onBlur`, check `!e.currentTarget.contains(e.relatedTarget)` so tabbing from **Undo** to **Dismiss** does not resume the timer. On resume (only when all pause reasons clear), enforce a minimum grace window (`Math.max(remaining, 2000)`). Reset `'hover'`/`'focus'` on close so a later toast never inherits a stale pause flag. Add an explicit **Dismiss** (`×`) button and **`Escape`** handling inside the toast. |
| Keyboard users must Tab through ~40 note cards to reach **Undo** | **Do not steal focus** on archive (breaks rapid triage) and do not use positive `tabindex`. Instead: (1) render the toast landmark **near the top of `<main>` / app shell** in DOM order while keeping it visually `position: fixed` bottom-left, (2) support **`Cmd+Z` / `Ctrl+Z`** outside inputs/textareas/dialogs for instant 1-keystroke undo, (3) support **`Alt+Shift+N`** (using `event.code === 'KeyN'` so macOS Option doesn’t mangle `event.key`; avoids Chrome/Safari `F6` address-bar collisions) to jump focus into the toast and return to the saved trigger on `Escape`/Dismiss, and (4) ensure the note list moves focus to the next/previous card when an archived card unmounts instead of dropping focus to `<body>`. |
| Rapidly archiving 3 notes stacks 3 toasts vertically over the sidebar | Maintain **one coalesced batch** (`ArchivedNote[]`, deduplicated by `id`) and render **at most one compact toast**. Show `"Note archived"` with `"Undo"` for 1 item, and `"3 notes archived"` with `"Undo all"` for multiple items (so the button and `Cmd/Ctrl+Z` restore the full visible batch consistently). Refresh the `8000ms` remaining time on each new archive and coalesce the SR live-region update (~120ms) so screen readers announce `"3 notes archived…"` once instead of three overlapping messages. |

---

### Reference Implementation (`ArchiveToast.tsx`)

Mount `<ArchiveToast />` **early in the DOM** (right after the skip link or at the top of `<main>`, *not* after the note list) while keeping it visually anchored bottom-left.

```tsx
import React, {
  useCallback,
  useEffect,
  useImperativeHandle,
  useRef,
  useState,
} from 'react';

export interface ArchivedNote {
  id: string;
  title?: string;
}

export interface ArchiveToastHandle {
  /** Call whenever a note is archived. Coalesces rapid archives into one toast. */
  notifyArchived: (note: ArchivedNote) => void;
}

interface ArchiveToastProps {
  /** Restore every note in the active toast batch (must be recoverable in Archive view too). */
  onRestore: (notes: ArchivedNote[]) => void;
  /** Optional hook to focus the restored note card after Undo. */
  autoDismissMs?: number;
  resumeGraceMs?: number;
}

type PauseReason = 'hover' | 'focus' | 'hidden';

const DEFAULT_AUTO_DISMISS_MS = 8000;
const DEFAULT_RESUME_GRACE_MS = 2000;
const ANNOUNCE_COALESCE_MS = 120;

function isMacPlatform(): boolean {
  return (
    typeof navigator !== 'undefined' &&
    /Mac|iPhone|iPad/i.test(navigator.userAgent)
  );
}

function isEditableOrOverlay(target: EventTarget | null): boolean {
  if (!(target instanceof HTMLElement)) return false;
  return (
    target.isContentEditable ||
    Boolean(
      target.closest(
        'input, textarea, select, [role="textbox"], [role="dialog"], dialog[open]'
      )
    )
  );
}

export const ArchiveToast = React.forwardRef<ArchiveToastHandle, ArchiveToastProps>(
  function ArchiveToast(
    {
      onRestore,
      autoDismissMs = DEFAULT_AUTO_DISMISS_MS,
      resumeGraceMs = DEFAULT_RESUME_GRACE_MS,
    },
    ref
  ) {
    const [items, setItems] = useState<ArchivedNote[]>([]);
    const [announcement, setAnnouncement] = useState('');
    const [isPaused, setIsPaused] = useState(false);

    const itemsRef = useRef<ArchivedNote[]>([]);
    const toastRef = useRef<HTMLElement | null>(null);
    const undoButtonRef = useRef<HTMLButtonElement | null>(null);
    const previousFocusRef = useRef<HTMLElement | null>(null);

    const pauseReasonsRef = useRef<Set<PauseReason>>(new Set());
    const dismissTimerRef = useRef<number | null>(null);
    const startedAtRef = useRef<number | null>(null);
    const remainingMsRef = useRef<number>(autoDismissMs);

    const announceTimerRef = useRef<number | null>(null);
    const clearAnnounceTimerRef = useRef<number | null>(null);
    const lastAnnouncementRef = useRef('');

    const isMac = isMacPlatform();
    const undoShortcutLabel = isMac ? 'Command+Z' : 'Control+Z';

    const clearDismissTimer = useCallback(() => {
      if (dismissTimerRef.current !== null) {
        window.clearTimeout(dismissTimerRef.current);
        dismissTimerRef.current = null;
      }
      startedAtRef.current = null;
    }, []);

    const clearAnnouncement = useCallback(() => {
      if (announceTimerRef.current !== null) {
        window.clearTimeout(announceTimerRef.current);
        announceTimerRef.current = null;
      }
      if (clearAnnounceTimerRef.current !== null) {
        window.clearTimeout(clearAnnounceTimerRef.current);
        clearAnnounceTimerRef.current = null;
      }
      lastAnnouncementRef.current = '';
      setAnnouncement('');
    }, []);

    const announce = useCallback(
      (message: string, options?: { delayMs?: number; autoClearMs?: number }) => {
        const delayMs = options?.delayMs ?? ANNOUNCE_COALESCE_MS;
        const autoClearMs = options?.autoClearMs;

        if (announceTimerRef.current !== null) {
          window.clearTimeout(announceTimerRef.current);
          announceTimerRef.current = null;
        }
        if (clearAnnounceTimerRef.current !== null) {
          window.clearTimeout(clearAnnounceTimerRef.current);
          clearAnnounceTimerRef.current = null;
        }

        // Clearing before writing forces re-announcement when text matches the previous message
        // and coalesces rapid archive bursts into a single announcement.
        setAnnouncement('');

        announceTimerRef.current = window.setTimeout(() => {
          announceTimerRef.current = null;
          lastAnnouncementRef.current = message;
          setAnnouncement(message);

          if (autoClearMs) {
            clearAnnounceTimerRef.current = window.setTimeout(() => {
              clearAnnounceTimerRef.current = null;
              lastAnnouncementRef.current = '';
              setAnnouncement('');
            }, autoClearMs);
          }
        }, delayMs);
      },
      []
    );

    const closeToast = useCallback(
      (reason: 'timeout' | 'dismiss' | 'undo', restoredCount?: number) => {
        clearDismissTimer();
        pauseReasonsRef.current.delete('hover');
        pauseReasonsRef.current.delete('focus');
        setIsPaused(pauseReasonsRef.current.size > 0);

        const hadFocus = Boolean(toastRef.current?.contains(document.activeElement));
        const fallbackFocus = previousFocusRef.current;
        previousFocusRef.current = null;

        itemsRef.current = [];
        setItems([]);

        if (reason === 'undo' && restoredCount) {
          announce(
            restoredCount === 1
              ? 'Note restored.'
              : `${restoredCount} notes restored.`,
            { delayMs: 50, autoClearMs: 3000 }
          );
          if (hadFocus && fallbackFocus?.isConnected) {
            window.requestAnimationFrame(() => {
              const active = document.activeElement;
              if (!active || active === document.body || active === document.documentElement) {
                fallbackFocus.focus();
              }
            });
          }
          return;
        }

        clearAnnouncement();
        if (reason === 'dismiss' && hadFocus && fallbackFocus?.isConnected) {
          window.requestAnimationFrame(() => fallbackFocus.focus());
        }
      },
      [announce, clearAnnouncement, clearDismissTimer]
    );

    const startTimer = useCallback(() => {
      if (
        dismissTimerRef.current !== null ||
        itemsRef.current.length === 0 ||
        pauseReasonsRef.current.size > 0
      ) {
        return;
      }
      startedAtRef.current = Date.now();
      dismissTimerRef.current = window.setTimeout(() => {
        closeToast('timeout');
      }, remainingMsRef.current);
    }, [closeToast]);

    const pause = useCallback(
      (reason: PauseReason) => {
        pauseReasonsRef.current.add(reason);
        if (dismissTimerRef.current !== null && startedAtRef.current !== null) {
          const elapsed = Date.now() - startedAtRef.current;
          remainingMsRef.current = Math.max(0, remainingMsRef.current - elapsed);
          clearDismissTimer();
        }
        setIsPaused(true);
      },
      [clearDismissTimer]
    );

    const resume = useCallback(
      (reason: PauseReason) => {
        pauseReasonsRef.current.delete(reason);
        if (pauseReasonsRef.current.size > 0) return;

        setIsPaused(false);
        if (itemsRef.current.length > 0 && dismissTimerRef.current === null) {
          remainingMsRef.current = Math.max(remainingMsRef.current, resumeGraceMs);
          startTimer();
        }
      },
      [resumeGraceMs, startTimer]
    );

    const handleUndo = useCallback(() => {
      const restored = itemsRef.current;
      if (restored.length === 0) return;

      closeToast('undo', restored.length);
      onRestore(restored);
    }, [closeToast, onRestore]);

    const notifyArchived = useCallback(
      (note: ArchivedNote) => {
        const current = itemsRef.current;
        if (current.some((existing) => existing.id === note.id)) return;

        const next = [...current, note];
        itemsRef.current = next;
        setItems(next);

        remainingMsRef.current = autoDismissMs;
        clearDismissTimer();
        if (pauseReasonsRef.current.size === 0) {
          setIsPaused(false);
          startTimer();
        } else {
          setIsPaused(true);
        }

        const countLabel =
          next.length === 1 ? 'Note archived.' : `${next.length} notes archived.`;
        announce(`${countLabel} Press ${undoShortcutLabel} to undo.`);
      },
      [announce, autoDismissMs, clearDismissTimer, startTimer, undoShortcutLabel]
    );

    useImperativeHandle(ref, () => ({ notifyArchived }), [notifyArchived]);

    // Sync document visibility so the countdown pauses while the tab is hidden.
    useEffect(() => {
      if (document.visibilityState === 'hidden') {
        pauseReasonsRef.current.add('hidden');
      }

      const handleVisibilityChange = () => {
        if (document.visibilityState === 'hidden') {
          pause('hidden');
        } else {
          resume('hidden');
        }
      };

      document.addEventListener('visibilitychange', handleVisibilityChange);
      return () => {
        document.removeEventListener('visibilitychange', handleVisibilityChange);
        clearDismissTimer();
        clearAnnouncement();
      };
    }, [clearAnnouncement, clearDismissTimer, pause, resume]);

    // Global shortcuts: Cmd/Ctrl+Z to undo immediately, Alt+Shift+N to jump to toast.
    useEffect(() => {
      const handleKeyDown = (event: KeyboardEvent) => {
        if (event.defaultPrevented || event.isComposing) return;
        if (itemsRef.current.length === 0) return;
        if (isEditableOrOverlay(event.target)) return;

        const isUndoShortcut =
          (event.metaKey || event.ctrlKey) &&
          !event.shiftKey &&
          !event.altKey &&
          event.key.toLowerCase() === 'z';

        if (isUndoShortcut) {
          event.preventDefault();
          handleUndo();
          return;
        }

        // Use event.code so macOS Option+Shift+N still matches.
        const isFocusToastShortcut =
          event.altKey && event.shiftKey && event.code === 'KeyN';

        if (isFocusToastShortcut) {
          event.preventDefault();
          if (!toastRef.current?.contains(document.activeElement)) {
            previousFocusRef.current =
              document.activeElement instanceof HTMLElement
                ? document.activeElement
                : null;
          }
          undoButtonRef.current?.focus();
        }
      };

      window.addEventListener('keydown', handleKeyDown);
      return () => window.removeEventListener('keydown', handleKeyDown);
    }, [handleUndo]);

    const count = items.length;
    const message = count === 1 ? 'Note archived' : `${count} notes archived`;
    const undoLabel = count === 1 ? 'Undo' : 'Undo all';

    return (
      <>
        {/* Persistent polite live region — always mounted, never torn down on timeout */}
        <div
          role="status"
          aria-live="polite"
          aria-atomic="true"
          className="sr-only"
        >
          {announcement}
        </div>

        {/* Visual toast — only rendered when active so empty landmarks don't pollute navigation */}
        {count > 0 && (
          <section
            ref={toastRef}
            role="region"
            aria-label="Notifications"
            data-paused={isPaused || undefined}
            className="archive-toast"
            onPointerEnter={(e) => {
              if (e.pointerType !== 'touch') pause('hover');
            }}
            onPointerLeave={(e) => {
              if (e.pointerType !== 'touch') resume('hover');
            }}
            onFocus={() => pause('focus')}
            onBlur={(e) => {
              if (!e.currentTarget.contains(e.relatedTarget as Node | null)) {
                resume('focus');
              }
            }}
            onKeyDown={(e) => {
              if (e.key === 'Escape') {
                e.preventDefault();
                e.stopPropagation();
                closeToast('dismiss');
              }
            }}
          >
            <span className="archive-toast__message">{message}</span>

            <div className="archive-toast__actions">
              <button
                ref={undoButtonRef}
                type="button"
                className="archive-toast__undo"
                aria-keyshortcuts={isMac ? 'Meta+Z' : 'Control+Z'}
                onClick={handleUndo}
              >
                {undoLabel}
              </button>

              <button
                type="button"
                className="archive-toast__dismiss"
                aria-label="Dismiss notification"
                onClick={() => closeToast('dismiss')}
              >
                <span aria-hidden="true">×</span>
              </button>
            </div>
          </section>
        )}
      </>
    );
  }
);
```

### Minimal CSS (`archive-toast.css`)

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
  inset-block-end: max(1rem, env(safe-area-inset-bottom));
  inset-inline-start: 1rem;
  z-index: 50;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  max-width: calc(100vw - 2rem);
  min-height: 3rem;
  padding: 0.5rem 0.75rem 0.5rem 1rem;
  /* Keep your existing Vellum Notes surface, color, border, radius, and shadow tokens */
}

.archive-toast__actions {
  display: flex;
  align-items: center;
  gap: 0.25rem;
}

/* If you render a countdown bar, pause it visually alongside the timer */
.archive-toast[data-paused] .archive-toast__progress {
  animation-play-state: paused;
}

@media (prefers-reduced-motion: reduce) {
  .archive-toast,
  .archive-toast__progress {
    animation: none !important;
    transition: none !important;
  }
}
```

### Integration Notes & Edge Cases
- **When archiving removes a note card**, move focus in the note list to the next card (or previous card if it was the last item, or the empty-state heading with `tabIndex={-1}`), so keyboard users stay in flow instead of falling to `<body>`.
- **Single bottom-left toast vs. sidebar footer**: preventing vertical stacking resolves the sidebar pile-up; if the single toast still overlaps a pinned sidebar footer item on short viewports, give the sidebar scroll area `padding-bottom` matching the toast height (or offset `inset-inline-start` past the sidebar width on desktop).
- **Restore failure**: if `onRestore` is async and fails, surface the error in a separate `role="alert"` announcement instead of silently reporting `"Note restored."`.
- **Toast DOM placement**: render `<ArchiveToast />` near the top of `<main>` (before the 40 note cards) so Tab/landmark navigation reaches it quickly without any focus theft.

### Verification Checklist
1. **Screen reader (VoiceOver / NVDA)**: archive 1 note → announces `"Note archived. Press … to undo."` politely without cutting off current speech; dismiss and archive another note → re-announces reliably; click **Undo** → announces `"Note restored."`.
2. **Rapid 3-note archive**: archive 3 notes within 100ms → only **one** toast renders (`"3 notes archived"` + `"Undo all"`), timer resets to full 8s, screen reader announces the batched count once, and clicking **Undo all** restores all 3 notes.
3. **Timer pause/resume**: hover with a mouse (leave, then wait ≥2s grace); focus **Undo**, Tab to **Dismiss** (timer stays paused); switch browser tabs and return (timer did not expire while hidden).
4. **Keyboard flow**: archive card #20 → focus lands on card #21; `Cmd/Ctrl+Z` restores immediately; `Alt+Shift+N` jumps to **Undo** and `Escape` dismisses while returning focus to card #21.
5. **No irreversible loss**: confirm archived notes remain accessible and restorable in the Archive view after the 8s timeout expires.

Share the toast component file path (or paste it here) if you’d like me to integrate this directly into your codebase with the minimal diff.
