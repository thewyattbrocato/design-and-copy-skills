```html
<!-- English -->
<h1 class="hero-title" lang="en" dir="ltr">
  Design systems that scale across languages
</h1>

<!-- Arabic -->
<h1 class="hero-title" lang="ar" dir="rtl">
  أنظمة تصميم تتوسع عبر اللغات
</h1>
```

```css
/* Visible by default so no-JS, stalled scripts, and t=0 renders stay legible */
.hero-title {
  line-height: 1.25;
  text-wrap: balance;
}

.hero-title:lang(ar) {
  line-height: 1.38; /* extra headroom for Arabic ascenders, descenders, and diacritics */
}

/* Padded mask per line: clears descenders (g, y, p, q) and diacritics without shifting layout */
.hero-title .hero-line-mask {
  display: block;
  overflow: hidden;
  padding-block: 0.14em 0.24em;
  margin-block: -0.14em -0.24em;
}

.hero-title .hero-line {
  display: block;
  transform: none;
  opacity: 1;
}

@media (prefers-reduced-motion: no-preference) {
  .hero-title.is-animating .hero-line {
    animation: hero-line-rise 0.42s cubic-bezier(0.22, 1, 0.36, 1) both;
    animation-delay: var(--line-delay, 0ms);
  }
}

@keyframes hero-line-rise {
  from {
    transform: translateY(0.7em);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce) {
  .hero-title.is-animating .hero-line {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```

```js
function animateTitle(el, str) {
  const text = (str ?? el.textContent ?? '').replace(/\s+/g, ' ').trim();
  if (!text) return;

  // Honor reduced motion: keep plain, immediately legible text
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    el.textContent = text;
    return;
  }

  // Group intact words into visual lines (never split characters—preserves Arabic shaping & ligatures)
  const lines = measureVisualLines(el, text);
  const staggerMs = 80;

  // Preserve the complete phrase for screen readers while visual lines animate
  el.setAttribute('aria-label', text);
  el.textContent = '';
  el.classList.add('is-animating');

  let lastLineEl = null;
  lines.forEach((lineText, i) => {
    const mask = document.createElement('span');
    mask.className = 'hero-line-mask';
    mask.setAttribute('aria-hidden', 'true');

    const line = document.createElement('span');
    line.className = 'hero-line';
    line.style.setProperty('--line-delay', `${i * staggerMs}ms`);
    line.textContent = lineText;

    mask.appendChild(line);
    el.appendChild(mask);
    lastLineEl = line;
  });

  // Restore clean plain text once settled (or on resize) so responsive wrapping stays native
  let cleaned = false;
  const cleanup = () => {
    if (cleaned) return;
    cleaned = true;
    clearTimeout(fallbackTimer);
    ro?.disconnect();
    el.textContent = text;
    el.removeAttribute('aria-label');
    el.classList.remove('is-animating');
  };

  let lastWidth = null;
  const ro = typeof ResizeObserver !== 'undefined'
    ? new ResizeObserver(([entry]) => {
        const width = entry.contentRect.width;
        if (lastWidth !== null && Math.abs(width - lastWidth) > 1) cleanup();
        lastWidth = width;
      })
    : null;
  ro?.observe(el);

  lastLineEl?.addEventListener('animationend', cleanup, { once: true });
  const fallbackTimer = setTimeout(cleanup, (lines.length - 1) * staggerMs + 550);
}

function measureVisualLines(el, text) {
  const words = text.split(' ');
  const frag = document.createDocumentFragment();
  const probes = words.map((word, idx) => {
    const span = document.createElement('span');
    span.textContent = idx < words.length - 1 ? `${word} ` : word;
    frag.appendChild(span);
    return span;
  });

  el.textContent = '';
  el.appendChild(frag);

  const lines = [];
  let current = [];
  let currentTop = null;

  for (const span of probes) {
    const top = Math.round(span.getBoundingClientRect().top);
    if (currentTop === null || Math.abs(top - currentTop) <= 4) {
      current.push(span.textContent.trimEnd());
      if (currentTop === null) currentTop = top;
    } else {
      lines.push(current.join(' '));
      current = [span.textContent.trimEnd()];
      currentTop = top;
    }
  }
  if (current.length) lines.push(current.join(' '));
  return lines;
}
```

### What changed and why
- **Arabic script & ligatures**: Replaced per-character `<span class="char">` splitting with **line-level** spans containing unbroken text nodes, so Arabic contextual forms, cursive joins, diacritics, and RTL ordering render natively.
- **Responsive wrapping on resize**: Removed `\u00A0` (`&nbsp;`) and `inline-block` character boxes; after the reveal finishes—or immediately if the viewport/container resizes mid-reveal—the DOM restores to plain text so wrapping is 100% native.
- **Descender & diacritic clearance**: Raised `line-height` (`1.25` Latin, `1.38` Arabic) and added `padding-block` with matching negative `margin-block` on `.hero-line-mask` so `overflow: hidden` never shears `g/y/p/q` or Arabic vowels/dots.
- **Editorial motion**: Uses a restrained `0.7em` vertical rise + opacity fade (`420ms`, `cubic-bezier(0.22, 1, 0.36, 1)`) staggered `80ms` per line instead of noisy character-by-character cascades.
- **Screen readers & no-JS readability**: Headline text lives in the HTML and is visible by default (`opacity: 1`); during animation, `aria-label` preserves the full phrase while visual masks carry `aria-hidden="true"`, then cleans up to plain semantic `<h1>` text.
- **Reduced motion**: Gated in both CSS (`@media (prefers-reduced-motion: no-preference)`) and JS (`matchMedia`), rendering immediate, static, full-contrast text when reduced motion is enabled.

*Assumptions: 1–3 line web hero headline, `lang`/`dir` set on the document or heading, and `animateTitle(el)` runs on initial load or intersection (if you want zero line-measurement JS, remove the line-splitting step and apply `.hero-line-mask` + `.hero-line` to the whole heading block).*
