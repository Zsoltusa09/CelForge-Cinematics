---
name: celforge-cinematics
description: Direct, paint, animate, relight and review realistic cinematic pixel art in CelForge Cinematics. Use for richly detailed characters, expressive acting, atmospheric environments and film shots with visible authored pixels.
---

# Direct the shot

Use only CelForge for artwork, animation, simulation and rendering. Never use ImageGen, an external generative image or video system, or another rasterizer for artwork. A script may generate CelForge commands, verify exports or mux finished frames. Keep the editable source and report the tools actually used. Use the Rust CLI or MCP and read references/commands.md before authoring a shot. Inspect help cinema for the installed interface.

## One character, one mesh, one animation

For animated people use one connected CelForge mesh per person with one full-body pose track. This takes precedence over separate rig, layer and drawing suggestions elsewhere. Read the connected mesh section of CINEMA.md. Paint the face, neck, collar and torso together. Weld the sleeve roots to actual shared chest edges and the trousers to the hip edges. Keep hair, costume and grip changes on the same timeline. Never move a portrait, limb or costume as an independent layer. A stack of flattened poses is insufficient.

Default to quiet acting. Name the smallest action the viewer must understand. Keep the character still until there is a reason to move. A light signal may need only a few pixels of weight shift. Avoid compulsory anticipation, fist clenching, head bobs, repeated glances, large leans and decorative follow-through. A neutral free hand may stay relaxed. Judge motion at delivery scale before adding emphasis.

Use inspect to count characters and mesh tracks. Check the mesh pass and the actual lit shot around every change in direction. Look for slipping roots, a gap under the jaw, shoulder seams, collapsed elbows, texture stretching, or foot drift. Inspect quiet intervals as well. If a gesture feels theatrical, halve its displacement and remove unnecessary beats first.

## Route a motion study

For walk, run, idle or jump, read [the motion guide](references/gait.md) and request one action with `inspect motion_ref`. Add one timing or IK study only for a specific problem. Look at the actual local strip, record the relationship and its test, then check support in world space at the authored speed. Use the connected mesh binding for the shot. Use indexed cels for small rehearsal and repair tests. Never present a tutorial cue as something you watched.

## Rehearse before drawing

Read references/performance.md for human animation. Find a continuous action study, note its contact, counterweight and release, and build a rough whole-body sequence first. When a movement is rejected, replace the choreography and compare the old and new silhouettes at the same times. A higher frame count, a new sleeve texture or merging pieces into one layer does not repair the performance.

## Close facial acting

Read references/close-acting.md and references/faces.md for portrait shots. Plan the eyeline and cut first. Reuse the character model at higher detail. Let an iris shift, a lid closing over it and one small supporting facial change tell the story. Paint these cues on the same connected mesh using pose accents. Verify partial blinks and the return to the wide shot. Preserve any requested profile lock. In Departure the wide faces only blink. The three portrait inserts allow gaze, lid, brow and lip changes while keeping the head facing fixed.

## Draw the performance frame by frame

Default to full-figure animation for people. Give each character a single exposure sheet. On each new drawing decide the entire silhouette, line of balance, facing, overlaps, expression and cloth response together. Keep the shot camera, light and weather on their own clocks. A 60 fps delivery can hold a character drawing across multiple frames. Use short exposures during fast actions, an extra drawing where a hand meets a prop, and a longer hold for a decision. Choose timing from the action.

**Reject the cutout look.** Never use a translated or rotated head, a hinged sleeve or a sliding torso as the finished performance. Rigs are construction guides. Draw the intervening poses. A turn must reveal or hide a plane, such as a far eye, cheek, jaw, ear, collar edge or the underside of a cuff. Redesign the outline of each changing form. Draw the opposite shoulder and supporting side reacting. A prop, fingers, its occlusion and cast shadow must agree on every exposed drawing.

Read references/full-figure.md. Before polishing, compare the whole body through the start, hardest transition and recovery. Hide the active hand and check if the weight change still reads. Inspect a frame on either side of every head turn and contact. If a body part could be replaced by one rigid sticker throughout the gesture, return to the breakdown drawing. Baking independent tracks into one file is insufficient.

## Light the whole composition

Read references/lighting.md. Map the upper edge, ceiling, corners, signs, structural supports, action and foreground to motivated light sources. Record one intended light response and one shadow for each visible region. Inspect an unscaled full shot and a separate strip of the top third at the darkest and brightest cues. The scene cannot pass on a character crop alone. Keep shadow where appropriate. Look for purposeful variation across and within planes, legible signs and light that belongs to the architecture.

## Require realistic shadows for every character

