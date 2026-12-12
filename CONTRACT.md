# Editing and storage

All coordinates are integer canvas pixels. Origin is upper left, Y increases downward, line endpoints are inclusive, and rectangles use x, y, width, height with an exclusive far edge. Drawing clips to the canvas, cel and active selection. Zero-width fills are empty. Paint index 0 to erase. Bresenham lines and midpoint ellipses use integer arithmetic. Polygon filling intersects nonhorizontal edges at pixel-center Y, includes the top and excludes the bottom, sorts crossings, and fills pairs from the left inclusive to the right exclusive at pixel-center X. Flood fill uses an iterative four-connected span stack.

## Document and palette

Version 1 uses 1–512 pixels per axis, up to 128 frames, 64 layers and a document-wide palette of up to 256 RGBA8 entries. Index 0 is transparent black. PNG import normalizes fully transparent input to 0, retains exact visible RGBA8 entries in scan order, and reduces 16-bit input to 8 bits. More than 255 distinct visible colors require explicit `quantize:true`. The chosen deterministic quantizer retains the first 255 visible colors and maps overflow to minimum squared RGBA distance, ties to lowest index. `palette_order` takes the old indices in their desired new order; 0 stays first. Cel bytes, named color roles and stamp symbols follow their original colors. A pattern or copied stamp uses base36 indices 0–35. A dot skips a pixel. Every row must have the same nonzero width.

Compositing walks visible layers in display order, using straight RGBA channels in encoded byte space. For source alpha S and layer opacity O, effective alpha A = floor((S×O+127)/255). Skip A=0. Let B = destination alpha × (255−A), T = 255×A+B. Output alpha is floor((T+127)/255). Each output channel is floor((source channel × 255 × A + destination channel × B + floor(T/2))/T). All intermediates are integers. The initial canvas is transparent black.

The JSON project envelope contains version, revision, state, a changes log and idempotent receipts. Each frame and layer has a stable string ID; cel placement IDs and edit-group IDs are monotonic integers. Display order is stored separately in arrays. Each placement has a canvas offset and an indexed row-major payload. Identical pixel payloads are deduplicated when saving. Optional `group` retains independent editing identity on reload. V1 files without this field use the payload ID as their group. Unsupported major versions are rejected. Opening a supported file preserves IDs, pivots, integer coordinates and timeline order.

## Transactions

A new document starts at revision 0 with frame `f1` and layer `base`. Choose dimensions and RGBA palette in `edit.create`, or import a PNG with `{"import":"sprite.png","id":"sprite"}`. One structured batch or multiline script compiles to typed Rust operations, runs on a private state snapshot, and publishes only after validation. Drawing operations support signed coordinates in −8192…8192. Limits include 2,048 operations per request, 4,096 expanded frame operations, 4 million logical cel pixels and a 32 MB project-file cap. A bad operation reports its zero-based index. Resource validation also runs at commit.

```json
{"doc":"d1","base":7,"key":"satchel-3","target":{"layer":"satchel","frame":"f3"},"ops":[["line",12,14,15,14,"brass"],["pixel",15,15,"brass"]],"observe":{"mode":"crop","rect":[10,12,8,6]}}
```

The receipt includes revision, changed frames, final-pixel dirty bounds and per-frame rectangles. See `tests/protocol.py` for this exact revision-7 transaction and no-op retry. A keyed retry checks the entire request, including observation options, against the saved request. Key reuse with a different payload is rejected. Cached observed PNGs retain the pixels from the committed revision. The history stack retains 32 batch snapshots sharing immutable buffers within a session. A new edit clears redo. Undo and redo publish new revisions. `inspect.since` returns the intervening receipts.

Use `{"open":"asset.cel","autosave":true}` for concurrent clients. Each edit obtains the file lock during publication and verifies the last observed disk revision. A stale writer receives an error and retains its prior session state. Default sessions stage edits in memory until explicit save, which also checks for conflicts. Saves write and sync a unique temporary sibling, then replace the project. Open/save in the editor participates in the same disk revision check.

## Painting and animation

`rect`, `ellipse`, `polygon` fill. `box`, `oval`, `outline` draw boundaries. A rectangular `select` applies for the batch. An optional `mask` of 1/dot rows starts at the selection origin. `copy name x y w h` captures the selected cel. `define` accepts indexed rows. `stamp` places once; `repeat name x y count dx dy` repeats. `offset` sets placement; `translate` moves it. Flip works across the canvas, rotate is clockwise about the source's top-left bounding square with clipping, and integer scale samples from the top-left origin.

A command string can contain, for example:

```text
range f1 f3
define button ["11","11"]
repeat button 8 9 2 4 0
```

The inclusive range applies to existing frames. Pixel transforms visit each explicitly linked group once per operation within the range. Independent duplicates fork on write. `detach` before local repaint of a linked group. `duration` uses 1–65535 ms, `pivot` stores a per-frame integer point, and `tag` stores inclusive first/last IDs and direction. Loop wraps, once holds the last frame, and ping-pong traverses interior frames in reverse without duplicating endpoints. A one-frame clip always displays the same frame. Playback seeks by cumulative exposure and elapsed monotonic time.

## Observations and exports

Choose none, full, crop, sheet, sampled or auto. Auto crops to the receipt's changed-pixel bounds and otherwise uses a full view. Request a full view explicitly at a silhouette checkpoint. Full and crop support integer scale, RGB background and frame selection. A pose sheet has native pixels and associated frame IDs/durations. A sampled strip distributes observations over a complete duration including the seam. Text-only occupancy has no aesthetic grade. A matching client, handle, revision and identical encoded pixels/parameters permit suppression; `repeat:true` requests redelivery.

