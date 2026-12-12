# Motivate the light

Make a light plot with source position, size, tint, distance, occluders and receivers. Render a neutral albedo, then a single key. Check forehead, nose, cheek, chin, collar, hands, prop and contact patch. Mark planes with different surface normals before adding fill. Let a large source create a broad transition and a small source a tight edge. Compare shadow direction to a ray drawn away from the source.

Keep sky fill cooler if the key is warm. Add selective reflected color under a chin, near wet stone or next to fabric. Bounce light loses energy. Preserve the darkest compression at true contact. Use a rim only on edges that face a source. Separate a lamp's emitting core from the falloff on nearby objects. Verify a moving light on the actor, costume, ground and wall at three times. Inspect normal, depth and light passes. Paint missed off-screen shadows manually. Study met-436992, met-437394 and met-437479.

## Whole-frame lighting pass

Divide the frame into upper, middle and lower bands, each with a left, central and right region. At the start, a lighting change and the end, view the full composition, then inspect the bands. Record which planes receive sky, local sources and reflected light. A dark region can be intentional. Check that it reads as a plane facing away from light and retains the edges the viewer needs. Do not brighten all nine regions equally.

- **Ceiling and roof.** Follow perspective. Separate glass, iron ribs, fasteners, gaps and the lip of the roof. Use broad cool sky reflection across the glass, broken by mullions. Give each nearby lamp a smaller warm reflection with diminishing strength across adjacent panes. Paint a narrow highlight along the source-facing bevel and a darker return immediately underneath. Check both upper corners away from the lamps.
- **Signs and lettering.** Locate the real fixture or nearby bounce source. Shape a pool over the face with a falloff toward the far edge. Check the hanging supports, rim, recessed enamel, fasteners and letter contrast. Keep enough dark area around the words. A glowing rectangle can erase the type.
- **Moving sources.** Track doorways, faces, sleeves, ground, wet stone and glass. Check which corners should stay sheltered. Look for blown highlights, misplaced shadows and mismatched parallax. Compare albedo and light-only renders to distinguish weak material design from missing illumination.
- **Delivery.** Add named roof or ceiling, sign and far-edge crops to the review inventory when present. Check the compressed video again. Keep the brightest small accents subordinate to the action and repair flat areas with directed light and material response.

## Character shadows

**Start with the light.** For each person mark the dominant source, the shape blocking it and the surface receiving the shadow. A warm hotel lamp above camera left can throw a long shadow to the right while blue sky still lights the shaded cheek. In overcast light, keep the contact darkening and let the longer shadow become faint. Add a second cast direction only where another source contributes visibly.

### Model the person on the connected mesh

1. **Turn the forms.** Block the lit plane, turning plane and shadow mass on the head, rib cage, sleeves and legs. Assign appropriate surface normals to the painted planes. Let a rounded cheek turn gradually and a folded lapel break sharply. Reserve the darkest values for narrow occlusions. Keep reflected light weaker than the key.
2. **Trace small cast shadows.** Follow the fringe onto the forehead, brow onto the upper lid, nose onto the far cheek, jaw onto the neck and collar onto the coat. Check beard edges, overlapping fingers, cuffs, straps and hems. A raised forearm can interrupt the light across the chest. Draw the shadow on the receiving form, so it travels across the fabric as the arm lifts.
3. **Animate contact.** During a handshake, let the approaching hand dim the opposing palm only as it blocks the key. Close the narrow dark seam between the thumbs and under the curled fingers at pressure. Open gaps to the light as fingers separate. Use the receiving mesh's `accents` for changing local shadows. Supply one stroke list per pose, with empty lists where clear. Preserve the single connected track and check both the wide shot and any close insert.

### Put weight on the ground

- Read the heel and toe from the solved shoe **after** world travel. At heel strike draw a short tight patch under the heel. Spread it along the sole at loading, shorten it to the toe at push-off and remove the contact patch in flight. A lifted shoe can still cast a displaced, softer shadow. During double support check each foot separately. For seats, hands against walls and props use the same contact logic on the correct surface.
- Put translucent `poly` or `oval` strokes on the floor after its texture and before the actors. Use the receiver's depth and camera motion. Pin the patch to the planted world point while the hips advance. Use layer `keys` for translation and successive non-overlapping inclusive `range` intervals for changing shapes. In a scrolling preview, move the planted patch with the floor.
- Project key silhouette points such as head, shoulders, elbows, coat corners and feet away from the source. In a level ground plan with matching units, let L be the lamp's ground position, H its physical height, P the point's ground position and h its height. For H greater than h, the shadow point is `P + (P - L) * h / (H - h)`. A sole at zero height stays fixed. Project the result through the scene perspective. CelForge light height controls shading and needs calibration before use as a physical measurement. For a low lamp whose ray misses the floor, look for a wall or another receiver. Clip at curbs and redraw the projection on each new plane.
- Build the silhouette from joined shadow shapes. Keep its edge tight near contact. Widen the softer transition as the blocker lifts and the light source grows. Use a few stepped, tinted pixel bands. Avoid overlapping translucent strokes that double-darken joints. Preserve pavement texture and cool fill. On wet stone interrupt the blocked lamp's streak while retaining reflections from visible sources.

### Verify with CelForge

CelForge samples nearby depth along the light direction out to 30 native pixels. A single mesh shares one layer depth. Long shadows, off-screen blockers and shadows between parts of that mesh therefore need authored coverage. The light pass shows illumination. Painted shadow colors are most apparent in albedo and beauty. Check for double darkening before adding more paint.

For a small contact study, run `celforge < path/to/references/shadow.jsonl` in a fresh directory. Open heel.png, sole.png and toe.png. The marks isolate floor coverage under a right-facing shoe. In a full shot replace the sample coordinates with actual contacts and add the body projection separately.

Review one compact strip at heel strike, full load, toe-off, airborne swing and the next contact. Include the loop seam and any moving-light crossing. Compare a fixed pavement mark with the planted patch at 1×. Investigate movement greater than one native pixel while the same point bears weight. Use an enlarged beauty crop for uncertain edges, then check depth and normals if the light disagrees. Verify the exported shot again at playback speed.
