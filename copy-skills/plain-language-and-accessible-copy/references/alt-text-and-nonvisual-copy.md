# Alt text and non-visual copy

Load this reference when writing or auditing `alt` attributes for mixed visual sets, describing charts or diagrams, or fixing links, headings, and visual-only cues for screen readers.

## Alt-text decision table

Decide the image's function on *this* page before writing a word:

| Visual role | Rule | Example pattern |
| --- | --- | --- |
| **Informative photo or illustration** | State what the image adds to the surrounding text, front-loaded and concise. Skip `"Image of"` / `"Photo of"`. | `alt="Technician testing a water meter valve on a basement pipe"` |
| **Purely decorative graphic** (divider line, background texture, ornamental flourish) | Always use empty `alt=""` so assistive tech skips it silently. | `alt=""` |
| **Icon next to identical visible text** (for example a magnifying glass inside a `"Search"` button or a calendar beside `"Events"`) | Use empty `alt=""` on the icon so screen readers do not announce `"Search icon Search"`. | `<img src="icon.svg" alt=""> Events` |
| **Icon-only control** (no visible text label) | Name the action and target, not what the picture looks like. | `alt="Download user manual PDF"` (not `"Down arrow icon"`) |
| **Linked brand logo** (usually top-left header link to `/`) | Name the brand and destination. | `alt="Northstar Library home"` |
| **Image containing text** (banner, sign, badge) | Prefer real HTML text. When text stays inside an image, repeat the exact words verbatim in `alt`. | `alt="Closed Monday, May 26 for repairs"` |
| **Combined image + text teaser card** | Wrap image and heading inside one `<a>` link and set `alt=""` on the image so screen readers do not announce the same link twice. | `<a href="/hours"><img src="door.jpg" alt="">Clinic hours</a>` |
| **CSS background image** | Strictly decorative only—CSS backgrounds cannot carry `alt` text. Never put meaningful data, icons, or text inside a CSS background alone. | Decorative pattern only; put informative graphics in `<img>` |
| **Chart, graph, or data diagram** | Short `alt` giving chart type + main takeaway, plus adjacent text or table with the exact supplied data points. Do not rely on `longdesc` (obsolete and unsupported across modern browsers). | `alt="Line chart: monthly library loans rose from 1,200 in March to 1,650 in June"` + short data note below |

## Auditing existing alt text

- **Strip noise first:** Flag decorative graphics and redundant icons that carry verbose `alt` text and change them to `alt=""`.
- **Keep what already works:** If an informative photo already has accurate, concise, context-relevant `alt` text, say to keep it as written instead of rewording it for style.
- **Reject keyword stuffing:** Never pack search keywords or unverified marketing claims into `alt` attributes; alt text serves people who cannot see the image.

## Links, headings, language, and emoji

- **Standalone link text:** Screen-reader users often jump through a list of links without reading surrounding sentences. Replace `"Click here"`, `"Read more"`, and `"Learn more"` with the destination or action, front-loading the key word (`"Clinic walk-in hours"`, `"County eligibility rules"`).
- **Name non-HTML destinations inline:** When a link opens a file or separate format, append the type (and size when supplied) inside the link text: `"Grant checklist (PDF, 240 KB)"`.
- **Do not rely on `title` attributes:** Many touch, keyboard, and screen-reader setups ignore `title` tooltips, and repeating the `alt` or link text inside `title` causes double announcements. Put necessary context in visible text instead.
- **Logical heading order:** Keep one clear `<h1>` for the page topic, followed by `<h2>` for major sections and `<h3>` for subsections — no skipped levels (such as jumping from `<h1>` to `<h4>`). Name headings by the reader's task or question (`"Walk-in hours"`, `"What to bring"`) rather than generic labels (`"Information"`, `"Details"`).
- **No sensory-only instructions:** Never instruct users solely by color, size, or screen position (`"items in red are required"`, `"click the green square on the left"`). Pair or replace visual cues with explicit text labels (`"Fields marked (required) must be completed"`).
- **Inline language changes:** When a phrase switches languages inside a document, mark it with a `lang` attribute (for example `<span lang="es">buenos días</span>`) so assistive speech switches pronunciation rules.
- **Emoji hygiene:** Never use ASCII emoticons (screen readers speak punctuation literally). Skip emoji in formal, urgent, or public-service notices; when emoji fit the voice, place them at the end of a line rather than mid-sentence or replacing a word, avoid long compound emoji with verbose spoken names, and verify visibility in both light and dark modes.

## Captions, subtitles, and audio description

When auditing or planning accessible video/audio copy, distinguish the three tracks clearly:

- **Captions** (for viewers who cannot hear audio): include all speech, speaker labels, and meaningful non-speech cues (music, alarms, tone or manner of delivery).
- **Subtitles** (for viewers who can hear audio but need translation): translate spoken dialogue only.
- **Audio description** (for viewers who cannot see visuals): narrate essential visual actions, on-screen text, or expressions during natural pauses (or extend pauses / weave them into the main script).

Avoid unrequested autoplay audio/video and rapid flashing content; provide plain user controls to pause or stop.
