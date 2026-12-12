# Sign off the shot

Record shot, frame, region, observed defect, repair and verification. Inspect the whole at native scale, then the most important face and hand, a difficult overlap, a peripheral prop and the far environment. Temporarily judge depth, normal, light and albedo separately. Check an early, mid and late image of each light or camera move.

Scrub consecutive frames across contacts. Check planted feet, hair roots, costume landmarks, moving shadows, texture stability and screen direction. Unreachable arms and empty layers are warnings. A clean warning list cannot certify visual quality. Replay at intended timing and reopen the delivery. Record the review method and any skipped checks. Preserve the last accepted version before risky edits.

## Keep evidence for every asset

Create a JSON inventory before rendering. Use one stable lowercase name per region. Choose zero-based frames around the actual performance and a fixed [left, top, width, height] in canvas pixels that covers its travel. Split regions if the camera moves too far. An actor needs at least three distinct frames or every frame in a shorter shot.

```json
{
  "conductor": {"actor": true, "rect": [611,187,172,297], "frames": [12,186,258], "focus": "Do the fingertips reach the cap and does the elbow stay connected?"},
  "clock": {"rect": [0,0,363,212], "frames": [166], "focus": "Do the hands, sign and trim remain legible?"}
}
```

From the repository root, with Python 3 and the release CLI built, run

```sh
review=.agents/skills/celforge-cinematics/references/review_assets.py
python3 "$review" examples/last-train.cine examples/last-train.review.json review-out --cli target/release/celforge
```

Use a dedicated output folder per shot. Open each named PNG. In review-out/ledger.json record an observation specific to those pixels and a decision to keep or change something. Leave verified false until the repair has been rendered and inspected or the existing drawing has been visually accepted. Repeat the command with --check after edits. Changed PNG bytes or review questions reopen the corresponding entries. Removed regions leave the ledger. Archive prior reviews before shrinking scope. A nonzero exit indicates pending work or a tool error. The helper checks review records, not the truth of a judgment, coverage of the inventory, or the motion between samples.

## Review continuous motion

Use Python 3, Pillow and FFmpeg. Supply a fresh CelForge PNG sequence named 00000.png onward. For example from the source checkout after exporting train.apng with sequence enabled, run

```sh
python3 .agents/skills/celforge-cinematics/references/review_motion.py examples/last-train.motion.json train.frames motion-out --fps 60 \
  --window arrival,0,200,0,200,350,312 --window lamp,135,605,308,204,238,310 --window signal,350,719,516,156,288,330
```

Each window is name, inclusive first and last frame, left, top, width and height. Inspect consecutive PNG sheets in reading order. Black trailing cells are unused. Compare 1×, 2× and 4× duration MP4s. The SVG paths show shoulder, elbow, wrist and fingertip in yellow, cyan, orange and white. Open warnings.json and inspect each warning beside the preceding and following exposures. Enter concrete anatomy, performance, physics and finish observations in motion.json. Set verified true after inspection and repeat with --check. Reuse the same arguments and order.

Tracks are a JSON object mapping actor names to one record per frame. Use fixed world coordinates relative to a stable origin for shoulder, elbow, wrist, tip and torso pairs. Supply opening from 0 to 1. Optional upper_depth and depth are the signed out-of-plane distances of the upper arm and forearm respectively. Measure both relative to their parent joint. The checker flags rapid elbow reversals after removing shoulder translation, and wrist bends over 60 degrees in projection when a fingertip is visible. Inspect these in depth before changing a drawing. Mark foot and planted for stance intervals and contact for a target fingertip location. Compare the projected drawing even when the authored landmarks pass. These heuristics cannot infer joints or hidden geometry from pixels. Brightness changes, camera steps and real fast motion can trip the flash detector. Report reviewed exceptions. Always recheck the full scene.

For timed drawings, use the optional integer `drawing` field as the zero-based frame where the visible pose starts. Compare its guide landmarks to the screen through the hold. The mesh shot records a guide at every frame, including holds. Its contour sheets show the stored pose keys. A flash candidate requires two successive changes and a return toward the earlier image. A sustained change can still be a bad transition. Inspect the first drawing on either side of every face turn and grip change.

When a profile is locked, supply a constant profile identifier and head anchor. The checker warns on identifier changes or drift over one pixel relative to the torso. These are authored landmarks. Inspect the actual face and neck as well. Optional pelvis and foot pairs appear in magenta and lime on the trajectory overlay. The overlay uses the exposed drawing's guide.

For uncompressed scene JSON containing mesh layers or legacy layers named `actor • drawing N`, run

```sh
python3 .agents/skills/celforge-cinematics/references/review_contours.py examples/last-train.cine contours --cli target/release/celforge
```

This renders each actor through CelForge without the camera move or simulated attachments. It flags changes in silhouette area using the pixel difference in fixed world space above 24% of the previous opaque area. Fast translation can trigger a warning. A rigid torso may pass. Read the centered sheets in rows of six. Use the original bounding boxes in contours.json to evaluate travel.
