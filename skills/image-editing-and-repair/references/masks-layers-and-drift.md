# Masks, layers, and drift prevention

Load this reference when sizing inpaint masks, diagnosing seam halos or vignette/shadow mismatches, choosing between RGBA layers and clean-master branching, or escalating past failed retries.

## Mask geometry and seam control

A mask balances two competing risks: **under-masking** strands old shadows or silhouette fringes outside the edit, while **over-masking** exposes adjacent faces, labels, and textures to unrequested drift.

- **Cover the physical footprint:** For object removals or swaps, expand the mask past the object's silhouette to capture its cast shadow, contact ambient occlusion, and surface reflections (especially on glass, polished stone, or glossy packaging). Leaving the old shadow or reflection behind is the clearest giveaway of a rushed removal.
- **Stay tight on surface swaps:** For color or material swaps that preserve silhouette, hug the contour closely so adjacent skin, stitching, hair, or background edges stay locked.
- **Place mask edges on calm texture:** Avoid landing a mask boundary directly on high-contrast seams (tile grout, brick mortar, sharp horizon lines, typography edges) where small color or alignment shifts create obvious steps or bright halos.
- **Match feathering to optical edge sharpness:** Keep feathering narrow (a few pixels as a starting point) on crisp studio edges, and widen feathering across hair, fur, smoke, or soft bokeh.
- **Watch studio gradient/vignette doubling and banding in outpainting:** Masking flush at the old edge creates a dark band or double vignette. Feather slightly *into* the outer pixels of the original edge so the light gradient continues monotonically across the seam, keep the original untouched high-res center composited over the expanded canvas so center pixels are never resampled, and work in 16-bit (adding fine matched sensor grain across the seam) if smooth sweeps show 8-bit banding.

## Choosing between clean-master branching and RGBA layers

Passing a whole image back through sequential generative turns compounds VAE/diffusion softening, shifts contrast and color balance, and erodes fine geometry (eyes, small typography, woven texture, straight edges). Match the structural strategy to the edit:

1. **Consolidated single pass (1–2 independent local edits):** Group non-overlapping region edits into one clean pass on the untouched original master.
2. **Clean-master branching (multiple static localized edits):** Keep the untouched source image as the root master. Generate local repairs independently from that master and composite only the edited masked regions (with feathered alpha) back onto the clean master so untouched areas never take a second generative round-trip. Prefer this over full layer splitting when objects stay stationary, to avoid needless cutout edge artifacts.
3. **RGBA layer decomposition (move, scale, swap backdrop, or resolve tangled edges):** Decompose foreground subjects, props, cast shadows, and backdrop onto independent transparent layers whenever you must reposition/resize an element, swap a background behind hair or translucent glass, or adjust lighting/color on one object without touching adjacent layers. Keep cast shadows on a separate Multiply/opacity layer rather than baked into the object cutout, defringe/decontaminate background color spill along semi-transparent edges, and match lens blur and grain when re-compositing.
4. **Two-stage global-then-local sequence (geometry or lighting change + local edits):** When the job includes both a global change (aspect-ratio outpainting or backdrop relighting) and local object/detail repairs, complete and verify the global base plate *first*. Lock that approved base plate as the new clean master, then branch all local masked edits from it.

## Bounded repair loop and escalation

Do not run open-ended retries with the same mask and ever-longer prompt adjectives:

1. **Cap retries per target:** Set a starting limit of 2 to 3 targeted attempts per step.
2. **Run a full-frame locality audit after every pass:** Compare the result side-by-side against the locked base plate at 100% detail:
   - *Target & seam zone:* Check grain continuity, perspective lines, shadow direction/softness, catchlights/glare consistency, and edge halos. For subtle outpaint or backdrop seams, temporarily check with a **Difference blend** over the original center (confirming black/zero shift in locked zones) and a temporary steep contrast or +1 to +2 stop exposure boost to catch hidden seam banding.
   - *Locked zone:* Verify eyes, fingers, printed logos/text, stitching, and straight background edges remain pixel-faithful.
3. **Escalate technique when 2–3 passes fail:**
   - *Residual shadow, reflection, or bright edge halo* → enlarge mask over full shadow/reflection footprint, move boundary off high-contrast grout/lines, and match feathering.
   - *Warped adjacent details or pose drift* → tighten mask, switch to clean-master compositing or RGBA layer isolation, or add structural guidance (edge/depth/pose lock).
   - *Garbled small digits, text, or curved packaging logos* → stop generative retries; either crop tightly around the target for higher effective pixel density (with a rough visual guide and low denoise) before compositing back, or remove the old glyphs to a clean blank plate and composite real perspective/curvature-warped typography or vector artwork with preserved shading/specular highlights and matched grain.
