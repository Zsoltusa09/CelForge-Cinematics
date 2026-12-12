# Acting at portrait scale

Start by naming what the character is watching, what they learn and what they do next. Give a close shot one change the audience can read without dialogue. Keep screen direction through the cut. In Departure the traveller looks right, the lamp bearer lifts her eyes toward the train, and the station master faces left before giving the signal. Their expressions are deliberately small.

## Design one person at two scales

Draw a common model for both views. Check hairline, brow angle, bridge, nostril, jaw angle, ear, age marks and the collar opening in silhouette. In the wide view re-ink features on native pixels. In the portrait use a larger drawing, keeping the same proportions and distinctive details. A crop can review the original drawing but cannot reveal new detail. Preserve the direction of warm light across the cut. Let the train or lamp change the reflected light on skin. Keep background highlights away from the gaze.

Draw the skull, jaw, neck, hair and collar on one connected surface. Use the same exposure for all vertex positions and any local repaint. Hold the profile under the blink. Paint small marks in UV space for lids, eyes, brows and lips. Avoid moving a separately drawn head. Check the nose tip relative to the ear, the neck against the lapel, and the whole silhouette at both ends of a hold.

## Direct the eye

1. Decide whether the gaze follows a moving target or switches attention. A change of fixation can be a short move with quiet holds. Smooth pursuit needs a moving target. Avoid an endlessly sliding iris.
2. Place the upper and lower lid curves first. Draw the iris only inside the opening. The upper lid should cover part of it in a relaxed gaze. Tint the sclera, darken the upper margin and let the catchlight vanish behind the lid. In three-quarter views both eyes must agree on one target.
3. At 60 fps try a closure over four frames, a short hold and an eight-frame reopening. This is a starting performance choice. Check the half-lid drawings. A black line on top of a visible pupil fails.
4. Choose one supporting cue, such as a tightening lower lid or a slight release of lip pressure. Give it a different arrival time from the gaze. Avoid a simultaneous brow raise, smile and nod.
5. Review the shot before and after each cut, then isolate the face at 1×. Make a strip of rest, first change, partial closure, closure, reopening and new fixation. Check that the emotion survives without a light sweep.

## Research and rehearsal

- [Facial Action Coding System overview](https://www.paulekman.com/facial-action-coding-system/) describes observable facial actions. Use it as a vocabulary for visible changes. An action alone cannot establish emotion. This example does not implement a FACS solver.
- [Saccades](https://en.wikipedia.org/wiki/Saccade) and [blinking](https://en.wikipedia.org/wiki/Blinking) provide background on rapid fixation shifts, pursuit and variability in eyelid timing. The example uses artist-selected timings.
- [Sherlock Jr.](https://commons.wikimedia.org/wiki/File:Sherlock_Jr._(1924).webm), around 755 seconds in the recorded transfer, shows a brief eye closure before a larger chin drop. See gesture-30. Borrow the sequence of events. A profile lock can omit the chin movement. Review the continuous transfer for timing because the catalog strip skips frames.
- In the same film at 852 seconds the walkers pass through different stance widths and opposing arm phases. See study-852. [Gait](https://www.physio-pedia.com/Gait) describes double support. Mark both planted intervals, move the body across the load and shorten the final step. [Scapulohumeral rhythm](https://www.physio-pedia.com/Scapulohumeral_Rhythm) describes the coupled shoulder motion during elevation. Move the sleeve root with the clavicle. A universal rotation ratio is inappropriate for every reach.
- [SLYNYRD's human walk study](https://www.slynyrd.com/blog/2024/5/24/pixelblog-50-human-walk-cycle) demonstrates adapting filmed mechanics to pixel drawings. Preserve the contact events and change the rhythm to fit the character's load.

## CelForge example

In a checkout open examples/departure.cine. Preview frames 153–155, 243–245, 339–341, 437–439 and 515–517. At frame 267 inspect the lantern bearer's closed eyelid. At 284 inspect her new fixation. The wide take stays available in examples/last-train.cine for checking unseen arm travel. See examples/portraits.py for the model sheets and local paint. A standalone skill install includes the format guide in references/CINEMA.md.
