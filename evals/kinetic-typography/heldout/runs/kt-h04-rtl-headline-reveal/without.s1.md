### Key issues in the original snippet
1. **Arabic script breaks:** Wrapping each character in an `inline-block` `<span>` breaks Arabic cursive joining, contextual letter forms, and ligatures (like `لا`), and `[...str]` splits combining diacritics (harakat) from their base letters.
2. **Broken wrapping on resize:** Replacing spaces with `\u00A0` while making every character `inline-block` allows mid-word line breaks instead of natural word wrapping.
3. **Multi-line overlap & clipping:** `overflow: hidden` on `.hero-title` only clips the outer block, so wrapped lines rise over the line above them.
4. **Accessibility & no-JS:** Splitting text into raw spans makes screen readers pause between chunks, and relying on JS to inject the string leaves the headline blank without JS.
5. **Motion & reduced motion:** Missing `@keyframes`, no `prefers-reduced-motion` handling, and uncapped per-character delays make long headlines drag.

---

### Polished solution

Animate **word-by-word** inside per-word clip masks. This preserves 100% of Arabic shaping and ligatures, flows naturally right-to-left under `dir="rtl"`, wraps cleanly at word boundaries on resize, and gives a tighter, more editorial reveal.

#### HTML (real text in the DOM for no-JS & SEO)
```html
<!-- English (LTR) -->
<h1 class="hero-title">Design systems that scale across languages.</h1>

<!-- Arabic (RTL) -->
<h1 class="hero-title" lang="ar" dir="rtl">أنظمة تصميم تتوسع بسلاسة عبر اللغات.</h1>
```

#### CSS
```css
.hero-title {
  text-wrap: balance;
}

.hero-title .sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip-path: inset(50%);
  white-space: nowrap;
  border: 0;
  user-select: none; /* Prevents double-copying when selecting visible text */
}

.hero-title .word-mask {
  display: inline-block;
  overflow: clip; /* Preserves baseline alignment unlike overflow: hidden */
  /* Extra room so Latin descenders and Arabic dots/diacritics aren't clipped */
  padding-block: 0.18em;
  margin-block: -0.18em;
  padding-inline: 0.04em;
  margin-inline: -0.04em;
}

.hero-title .word {
  display: inline-block;
  /* `both` holds the `from` state during delay while keeping base styles visible */
  animation: hero-rise 0.65s cubic-bezier(0.22, 1, 0.36, 1) var(--delay, 0ms) both;
}

@keyframes hero-rise {
  from {
    opacity: 0;
    transform: translateY(115%);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .hero-title .word {
    animation: none;
  }
}
```

#### JavaScript
```js
function animateTitle(el, str) {
  if (!el) return;

  const rawText = str ?? el.dataset.originalText ?? el.textContent ?? '';
  const text = rawText.trim().replace(/\s+/g, ' ');
  if (!text) return;

  // Store clean source text so re-running stays idempotent
  el.dataset.originalText = text;

  // Honor reduced motion: leave plain text untouched
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    el.textContent = text;
    return;
  }

  const fragment = document.createDocumentFragment();

  // Single uninterrupted string for screen readers
  const srOnly = document.createElement('span');
  srOnly.className = 'sr-only';
  srOnly.textContent = text;
  fragment.appendChild(srOnly);

  // Visual animated layer hidden from assistive tech
  const visual = document.createElement('span');
  visual.setAttribute('aria-hidden', 'true');

  const words = text.split(' ');
  const maxTotalStagger = 420; // ms cap so longer headlines stay crisp
  const step = words.length > 1
    ? Math.min(55, maxTotalStagger / (words.length - 1))
    : 0;

  words.forEach((word, i) => {
    const mask = document.createElement('span');
    mask.className = 'word-mask';

    const inner = document.createElement('span');
    inner.className = 'word';
    inner.style.setProperty('--delay', `${Math.round(i * step)}ms`);
    inner.textContent = word;

    mask.appendChild(inner);
    visual.appendChild(mask);

    // Real space text nodes between masks preserve native word wrapping on resize
    if (i < words.length - 1) {
      visual.appendChild(document.createTextNode(' '));
    }
  });

  fragment.appendChild(visual);
  el.replaceChildren(fragment);
}

// Usage (reads existing DOM text automatically)
document.querySelectorAll('.hero-title').forEach((el) => animateTitle(el));
```

### Why these details matter
- **Arabic & RTL fidelity:** Keeping each word intact inside a single text node preserves cursive joining, contextual glyphs, ligatures, and diacritics. Under `dir="rtl"`, word index `0` is rightmost, so the stagger naturally sweeps right-to-left.
- **No clipped glyphs:** `padding-block: 0.18em; margin-block: -0.18em;` expands the clip box without affecting line height, keeping Arabic tashkeel/dots and Latin descenders (`g`, `y`, `p`) intact, while `translateY(115%)` ensures words still start fully hidden.
- **Editorial pacing:** `cubic-bezier(0.22, 1, 0.36, 1)` over `0.65s` with a `55ms` stagger capped at `420ms` total gives a quick, poised settle without bouncing or dragging on long headlines.
- **Resilient defaults:** Because `.hero-title` is never hidden by CSS and `.word` uses `animation-fill-mode: both`, the headline remains readable if JS fails, before JS runs, or when reduced motion is enabled.
