### What was breaking in the original

- **Arabic script shaping:** Wrapping individual characters in `inline-block` breaks cursive connections, mandatory ligatures (e.g., `لا`), and combining diacritics (harakat), and `[...str]` splits by code points rather than grapheme clusters.
- **Broken wraps on resize:** Making every character an `inline-block` lets lines break mid-word, while turning spaces into `\u00A0` prevents normal word-boundary wrapping.
- **Multi-line clipping:** `overflow: hidden` on `.hero-title` clips the whole block, so line 2 rises *through* line 1 instead of emerging from its own baseline.
- **Screen readers & no-JS:** Splitting into character `<span>`s makes VoiceOver/screen readers pause or spell out letters; putting `opacity: 0` on the base style hides text if animations don't run, and `forwards` without `both` causes a flash before `animation-delay`.
- **Reduced motion:** No `prefers-reduced-motion` guard in CSS or JS.

---

### Polished solution

Switch from per-character spans to **word-level masked reveals**: every word keeps intact cursive shaping, ligatures, and kerning; normal spaces between masks handle resize reflow automatically; and each word rises cleanly out of its own baseline.

#### HTML (progressive enhancement — readable with no JS)

```html
<!-- Use dir="rtl" lang="ar" on <html> or the element for Arabic pages -->
<h1 class="hero-title">Design systems that speak every language</h1>
```

#### CSS

```css
.hero-title {
  text-wrap: balance;
}

/* Never apply letter-spacing to Arabic — it disconnects cursive glyphs */
.hero-title:lang(en) {
  letter-spacing: -0.02em;
}

/* Visually hidden full string for screen readers; excluded from copy-paste */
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
  user-select: none;
}

.hero-title .word-mask {
  display: inline-block;
  max-width: 100%;
  overflow: hidden; /* fallback */
  overflow: clip;
  vertical-align: bottom;
  /* Headroom for Latin descenders (g, y, p) and Arabic diacritics/strokes */
  padding-block: 0.14em 0.22em;
  margin-block: -0.14em -0.22em;
}

.hero-title .word {
  display: inline-block;
}

@media (prefers-reduced-motion: no-preference) {
  .hero-title.is-animated .word {
    animation: hero-word-rise 0.6s cubic-bezier(0.22, 1, 0.36, 1) var(--word-delay, 0ms) both;
  }
}

@keyframes hero-word-rise {
  from {
    transform: translate3d(0, 115%, 0);
    opacity: 0;
  }
  to {
    transform: translate3d(0, 0, 0);
    opacity: 1;
  }
}
```

#### JavaScript

```js
const reducedMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

function animateTitle(el, str) {
  // Support both progressive HTML text and dynamic strings (e.g. language switcher)
  const text = (str ?? el.dataset.heroText ?? el.textContent ?? '').trim();
  if (!text) return;
  el.dataset.heroText = text;

  // Honor reduced motion: keep plain, unsplit text
  if (reducedMotionQuery.matches) {
    el.textContent = text;
    el.classList.remove('is-animated');
    return;
  }

  const words = text.split(/\s+/);
  // Crisp editorial stagger (~55ms/word), capped so long headlines stay snappy
  const stepMs = Math.min(55, 360 / Math.max(words.length - 1, 1));

  const frag = document.createDocumentFragment();

  // Intact string for screen readers & translation tools
  const srOnly = document.createElement('span');
  srOnly.className = 'sr-only';
  srOnly.textContent = text;
  frag.appendChild(srOnly);

  // Visual animated layer hidden from assistive tech
  const visual = document.createElement('span');
  visual.setAttribute('aria-hidden', 'true');

  words.forEach((word, i) => {
    const mask = document.createElement('span');
    mask.className = 'word-mask';

    const inner = document.createElement('span');
    inner.className = 'word';
    inner.style.setProperty('--word-delay', `${Math.round(i * stepMs)}ms`);
    inner.textContent = word;

    mask.appendChild(inner);
    visual.appendChild(mask);

    // Real space between masks so lines wrap cleanly on resize
    if (i < words.length - 1) {
      visual.appendChild(document.createTextNode(' '));
    }
  });

  frag.appendChild(visual);
  el.replaceChildren(frag);
  el.classList.add('is-animated');
}
```

---

### Key details

- **Editorial feel:** `0.6s` with `cubic-bezier(0.22, 1, 0.36, 1)` gives a fast, confident rise with a calm settle and zero bounce. `animation-fill-mode: both` holds each word hidden during its delay without needing `opacity: 0` on the base class.
- **Arabic & RTL:** Because words stay in logical DOM order, `dir="rtl"` automatically lays out and staggers Arabic words right-to-left while preserving all cursive joins, ligatures, and diacritics. *(Edge case: if an Arabic headline embeds a multi-word English phrase, keep that phrase in a single `.word-mask` or `<bdi>` so `inline-block` BiDi isolation doesn't reverse the two English words.)*
- **Resize safety:** Normal `' '` text nodes between `.word-mask` elements let the browser reflow lines naturally at word boundaries with no `ResizeObserver` or re-splitting needed.
- **No-JS & LCP:** The headline is visible in the initial HTML and only hidden/animated inside `@media (prefers-reduced-motion: no-preference)` once `.is-animated` is added.
- **Screen readers & copy-paste:** Assistive tech reads the single intact `.sr-only` string, while `user-select: none` on `.sr-only` ensures selecting and copying the visible headline doesn't duplicate the text.