MCP puts PNG bytes in a typed image block alongside a short text receipt. CLI delivers a file path; pass `path` to choose it. Export takes a `prefix` and writes the first-frame PNG, full-source APNG, horizontally packed trimmed PNG sheet and JSON. Empty frames occupy one transparent texel. Rectangles, offsets, source sizes, pivots, frame exposures, tags and direction permit exact reconstruction. APNG uses full frames, source blend, no disposal and ms/1000 delay, with one play for one-shot and zero for looping. Ping-pong APNG expands the playback sequence; the editable atlas keeps one entry per authored frame. Optional `floor` path and signed `stride` produce a travelling-floor proof. The project is saved separately.

## Production tools in 0.2.0

CLI JSON lines and MCP accept the same verbs. `inspect` with `help` set to `studio`, `presets` or `brush` returns the short syntax. For script form use one command per line, with no spaces inside a JSON argument. Use structured ops for free text. Colors can be indices or palette names.

| Operation | Behavior |
|---|---|
| `at frame layer` | Switch to an existing target inside the batch, resetting selection and mask. Excludes range mode. |
| `timeline count fps` | From a single starting pose, create up to 128 independent frames. Round cumulative milliseconds, supporting 1–120 fps. |
| `note name text` | Save up to 512 bytes of project memory per key. Notes are part of the shared file. |
| `clip name [ops]` | Save up to 128 reusable commands without nesting or target switches. Use structured JSON. |
| `use name` or `bake name` | Execute a stored recipe on the current target. Rolls back with the enclosing batch. |
| `anchor name x y` or `pose name x y` | Key a canvas point at the current frame. Keys interpolate linearly over elapsed exposure and hold outside the keyed interval. |
| `preset name action x y dx dy` | Replace a track with a scaled gesture. Try breath, walk, run, jump, turn, sit, stand, reach, hug, wave, blink, talk or react. Each describes a single moving landmark. |
| `follow name` | Set each cel offset to the point displacement from the first pose. Start with zero offsets. |
| `limb a b radius color` | Join two tracks with a taper. Draw joints, hands, shading and overlaps separately. |
| `bone a b length` | Flag length errors greater than 1 px. Each start name has one comparison. |
| `contact name floorY speed` | Test explicitly keyed consecutive plants against horizontal speed in px/s. Gaps release the foot. |
| `wind acceleration`, `gust startMs endMs peak` | Signed horizontal forcing with additive half-sine gusts. Time arguments range from 0 to 8192 ms. |
| `obstacle x y w h` | Register a rectangle that stops a chain. |
| `chain name length radius stiffness damping color` | Draw a hanging tapered lock from a keyed root, using a lateral spring at 120 Hz. Positive wind blows right. Try 74 and 14 for stiffness and damping. |
| `particles kind x y count speed lifetimeMs seed color` | Seeded burst, rain, snow, leaves, dust, smoke, fire, magic or water. Burst is finite. Other emitters cycle. |
| `glow name radius from to` | Remap one index within a moving circle around a track, across the target layer. |
| `reset weather`, `reset rig`, `reset clips` | Clear the specified controls without erasing baked pixels. Clear clips before reordering palette indices. |

Follow, limb, chain, glow and particles operate across the whole timeline immediately. Use a fresh independent layer, clear selections and set the environmental controls and all keys first. Undo or clear the generated art before repeating a bake. Changing a control alone leaves baked artwork intact. A preset describes one path, so check poses by eye. Full-body inverse kinematics, cloth meshes, vertical forces, automatic occlusion, relighting of arbitrary images and sliding collisions are outside this model.

### Drawing

- `curve x y controlX controlY endX endY color` draws a connected quadratic curve. `taper x y endX endY radius color` narrows toward its endpoint.
- `cluster x y radius seed color` groups nine small ellipses. `texture from percent seed color` remaps a seeded fraction of the chosen index.
- `variant newStamp sourceStamp x|y` mirrors a stamp. `scatter stamp x y w h count seed` samples up to 4096 origins with replacement. Keep clearance for the stamp footprint.
- `rimlight dx dy color` colors a foreground edge with empty space toward that offset. `shade dx dy color` tests the opposite direction. `shadow dx dy color` draws shifted ink into empty pixels on the same cel. `light x y radius from to` remaps a circular area.
- Drawing tools respect the selection and mask. Pixel buffers are bounded by the original document limits. Split large productions into shots.

### Observation and storage

Use `{"tool":"inspect","summary":true}` for project notes and available names. Set `diagnostics:true` for up to 32 suspected problems and skipped checks. Set `metrics:true` for session counters since opening or creating a project. Bytes count normalized tool JSON and PNG payloads, excluding transport wrappers. Metrics omit their own query. Model usage is unknown to the engine. With `compact:true`, long frame lists become counts and receipts omit verbose bounds by frame, targets and verb lists. Use `since` for detailed changes.

View modes `review`, `motion`, `difference` and `lighting` produce a native sheet of up to 2–12 poses. Endpoints are retained, then temporal coverage, pixel change and warning severity guide selection. Motion shows magenta anchor dots. Difference shows changes from the immediately preceding authored frame and marks removals pink. Lighting shows greyscale. The sheet includes at most four warnings in the metadata. Flash, hold, loop and clipping warnings are heuristic. Clipping checks offset cels, not paint already lost at a canvas edge. A fresh client should use a fresh client ID. Matching handles may suppress identical bytes across revisions. Repeat forces delivery. Optional `speed` in px/s on floor export takes precedence over legacy stride.

Projects with studio metadata save as version 2. Version 1 opens with empty notes and tracks. Use this build to reopen v2 files. Existing downstream game formats contain baked artwork only. Keep a project before baking if you need to change the source pose.
