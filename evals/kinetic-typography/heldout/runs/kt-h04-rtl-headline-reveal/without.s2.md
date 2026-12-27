### What was broken in the original

- **Arabic script shaping:** Wrapping individual characters in `inline-block` breaks cursive joining, `لا` ligatures, and diacritics (forcing isolated letter forms). Switching to **word-level** reveals preserves native shaping in Arabic and kerning/ligatures in English.
- **Broken wrapping on resize:** Replacing spaces with `\u00A0` prevents line breaks altogether (causing overflow), while splitting into characters breaks words mid-word. Keeping real space text nodes between `inline-block` word masks lets lines reflow naturally at any width.
- **Clipped ascenders/descenders & flat reveal:** `overflow: hidden` on `.hero-title` lets lower lines slide visibly over upper lines, while a tight per-word mask clips English descenders (`g, p, y`) and Arabic dots/tashkeel. Giving each word its own padded `overflow: clip` mask makes multi-line reveals crisp without clipping glyphs.
- **Accessibility & no-JS:** Splitting text into spans causes screen readers (especially VoiceOver) to pause between nodes, and hiding text in CSS breaks no-JS rendering.
- **Reduced motion & missing keyframes:** `@keyframes rise` was undefined, `ease-out` feels soft, and `prefers-reduced-motion` was ignored.

---

### Polished Implementation

#### HTML (readable with no JS; works for both LTR and RTL)
```html
<!-- English -->
<h1 class="hero-title" lang="en" dir="ltr">
  Design systems that scale with clarity
</h1>

<!-- Arabic -->
<h1 class="hero-title" lang="ar" dir="rtl">
  أنظمة تصميم تنمو بوضوح ودقة
</h1>
```

#### CSS
```css
.hero-title {
  /* Never hide or clip the heading itself so no-JS and multi-line layouts stay intact */
  text-wrap: balance;
}

.hero-title .word-mask {
  display: inline-block;
  /* Extra vertical room prevents clipping English descenders and Arabic dots/diacritics */
  padding-block: 0.2em;
  margin-block: -0.2em;
  overflow: hidden;
  overflow: clip;
  vertical-align: bottom;
}

.hero-title .word {
  display: inline-block;
  animation: hero-rise 0.65s cubic-bezier(0.22, 1, 0.36, 1) var(--delay, 0s) both;
  will-change: transform, opacity;
}

@keyframes hero-rise {
  from {
    /* Clears both the word height and the 0.2em mask padding */
    transform: translateY(calc(100% + 0.25em));
    opacity: 0;
  }
  40% {
    opacity: 1;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce) {
  .hero-title .word {
    animation: none;
    will-change: auto;
  }
}
```

#### JavaScript
```js
function animateTitle(el, str) {
  const text = (str ?? el.textContent).trim().replace(/\s+/g, ' ');
  if (!text) return;

  // Honor reduced motion: skip DOM splitting completely
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    if (str != null) el.textContent = text;
    return;
  }

  const tokens = text.split(/(\s+)/);
  const wordCount = tokens.filter((t) => t.trim().length > 0).length;

  // Cap total stagger (~380ms) so longer headlines stay crisp
  const step = Math.min(0.065, 0.38 / Math.max(wordCount, 1));

  // Keep a single unbroken heading for screen readers during the animation
  el.setAttribute('aria-label', text);

  const visual = document.createElement('span');
  visual.setAttribute('aria-hidden', 'true');

  let wordIndex = 0;
  let lastWord = null;

  for (const token of tokens) {
    if (!token) continue;

    if (/^\s+$/.test(token)) {
      // Collapsible space text node so lines wrap cleanly on resize
      visual.appendChild(document.createTextNode(' '));
      continue;
    }

    const mask = document.createElement('span');
    mask.className = 'word-mask';

    const word = document.createElement('span');
    word.className = 'word';
    word.textContent = token;
    word.style.setProperty('--delay', `${(wordIndex * step).toFixed(3)}s`);

    mask.appendChild(word);
    visual.appendChild(mask);

    lastWord = word;
    wordIndex += 1;
  }

  el.replaceChildren(visual);

  // Restore native plain text once the reveal finishes (clean selection, translation, and DOM)
  lastWord?.addEventListener(
    'animationend',
    () => {
      el.textContent = text;
      el.removeAttribute('aria-label');
    },
    { once: true }
  );
}
```

### Key details
- **Natural RTL flow:** Because words stay in DOM order, `dir="rtl"` automatically staggers Arabic headlines right-to-left and English headlines left-to-right.
- **Editorial feel:** `cubic-bezier(0.22, 1, 0.36, 1)` gives a fast exit from the mask and a long, clean settle; reaching `opacity: 1` at `40%` keeps the ink solid as it lands rather than fading in mid-air.
- **Safe failure mode:** `opacity: 0` and `translateY(...)` live only inside `@keyframes` (`animation-fill-mode: both`), so if animations are disabled or fail to run, text is never stuck invisible.
- **Edge case (mixed-script headlines):** If an Arabic headline contains a multi-word English phrase (e.g., a two-word product name), wrapping that phrase in a single token or `<bdi dir="ltr">` prevents the two English words from reversing order during the animation.
