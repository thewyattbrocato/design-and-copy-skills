**Transition Prompt**

```text
Static, locked-off camera, 5-second continuous shot. Starting from the closed lacquered chestnut music box on the pale linen dresser in cool twilight, the hinged wooden lid slowly and smoothly swings open on its own along its rear hinge axis, rotating cleanly as a single rigid piece to about 60 degrees. No hand or shadow of a hand appears. As the lid lifts past the rim, a soft warm amber glow gradually brightens from inside the box, gently spilling across the inner edges and illuminating the tiny resting porcelain songbird, which remains completely still. The box base, the pale linen dresser, the surrounding cool twilight lighting, and the small brass winding key resting beside the box stay completely motionless and unchanged in their exact positions and shapes throughout. Subtle realistic surface reflections slide naturally across the chestnut lacquer as the lid tilts. No camera movement, no warping, no extra objects, no flicker.
```

**If the middle starts morphing**

1. **Lower the motion budget:** If your tool allows it, lower the motion/dynamics slider or drop the clip to 3–4 seconds—5 seconds gives the model extra slack to bend wood or drift.
2. **Pin the problem parts with negatives:** Add explicit negative constraints naming whatever melts (e.g., *no warping lid, no moving or reshaping key, no animated bird, no shifting shadows, no hands, no camera drift*).
3. **Add a 30° midpoint frame:** If the interior still smears as the lid clears the rim, generate or edit one approved halfway still (lid ~30° open, faint amber spill) and chain two shorter transitions (`0° → 30°`, then `30° → 60°`).
