No. An `aria-label` only names the box; it exposes nothing inside it. Because a `<canvas>` is just pixels, screen readers cannot read depot details, keyboard users cannot select pins, and users with low vision, color blindness, or motor limits struggle with small markers and drag or pinch gestures.

Provide the same information and actions in standard HTML:
- A searchable, filterable list of depots with addresses, hours, accepted materials, and directions links.
- Clear labels, visible keyboard focus, and button alternatives to dragging or pinching.
- Strong contrast, readable text, and markers distinguishable without color.
- Real button markers, or `aria-hidden="true"` on a non-focusable canvas once the list matches every feature.
