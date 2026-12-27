# Story bible and fixed camera plates

Use this reference when locking recurring visual elements across multiple clips or across separate generation sessions.

## Why verbatim anchors matter

Every generation call starts blank. A shorthand note like "same courier as shot 1" or "matching ceramic glaze" drops identity, texture and color cues because the model never saw the earlier prompt or output. Store one canonical text block per recurring element and copy it unchanged into every shot that contains it.

## Anchor block templates (starting lengths: 25 to 40 words each)

Keep each block concrete, observable and free of vague style adjectives:

- **Subject / cast:** age band, build, hair shape and color, skin/facial features, one distinctive stable trait. Add wardrobe separately when outfits change across scenes.
  - *Example:* `Courier: early 30s, medium build, short dark wavy hair tucked behind ears, olive skin, narrow tortoiseshell glasses; wearing a faded charcoal canvas vest over a white ribbed crewneck, cuffed raw indigo jeans, worn leather crossbody satchel on the right hip.`
- **Recurring prop:** material, finish, shape, approximate relative scale, dominant color (hex if supplied) and any persistent wear or label placement.
  - *Example:* `Parcel cylinder: matte sage-green cardboard mailing tube (#6D7F6E), roughly forearm length, crimped brushed-tin end caps, single blank kraft shipping band wrapped around the midpoint.`
- **Palette lock:** 3 to 5 named anchors tied to objects or surfaces, never floating color lists.
  - *Example:* `Palette: muted concrete grey (#8D9094) floor and walls, matte sage (#6D7F6E) tube, faded charcoal (#36383B) vest, warm tungsten amber (#D99A52) work-lamp accents.`
- **Location / architectural anchor:** fixed spatial relationships (left, right, foreground, rear wall), surface materials, major immovable fixtures, window positions and light source direction + color temperature.
  - *Example:* `Workshop corner: concrete floor, corrugated metal rear wall with pegboard on the right, rolling steel cart centered, high frosted skylight directly above-left casting cool diffuse daylight across the bench from screen left to right.`
- **Anti-drift style lock:** consistent lens/film feel, surface realism (matte vs. glossy, subtle grain, natural shadows) and what remains stable—applied identically to every shot plate.

## Fixed architectural camera plates

When three or more shots share one room, or when clips are generated across multiple days:

1. **List required angles once.** For example: Plate A (master wide establishing straight-on), Plate B (45-degree left counter angle), Plate C (tight top-down surface angle).
2. **Build hub-and-spoke from one master plate.** Generate and approve the single master wide empty plate first—no people or moving props—so room geometry, window height, grout/tile pattern, door swings and fixed fixtures lock cleanly. Derive secondary angles (Plates B, C and reverses) directly from that approved master plate as a visual reference rather than generating every angle independently from text alone.
3. **Verify spatial agreement before adding action.** Place Plates A, B and C side by side. Confirm the same fixture stays on the same wall, light falls from the same side and color temperature matches across all plates. Reject and regenerate any plate that swaps a sink, window or doorway—fixing a bad room plate is cheaper than re-rolling six video clips.
4. **Add subject/prop composites or start stills on top of approved plates.** Lock exact target aspect ratio (vertical, widescreen or square) on every still before animating so video models never invent cropped edges.

## Cross-session verification checklist

When returning on a later day to generate additional clips:

- Open the master plate sheet and verbatim bible before writing prompts.
- Compare one test frame from the new session directly against the earlier approved frames for:
  - light direction and shadow softness,
  - color temperature (warm vs. cool white balance),
  - wall/counter/fixture geometry and relative scale,
  - subject hair, face shape, wardrobe details and fasteners,
  - prop material, color and label orientation.
- Do not change an anchor block mid-series unless an intentional story change occurs; record the change as a dated version note so earlier and later clips stay distinguishable.

## Handling missing facts honestly

When the brief omits dimensions, addresses, appliance makes, brand names or exact hex values:

- Write visible placeholders (`[tile color]`, `[window wall]`, `[brand hex]`) rather than guessing plausible brands or measurements.
- Label any assumed staging choice in one line (for example: `Assumed default: camera sits opposite the window wall so daylight enters consistently from screen left.`).
- Keep object-to-object relationships clear even without measurements (`stove directly left of sink, open shelf above the rear wall`) so geometry stays repeatable.
