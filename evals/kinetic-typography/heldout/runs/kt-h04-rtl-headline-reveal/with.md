*Assumptions: adult audience, web CSS/JS, English (LTR) and Arabic (RTL) hero headlines, system `prefers-reduced-motion` honored.*

### HTML (visible and semantic before JS runs)

```html
<!-- English (LTR) -->
<h1 class="hero-title" lang="en" dir="ltr">
  Design systems that scale without friction
</h1>

<!-- Arabic (RTL) — optional \n or separate spans for explicit editorial lines -->
<h1 class="hero-title" lang="ar" dir="rtl">
  أنظمة تصميم تنمو بسلاسة دون تعقيد
</h1>
```

### CSS

```css
.hero-title {
  line-height: 1.25;
  /* Resting state is always visible (no-JS, t=0, print, reduced motion) */
  opacity: 1;
}

.hero-title .hero-line {
  display: block;
  overflow: hidden;
  /* Cushion ascenders, descenders (g, j, p, q, y) and Arabic diacritics */
  padding-block: 0.16em 0.26em;
  margin-block: -0.16em -0.26em;
}

.hero-title .hero-line-inner {
  display: block;
  opacity: 1;
  transform: none;
}

@media (prefers-reduced-motion: no-preference) {
  .hero-title.is-animating .hero-line-inner {
    animation: hero-rise 0.38s cubic-bezier(0.22, 1, 0.36, 1) both;
    animation-delay: calc(var(--line-index, 0) * 85ms);
  }
}

@keyframes hero-rise {
  from {
    transform: translateY(0.55em);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce), print {
  .hero-title.is-animating .hero-line-inner {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```

### JavaScript

```js
/**
 * Progressively animates a hero headline as a whole block or explicit lines
 * (split on "\n"), preserving Arabic shaping, word wrapping, and screen readers.
 */
function animateTitle(el, str) {
  const raw = (str ?? el.textContent ?? '').trim();
  if (!raw) return;

  const accessibleText = raw.replace(/\s*\n+\s*/g, ' ');
  const lines = raw.split('\n').map((l) => l.trim()).filter(Boolean);
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Respect reduced motion immediately without splitting or hiding text
  if (reducedMotion) {
    el.classList.remove('is-animating');
    el.removeAttribute('aria-label');
    el.textContent = '';
    lines.forEach((line, i) => {
      if (i > 0) el.appendChild(document.createElement('br'));
      el.appendChild(document.createTextNode(line));
    });
    return;
  }

  // Keep the intact phrase for screen readers; hide visual mask wrappers from AT
  el.setAttribute('aria-label', accessibleText);
  el.textContent = '';

  const fragment = document.createDocumentFragment();
  let lastInner = null;

  lines.forEach((line, i) => {
    const mask = document.createElement('span');
    mask.className = 'hero-line';
    mask.setAttribute('aria-hidden', 'true');

    const inner = document.createElement('span');
    inner.className = 'hero-line-inner';
    inner.style.setProperty('--line-index', String(i));
    inner.textContent = line;

    mask.appendChild(inner);
    fragment.appendChild(mask);
    lastInner = inner;
  });

  el.appendChild(fragment);

  // Trigger animation on the next frame and clean up class after completion
  requestAnimationFrame(() => {
    el.classList.add('is-animating');
  });

  if (lastInner) {
    lastInner.addEventListener(
      'animationend',
      () => el.classList.remove('is-animating'),
      { once: true }
    );
  }
}
```

### What changed and why

1. **Arabic script shaping preserved:** Removed per-character `<span>` splitting (`[...str]`). Keeping full phrases/lines in single text nodes lets the browser's shaping engine connect Arabic contextual forms, ligatures (`لا`), and diacritics natively—and preserves Latin kerning and ligatures too.
2. **No broken word wraps on resize:** Removed `display: inline-block` per character and `\u00A0` space substitution. Text wraps naturally at browser word boundaries at every viewport width and zoom level.
3. **Descenders and diacritics unclipped:** Added `line-height: 1.25` plus logical `padding-block` / negative `margin-block` inside `.hero-line` so English descenders (`g, j, p, q, y`) and Arabic tall glyphs/vowels clear the `overflow: hidden` mask without altering surrounding spacing.
4. **Screen-reader safe:** `aria-label` on the `<h1>` preserves the complete, unbroken phrase while `aria-hidden="true"` on the visual line wrappers prevents letter-by-letter or choppy announcements.
5. **No-JS, `t=0`, and print safe:** Resting CSS is `opacity: 1; transform: none`. The reveal runs only when `.is-animating` is added progressively, so the headline is never stuck invisible if JS fails, delays, or prints.
6. **Crisp editorial feel & reduced motion:** Replaced the long per-character cascade with a restrained `0.55em` rise + opacity over `0.38s` (`cubic-bezier(0.22, 1, 0.36, 1)`) and an optional `85ms` per-line stagger. Under `prefers-reduced-motion: reduce`, both CSS and JS skip motion entirely and render static, full-contrast text.
