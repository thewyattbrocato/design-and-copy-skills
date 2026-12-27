```text
Single continuous unbroken shot. Medium shot, eye level, 50mm lens, crisp focus on her hands and stems; static camera locked on a tripod, stationary frame while only her hands and stems move. Inside a quiet, empty flower shop, a lone florist stands at a weathered zinc workbench under low overcast window light from the left with soft shadows. Palette: sage eucalyptus, zinc gray, charcoal, warm oak, pale cream. [0–3s] She gathers a small eucalyptus bunch with relaxed hands. [3–7s] Holding steel shears steadily, she makes two clean angled cuts across the stems, pausing briefly as clippings settle. [7–10s] She sets the shears down gently beside the trimmed bunch. Quiet room tone, two soft snips, light leaf rustle only.
```

**Settings** (set outside the prompt; assumed mode: text-to-video, no start frame):
- `duration`: `10s` (if camera drift still shows up, test `5s–6s` as your next single-variable change)
- `resolution`: `1080p` (or your tool's max; upscale separately for 4K/8K rather than writing `8k` in prose)
- `aspect_ratio` / `frame_rate` / `seed`: set in tool parameters

### Diagnosis

**What already works:** One clear subject, a single concrete starting location, and a calm, tactile subject action (trimming eucalyptus stems).

**Issues, worst-first:**
1. **Mid-clip cut to the glass refrigerator:** `"Then she walks over to the refrigerator and grabs a bunch of roses"` packs two sequential events and two targets into one prompt, which pushes the model to insert a cut to reach the second location. Writing `"don't cut"` without a positive single-take anchor compounds the problem. **Fix:** Keep the shot solely on trimming at the zinc workbench and open with `Single continuous unbroken shot`.
2. **Slow upward camera tilt:** The prompt omits any positive camera-lock wording and writes `"don't tilt the camera"`. Video models default to drifting over a 10-second take and often ignore negations or read the word `tilt` itself as a movement cue. **Fix:** Drop `tilt` completely and state stillness positively (`static camera locked on a tripod, stationary frame while only her hands and stems move`).
3. **Unscripted 10-second timeline:** `"cutting eucalyptus stems"` is open-ended, leaving excess unguided time where the model invents filler movement or camera wander. **Fix:** Pace the workbench action with bracketed timestamps (`[0–3s]`, `[3–7s]`, `[7–10s]`), a countable step (`two clean angled cuts`), and a short pause.
4. **Negative phrasing (`no weird hands`, `no extra shoppers`):** Many models ignore `no ...` lists or treat negated nouns as cues to generate them. **Fix:** Rewrite into observable positive states (`quiet, empty flower shop`, `a lone florist`, `relaxed hands`, `crisp focus on her hands and stems`).
5. **Tag soup and vague mood (`Moody cinematic lighting`, `8k`, `photorealistic`):** Quality buzzwords and mood slogans give no physical direction for light, materials, or resolution. **Fix:** Move resolution into tool settings and describe light direction/quality plus five palette anchors.

**Notes:**
- Add the `"Moss & Briar"` name or logo in post-production rather than asking the video model to render crisp text in prose; if you still want the roses-and-refrigerator moment, generate it as a separate second shot (and pair `Single continuous unbroken shot` with `no scene cuts` only if your specific model still cuts on the rewritten prompt).
- Drop the final audio sentence if your tool outputs silent video only; if you already have a start still of the workbench, switch to image-to-video and strip the static setting, lighting, and palette lines.
