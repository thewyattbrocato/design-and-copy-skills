No. Adding `aria-label` to a `<canvas>` only names the box. Screen readers cannot read pins, addresses, hours, or hover tips drawn inside it, and many users cannot drag, pinch, or hover.

Provide instead:
- **A semantic HTML list or table** with each depot’s name, address, hours, accepted materials, and directions link, plus a skip link before the map. For roughly five or fewer depots, skip the map altogether.
- **Accessible controls:** visible pan and zoom buttons (24×24 px minimum), native `<button>` markers for visible pins only, click and keyboard popovers with Escape focus return, and polite live-region count updates.

Live keyboard and screen-reader testing is still required; markup alone does not prove accessibility.
