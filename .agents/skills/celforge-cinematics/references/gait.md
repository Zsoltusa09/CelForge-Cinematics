# Grounded character motion

Choose one action and one measurable question. Query `{"tool":"inspect","motion_ref":"walk"}` with the action tag. Use `alternate:true` for the second walk or run lesson, or one of `timing` and `ik` for a difficult detail. [The supplied index](CelForge-Motion-References.json) holds links and chapter cues only. Keep videos online. Its original “not bundled” field describes the supplied index. [Local license, timing and checksums](motion/index.json) cover the two downloaded strips.

| Action | Look at one study | Apply and verify |
|---|---|---|
| Walk | CelForge study-852, Sherlock Jr. The long step closes under a quiet trunk before the legs open in the opposite order. | Track hips separately from the supporting shoe. Horizontal travel belongs to the root. Check the floor mark through the seam. |
| Run | [Pixel Frog run](motion/Run.png). In frames 2–3 the split widens under a compact mask. | Start from the push, draw flight with daylight under both soles, then compress on landing. Check the recovering heel and opposed bent arms on both sides. |
| Idle | [Pixel Frog idle](motion/Idle.png). The crest moves with the face. The feet also change slightly. | Borrow the upper movement only. Hold rest, inhale, reach a modest peak and release. Delay a strap by a pose. Check fixed soles and use selective value shifts for movement under one pixel. |
| Jump | [Original contact sheet](motion/jump.png). The legs tuck beneath the satchel at the apex. | Read anticipation, extension, ascent, apex, descent, first contact, compression and recovery with travel hidden first. Apply height once in preview or in the game. |

## Block at native scale

Hide the bag, hair detail and shading. Mark root, pelvis, chest, head, both hands, knees and soles. Read the contact side before painting any texture. Start here for a right-facing walk. Exchange the leg roles while keeping the same coat closures and bag side.

| Frame | Body and legs | Check |
|---|---|---|
| 1 | Left heel ahead, right toe trailing | Right arm leads, split readable |
| 2 | Compress on bent left leg | Pelvis drops, right foot releases |
| 3 | Right knee passes left | Right toe clears floor |
| 4 | Rise on left forefoot | Right shoe reaches |
| 5 | Right heel ahead, left toe trailing | Left arm leads |
| 6 | Compress over right | Left foot releases |
| 7 | Left knee passes right | Keep near and far distinct |
| 8 | Rise on right forefoot | Lead into 1 without repeating it |

For the controlled rehearsal use eight 100 ms exposures at 20 px/s. Over 800 ms the root travels 16 px and a planted shoe moves back 2 px per exposure. Use a fixed sole landmark for this test. For a rolling heel split support at the anchor change and measure each anchor separately. Recheck reach after changing stride, speed or cadence. Never infer speed from frame count alone.

## Rehearse in indexed cels

Run `celforge < path/to/references/motion/walk.jsonl` in an empty directory. Open support.png and ground.apng. Open runner.cel in cel-editor to play or paint. Each layer holds redrawn native clusters sampled from one solve. The built-in study uses courier palette slots 1–12 in the example. Customize other characters with the mesh workflow below.

- `["biped","walk",{}]` sets the guide. Other actions are run, idle and jump. A flat document can store a guide and explicit `["joint","knee",17,24]` on a targeted frame. Unplaced joints are estimates. Check `inspect motion:"pose",ms:250` and the residuals in near leg, far leg, near arm, far arm order.
- Request `inspect motion:"rig"` only for full edits. Supply changed fields as options on a fresh template. Copy the full keys array for custom timing. Each pose has hip drop, arm angle in degrees, near x/y, far x/y, bag drop and preview lift. Stance flags are near then far. Use ease, linear or hold. Push and extend release halfway into their last exposure. Root is the pivot. Pelvis, chest and head offsets accumulate. Shoulder is chest-relative and bag is pelvis-relative. Legs and arms take paired lengths, signed pole and radial reach limits. Use speed in px/s, stride and cadence multipliers, lean in pixels and a bounce multiplier.
- `["bake_motion"]` starts on a blank document. For later fixes target f3 and issue joint plus bake together. Save before manual cleanup. Conflicting edits to generated layers block regeneration. Put final retouches on a new layer. Undo and redo operate on the complete batch.
- `inspect motion:"check"` reports frame, milliseconds, phase, N/F support, maximum solver and rendered shoe drift in pixels, and review flags. Compare the first contact to every supported exposure, including wrap. An optional speed overrides only the check. Manual paint can change the lowest visible row of a shoe. Inspect any flag before changing an intentional hold or occlusion.
- Start with a compact receipt. Use view modes silhouette, onion with frame, crop with rect and integer scale, or sampled with count 17 to include the seam. For export set floor to an APNG path and period to a floor spacing dividing the loop displacement. Use trajectory true for a separate jump preview. Review at speed, then slow, then isolate the weakest transition. Change one cause. After two failed repairs, revisit the pose or playback assumptions.

## Bind the final cinematic performance

Use one connected rest mesh per person. Keep a copy of the rest shot. In the source checkout run `python3 examples/boardwalk.py /tmp/new-shot` for the complete example. A revisioned cinema edit accepts `patch.gait` alone. Set layer, action, options, origin in shot pixels, scale and vertices. Give each existing vertex one pair such as `["hand",[0.5,0]]` in mesh order. The offset uses guide pixels. Joint names are root, pelvis, chest, head, bag, elbow, hand, knee and sole. Prefix paired joints with far_ for the other side. Optional `orient` maps a joint to its parent, e.g. `{"hand":"elbow"}`. Use this for cuffs so they retain width through horizontal swings. Choose travel for world translation and trajectory for jump height only when the shot owns it.

The bind writes one whole-body pose per shot frame and preserves the atlas and indexed connections. The edit refuses existing animation or pose accents. Undo to return to the bind pose before changing the recipe. Check the mesh overlay and beauty crop together. Keep the face attached through the collar, inspect the sleeve thickness at reversals, check for a floating strap and compare the soles to a floor mark. A clean contact report on a rehearsal cannot certify the final lit mesh.