Read [the shadow workflow](references/lighting.md#character-shadows) before posing. Give every visible person, including extras, believable form shadows, tight contact shadows and cast shadows wherever the light and receiving surfaces call for them. Trace the key from source to blocker to surface. Shade the face, neck, clothing and hands on the connected mesh. Anchor ground shadows to the actual heel and toe of each supporting foot. A single oval following the hips fails this check.

Animate shadows with the pose, light and camera. Check the lit frame at contact, passing, release and the strongest light change. Repair sliding feet, light leaking through a grip, shadows painted across empty space and highlights that survive under a blocker. A wet reflection cannot substitute for a shadow.

## When the user says movement looks fake

**Separate the action from the mechanics.** If the request is about how a gesture moves, lock the action, its purpose, camera, costume, duration and surrounding events. Identify the first bad transition within it. Changing the story, adding a new action, increasing FPS or moving the prop farther does not repair that transition. Use the same gesture at the same time for the comparison.

Watch the shoulder and collar while covering the hand. Then follow elbow, cuff and fingers one at a time. Look for an immobile clavicle, two straight tubes meeting at a disc, a wrist rotating ahead of the forearm, identical parallel fingers, a sleeve highlight rotating into shadow, or a head sliding without turning. Record the visible cause and redraw that region through the transition. See references/anatomy.md and the matching pose examples in examples/last_train.py when working in the source checkout.

Rehearse the grip path against its target. Choose the elbow side in depth. Check that the elbow can lead, follow through or settle without flipping. Shape the sleeve around the deltoid, inner crease, back of elbow, taper and cuff. Keep the outside contour connected across the bend. Make finger spacing, knuckle heights and thumb opposition respond to the task. Repaint the shoulder seam and collar as the arm rises. Keep light consistent in the scene.

For realism, define each person's skull, eye aperture, nose bridge, cheek plane, jaw and age in the same lighting. Check that distinct profiles survive without hair or costume. Compare the pitch of head, shoulder line and pelvis over time. Remove repeated marks and texture that obscure those planes. Supply a synchronized close-up comparison of the actual requested movement in addition to the complete film.

## Prove the performance reads from the audience seat

For a motion revision, open the exact video the user received. Preserve it as the baseline. Compare the same moments at the same size, time and camera framing. Identify which poses, actions or transitions look unchanged. Frame count, pixel differences, altered wind and clean joint diagnostics cannot establish a visible improvement in acting.

Before polishing, describe the starting silhouette, the change in intention and the ending silhouette of each lead. Mark where their weight goes, what crosses the body outline, what stays planted and how the prop responds. Choose actions that suit the requested story. Where the story is locked, improve the staging and mechanics of the requested action without adding unrelated business.

Make a small side-by-side strip at the intended viewing scale, including the opening seconds, peak action, difficult in-betweens and recovery. Hide surface detail and check whether someone can name the action from the figures alone. If a promised change disappears in the full shot, fix the line of action, negative space around a limb, timing or staging. Do this before adding more detail. Preserve natural quiet moments.

Decode the final delivery itself. Compare it with the prior delivery at normal speed and inspect consecutive frames around contact. Provide a uniquely named revision and a synchronized comparison with the old take on the left. Say which moments changed and disclose any playback checks you could not perform. For a subtle revision, be honest about its scale.

## Direct a living performance

Use 60 fps as the default output clock for a new cinematic shot. Keep the requested cadence and running time. Read references/handcrafted-realism.md, anatomy.md and acting.md before posing people. Study a real sequence with a similar action. Record what moves first, where weight transfers, when contact changes and what takes longest to settle. Do a silent acting pass before spending time on surface polish.

**Block the whole person before animating a hand.** Draw the load path from the floor through pelvis, ribs, clavicle, shoulder blade, elbow, forearm, wrist and fingers. Give each character a support leg, gaze target, task and individual reaction time. Map the prop and the body in the same coordinates. Preserve limb lengths in depth. Redraw how forms overlap as joints turn. Solve the fast middle of a gesture and its return as carefully as the extremes.

At each contact, draw approach, finger preparation, pressure, hold, release and recovery. Let weight affect the other side of the body. Preserve anatomical volume through the full action. Avoid interchangeable fists, pinned shoulders, disconnected sleeves, shrinking forearms and duplicated head tracks. Rehearse the movement without costume detail. Watch the silhouette, then restore and redraw folds, occlusion, skin planes and moving shadows.

Plan paths in seconds, then choose key poses, breakdowns and holds on the exposure sheet. Snap connected landmarks together at rasterization. Keep identical pixels where the pose genuinely holds. Never use frame duplication, optical flow or extra noise to disguise missing acting. Compare natural speed and quarter speed. Review every transition in the important action windows using references/review_motion.py as documented in review.md. Preserve the editable performance and record any checks you could not make.

## Give every part its own drawing time

Before drawing, inventory the visible cast, props, structures, terrain, weather and light effects. Break crowded areas into named groups and identify the closest member of each. Budget construction, detail, motion, and a second look for **each** item. Give characters the largest share. Reserve a repair pass before export. If the shot will take several sessions, save the editable shot and list unfinished items. Never silently simplify the last assets to meet an estimate.

For each character work through these passes separately, returning to the whole frame between them.

- **Identity and weight.** Draw the skull, neck, shoulder tilt, rib cage, pelvis, supporting leg and sole contact. Design the nose, jaw, posture and silhouette so two actors remain distinguishable without color. Check the center of mass over the support and where a carried load pulls the shoulder.
- **Acting and likeness.** Inspect the face at 1× and integer zoom. Shape brow, upper lid, near and far eye, cheek plane, mouth corners, ear and jaw under the actual light. Set pupils to a specific target. Redraw expression changes, including compression around the eyes. Protect these clusters through turns and blinks.
- **Hair and beard.** Place roots, part, temples, sideburns and beard attachment. Draw overlapping locks with distinct lit planes, shadow gaps and a few tapered tips. Anchor roots, lag tips behind the skull, vary drag by length and settle after wind. Check collars, eyes and cheek occlusion through the motion.
- **Hands and costume.** Trace shoulder to elbow to wrist. Draw the palm, opposing thumb, finger groups around the actual object, pressure at contact and the correct overlap. Redraw release and recovery. Fit seams, folds, cuffs, fasteners, wear, hems and footwear to the pose. Compare relaxed cloth with tension at the joint. Carry asymmetries between frames.
- **Light and integration.** Inspect under the darkest and brightest lighting. Check brow and chin shadows, reflected light on skin, hair shine, cloth weave direction, metal glints, cast shadows and wet reflections. Let soft edges and lower contrast describe depth. Inspect a background actor and prop at the same zoom as the lead.

For every set piece draw its construction, joins, material, history of use and contact with its surroundings. Vary repeated objects deliberately. Ask what holds each part up, what overlaps it and how it responds to the shot. Remove decoration that obscures a gesture or creates crawling noise. If a necessary detail cannot fit, increase the drawing resolution or give it a closer shot.

Use references/review.md and its review_assets.py helper to track actual crops. Check every actor's face, hands, costume and feet at rest, action and settle. Add separate regions when the whole figure hides a defect. Examine consecutive frames around fast changes. Reopen corrected pixels before marking a view verified. A rendered crop alone is unfinished work.

## Establish a finish target

Write one sentence naming the emotion, view, time of day, primary light source, depth order, palette and focal action. Read the relevant guides below before committing the composition. Look up one to three genuinely useful studies for each unfamiliar decision. View their pixels and record IDs with the specific relationship you will borrow. Invent the designs. Respect supplied likenesses.

Start portraits at 256², facial close-ups at 384², full figures at 192–384 pixels tall, medium shots at 640×360 and wide shots at 960×540 or 1280×720. Respect requested output size. Check the smallest meaningful expression or grip at native scale. Reframe when necessary. Keep hand-shaped pixel clusters visible.

## Work asset by asset

1. Storyboard the entry, emotional turn, contact and ending. Establish horizon, camera path, screen direction, light direction, floor plane, shot length and exposures.
2. Maintain a short ledger for every actor, prop, surface and environmental action. For each track construction, lighting, movement, integration and final check. Reserve time for hands, trims, wet edges, contact shadows, secondary actors and background structures before starting the hero. Finish every item.
3. Build model sheets for important actors, including front, three-quarter, profile, expression, hands, costume landmarks and palette. Record left/right asymmetry. Plan the paths of light and wind over the whole scene.
4. Block silhouettes and extremes. View a real native PNG. Resolve tangencies, weight, gaze and negative space. Finish a representative master frame including the hardest actor, a secondary actor and the far environment before propagating it.
5. Sculpt connected light and shadow planes. Give each visible material a distinctive edge and highlight shape. Break repeated motifs by construction, wear and use. Remove placeholder geometry, stair-step accidents, stray dots and texture noise. Spend the hardest contrast where attention belongs.
6. Review a full render, a focal crop and a weak peripheral crop. Compare them to the intended realism. Identify the weakest shape, value and motion decision. Correct concrete defects and inspect again before expanding the shot.
7. Animate from the body outward. Redraw occlusions, turning faces, foreshortened limbs and changing grips. Check expressions, breathing, delayed hair and cloth, coherent weather, shadow response and moving reflections.
8. Inspect the beginning, extremes, contact frames and ending. Play at intended speed. Resolve the ledger, reopen exports and verify dimensions, alpha, frame count, duration and continuity. Report unresolved quality and playback limitations honestly.

## Read by decision

- People and acting — references/anatomy.md, faces.md, skin.md, acting.md
- Secondary movement — references/hair.md, clothing.md, physics.md
- Light and world — references/lighting.md, materials.md, environments.md, effects.md
- Camera and finish — references/cinematography.md, pixels.md, review.md

Reuse one session, revision receipts, common assets, stable layers and focused crops. Cache approved decisions in the ledger. Save tokens on transmission. Preserve visual inspection, meaningful detail, secondary performances and final repairs. Never infer aesthetic quality from diagnostics alone.
