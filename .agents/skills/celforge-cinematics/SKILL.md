---
name: celforge-cinematics
description: Make detailed cinematic pixel art, animated films, character performances and lit environments with CelForge Cinematics. Use for new scenes, walks, portraits, interactions, relighting, animation repair and export. Includes working film generators, an offline Linux renderer in the release ZIP and visual examples.
---

# CelForge Cinematics • studio edition 1

Use CelForge for all artwork, animation, lighting and rendering. Never use ImageGen, an external image or video generator, or another rasterizer for artwork. Scripts may author CelForge commands, inspect output and mux sound or video. Honor the user's brief. Assume this is a fresh chat with no previous art direction.

## Start with actual pixels

For a new film, choose **one** example by the hardest problem. Set `S` to the absolute directory containing this SKILL.md. Run one of these commands from a writable project directory with a fresh work name.

```sh
python3 "$S/scripts/studio.py" start city work
python3 "$S/scripts/studio.py" start rail work
```

- **City** for walking, two-person interaction, clothes, rain and light. Open `work/reference/00084-beauty.png` and `00123-beauty.png`. Look at the separation of faces, thumb overlap, lit cuffs, architecture and pavement.
- **Rail** for portraits, acting, props and deep sets. Open `work/reference/00184-beauty.png` and `00400-beauty.png`. Study the eyelid over the eye, beard against the jaw, shoulder seams, reflected light and the far end of the platform.

For a revision open the user's original first and preserve it. For a still or a narrow fix, use the matching PNG under `references/frames/` without regenerating the films. If setup fails, read [start.md](references/start.md). Never substitute a primitive animation or claim unseen pixels were checked.

**These films set the level of finish.** Use their construction techniques. Design the requested cast, setting, composition and choreography anew unless the user asks for an existing scene. A reskin of the example or the 32-pixel courier test is an unacceptable substitute for a new cinematic shot. Keep the approved reference separate. See [the practical design notes](references/start.md#what-to-reuse) for which functions to adapt.

## Build one convincing frame first

1. Write one line with the intention, scale, camera, light direction and focal action. Plan the cast, supporting assets, far architecture, foreground, light, weather and sound. Reserve a drawing and correction pass for every visible asset. Work through them one at a time. Never spend the last part of the budget on automatic export while leaving a character unfinished.
2. Start near 960×540 for a wide scene. Give a lead roughly 200–380 native pixels of height when the shot allows. Reframe for subtle eye or hand acting. Respect requested scale and timing. Upscaling adds no facial detail.
3. Draw the hardest frame with the most demanding overlap. For each lead shape skull, eye socket, nose, jaw, neck, hair masses and tapered edges, garment seams, compression folds, hands and footwear. Show distinct silhouettes and material responses. Give buildings thickness, joints, supports, varied windows and depth. Check roof, signs, corners and distant actors at the same care level as the centre.
4. Motivate every highlight. **Realistic shadows are required for people and scenery.** Trace light, blocker and receiver. Shade brow, cheek, jaw, collar, sleeve and overlapping fingers. Pin contact shadows to each supporting heel or toe. Animate the projected silhouette across receivers. Wet reflections are additional. See [lighting](references/lighting.md#character-shadows).
5. Render one actual native frame, a face or hand crop and the weakest peripheral area. Compare them to the opened example. If the person reads as a symbol, a sleeve is a tube, or a wall is just repeated rectangles, redraw that area now. Check the repair in pixels before propagating it.

## Animate the whole person

One connected mesh and one whole-body pose track per person. Weld neck, shoulders and hips. Root the face in the same surface. Do not slide, rotate or independently bob finished body-part pictures. Block the weight transfer and support first. Use an actual movement strip from the catalog. Draw extremes, breakdowns, holds, overlap changes and recovery. Let clothing, hair and loose objects settle in response to their physical cause. Keep acting restrained. Preserve a locked profile. Use local mesh accents for eyelids, finger pressure, folds and moving shadows.

At a handshake, work backward from one shared contact point. Open fingers before contact, align opposing thumbs, compress, move the joined hands together, then separate and settle. Inspect the moment **before** contact as carefully as the grip. At a walk, follow each planted foot relative to a fixed ground mark through the seam. Use [gait](references/gait.md) for locomotion and [performance](references/performance.md) for acting. For faces use [close acting](references/close-acting.md). Open only the relevant guide.

## Review and deliver

Change the copied `work/shot.py` or author your own generator defining `s`. For example, replace these frame numbers with the actual beats of the new shot.

```sh
python3 "$S/scripts/studio.py" proof work/shot.py work/pass1 --frames 0 98 105 109 123 166 200
python3 "$S/scripts/studio.py" proof work/pass1/scene.cine work/detail --frames 105 106 107 --crop 290 215 210 145
```

Open the results. Compare silhouettes, joint continuity, grounding, gaze, grip, lighting and release at delivery size. Check neighboring frames at the weakest transition. Fix its cause and rerender into a new take. Preserve accepted details. Prefer a few targeted PNGs over a wall of metadata. Reuse an approved take for review. A passing test or matching file digest cannot judge art.

Export the accepted scene with `proof work/pass2/scene.cine work/final --movie` using the same helper. Use the actual accepted path. Reopen the export, check duration, cuts, contacts and ending. Supply the editable scene, maker and requested media. Disclose unverified playback, visual issues and tools used. For revisions compare old and new at identical times.

For additional help use [commands](references/commands.md), [asset review](references/review.md), or [detailed direction and fixes](references/direction.md). Keep studies, full scripts and long guides outside the routine context until a specific decision needs them.
