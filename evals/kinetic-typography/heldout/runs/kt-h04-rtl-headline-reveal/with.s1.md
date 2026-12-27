### HTML

Keep the full headline in semantic markup so it is immediately readable before JS runs, if JS fails, or when printed:

```html
<h1 class="hero-title">Design that reads clearly in every script</h1>
<!-- Arabic -->
<h1 class="hero-title" lang="ar" dir="rtl">تصميم يقرأ بوضوح في كل لغة</h1>
```

### CSS

```css
/* Visible and naturally wrapped by default (t=0, no-JS, print) */
.hero-title {
  line-height: 1.25;
  margin: 0;
}

.hero-title:lang(ar) {
  line-height: 1.35;
}

.hero-line-mask {
  display: block;
  overflow: hidden;
  /* Clearance for Latin descenders (g, j, p, q, y) and Arabic descenders/tashkeel */
  padding-block: 0.16em 0.28em;
  margin-block: -0.16em -0.28em;
  padding-inline: 0.08em;
  margin-inline: -0.08em;
}

.hero-line {
  display: block;
  opacity: 1;
  transform: none;
}

@media (prefers-reduced-motion: no-preference) {
  .hero-title.is-animating .hero-line {
    animation: hero-rise 0.38s cubic-bezier(0.22, 1, 0.36, 1) both;
  }
}

@keyframes hero-rise {
  from {
    transform: translateY(0.65em);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce), print {
  .hero-title.is-animating .hero-line {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```

### JavaScript

```js
function animateTitle(el, str) {
  const text = (str ?? el.textContent).replace(/\s+/g, ' ').trim();
  if (!text) return;

  // Honor reduced motion: leave intact, full-contrast static text
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    if (str !== undefined) el.textContent = text;
    return;
  }

  // Temporarily measure natural line breaks in the current layout & script (LTR/RTL)
  const words = text.split(' ');
  el.textContent = '';
  const wordSpans = words.map((word, idx) => {
    const span = document.createElement('span');
    span.textContent = word;
    el.appendChild(span);
    if (idx < words.length - 1) el.appendChild(document.createTextNode(' '));
    return span;
  });

  const lines = [];
  let currentTop = null;
  for (const span of wordSpans) {
    const top = Math.round(span.getBoundingClientRect().top);
    if (currentTop === null || Math.abs(top - currentTop) > 4) {
      lines.push([span.textContent]);
      currentTop = top;
    } else {
      lines[lines.length - 1].push(span.textContent);
    }
  }

  // Preserve intact phrase for screen readers while visual lines animate
  const hadAriaLabel = el.hasAttribute('aria-label');
  const prevAriaLabel = el.getAttribute('aria-label');
  if (!hadAriaLabel) el.setAttribute('aria-label', text);

  const frag = document.createDocumentFragment();
  const lineNodes = lines.map((lineWords, i) => {
    const mask = document.createElement('span');
    mask.className = 'hero-line-mask';
    mask.setAttribute('aria-hidden', 'true');

    const line = document.createElement('span');
    line.className = 'hero-line';
    line.style.animationDelay = `${Math.min(i * 80, 240)}ms`;
    // Single contiguous text node per line keeps Arabic shaping & ligatures intact
    line.textContent = lineWords.join(' ');

    mask.appendChild(line);
    frag.appendChild(mask);
    return line;
  });

  el.textContent = '';
  el.appendChild(frag);
  el.classList.add('is-animating');

  // Restore unwrapped text on finish or resize so line wrapping never breaks
  let cleaned = false;
  const cleanup = () => {
    if (cleaned) return;
    cleaned = true;
    ro?.disconnect();
    el.classList.remove('is-animating');
    el.textContent = text;
    if (!hadAriaLabel) el.removeAttribute('aria-label');
    else if (prevAriaLabel !== null) el.setAttribute('aria-label', prevAriaLabel);
  };

  const initialWidth = el.getBoundingClientRect().width;
  const ro = typeof ResizeObserver !== 'undefined'
    ? new ResizeObserver(([entry]) => {
        if (Math.abs(entry.contentRect.width - initialWidth) > 1) cleanup();
      })
    : null;
  ro?.observe(el);

  const lastLine = lineNodes[lineNodes.length - 1];
  lastLine.addEventListener('animationend', cleanup, { once: true });
  setTimeout(cleanup, 1000);
}

// Usage (wait for fonts if webfont metrics differ sharply from fallback):
// document.fonts.ready.then(() => animateTitle(document.querySelector('.hero-title')));
```

### What changed and why

- **Arabic shaping preserved:** Replaced per-character `<span>` splitting (which detaches Arabic cursive strokes, contextual forms, and ligatures) with a **line-by-line** reveal where each line is a single contiguous text node.
- **No clipped descenders or diacritics:** Added comfortable `line-height` (`1.25`, `1.35` for `:lang(ar)`) and logical `padding-block` / `margin-block` offsets on `.hero-line-mask` so Latin descenders and Arabic diacritics/ascenders clear the mask edge without shifting vertical rhythm.
- **Crisp, editorial motion:** Uses a short `0.65em` masked rise + opacity fade (`0.38s cubic-bezier(0.22, 1, 0.36, 1)`) with an `80ms` per-line stagger capped at `240ms`.
- **No broken wraps on resize:** Removed `\u00A0` replacements and per-character `inline-block` boxes. Once the last line finishes (or immediately if the container resizes mid-animation), `cleanup()` restores the plain text node so responsive wrapping and text selection stay native.
- **No-JS & `t=0` readability:** Base CSS never sets `opacity: 0` or hides the heading; animation styles only activate when `.is-animating` is added under `prefers-reduced-motion: no-preference`.
- **Screen readers & reduced motion:** During the brief animation, `aria-label` preserves the intact phrase while `.hero-line-mask` carries `aria-hidden="true"`. Under `prefers-reduced-motion: reduce`, both JS and CSS skip splitting and motion completely.
