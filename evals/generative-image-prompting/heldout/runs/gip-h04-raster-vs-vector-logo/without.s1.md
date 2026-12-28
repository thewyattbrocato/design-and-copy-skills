**Have a designer craft the final logo and 16px favicon as flat vector SVG.**

For a B2B payroll product like CedarPay, AI raster generators (FLUX, GPT Image) are the wrong tool for final production marks—for five practical reasons:

### 1. 16×16px legibility demands intentional geometry
At 16px, there are only 256 pixels total to work with. AI image generators produce raster images filled with soft edges, subtle gradients, shading, and micro-details that collapse into an unreadable blur when downscaled. A designer builds a **flat, high-contrast vector mark** with deliberate stroke weights, open negative space, and crisp pixel-grid alignment—and typically creates a dedicated simplified favicon icon rather than shrinking the full logo.

### 2. True vector scalability and clean variants
A payroll brand shows up everywhere: tiny app favicons, dark- and light-mode navbars, PDF paystubs, W-2/1099 exports, invoice headers, mobile app icons, and pitch decks or signage. Native flat SVG gives you:
- **Infinite crispness** at any size with tiny file weights and fast rendering.
- **Exact brand colors** (reproducible in hex, RGB, CMYK, and Pantone) with zero compression artifacts.
- **Reliable functional versions**—one-color black (for printed/faxed tax forms and partner logo walls), reversed white-on-dark, horizontal lockup, and standalone mark—that stay mathematically identical across every surface.

(Auto-tracing an AI PNG into SVG doesn't fix this: auto-tracers produce bloated paths, wobbly curves, stray anchor points, and uneven line weights that still need to be redrawn from scratch.)

### 3. Typographic precision signals trustworthiness
Payroll buyers are trusting you with their employees' paychecks and tax compliance. Even subtle errors in a wordmark—uneven kerning, inconsistent stroke thickness, awkward curves in letters like `C`, `d`, `P`, or `a`, or slightly misaligned baselines—register subconsciously as amateurish. A designer handles optical spacing, geometry, and lockup balance deliberately rather than approximating letters as pixels.

### 4. Clean IP, copyright, and trademark footing
Purely AI-generated imagery generally lacks copyright protection in the U.S. (and several other jurisdictions) and carries a higher risk of accidentally echoing existing marks in the generator's training data. For a B2B SaaS company building equity around its brand name and mark, commissioning human-authored vector work gives you clear copyright assignment and full ownership from day one (paired with a proper trademark clearance search before launch).

### 5. Editable source files that survive rebrands
A designer hands off a clean master file (SVG, EPS/PDF, and source vector files) that your engineering and marketing teams can animate, tint via CSS (`currentColor`), tweak slightly as the product evolves, and hand to external vendors without ever having to regenerate the logo from a prompt and pray it looks consistent.

---

**Bottom line:** If you want to move fast, use FLUX or GPT Image strictly for *early visual moodboarding or rough concept exploration*—never as the final asset or auto-traced production mark. Ship a human-crafted flat vector SVG for both the primary CedarPay logo and a simplified 16px favicon variant.
