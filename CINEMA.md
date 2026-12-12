# Cinematic shots v3

The four stdio tools accept an independent cinematic session with `cinema:true`. A CLI line without a tool selects edit. For MCP send the fields as arguments to the named tool. Query `{"tool":"inspect","help":"cinema"}`. Use a separate process per active shot. Legacy .cel documents use the original commands without cinema, described in CONTRACT.md.

## Authoring

Create with `{"cinema":true,"create":{"version":3,"w":640,"h":360,"frames":96,"fps":24,"ambient":[0.5,0.5,0.5]}}`. A shot stores retained drawing instructions once across its entire exposure. Save readable JSON to .cine, or gzip to .cinez. Loading recognizes both. The layout is the create object plus rev. Unknown fields in shot objects fail validation. Maximum 16 MiB encoded and decoded, 4096 per side, 14,400 frames at 1–120 fps. CELFORGE_MEMORY_MIB controls the estimated frame workspace budget, default 768 MiB. It excludes process overhead, history and documents.

Translation tracks are lists of [frame,x,y] in strictly increasing time. Linear interpolation with held endpoints, frame zero first. Insert breakdown keys for easing. An empty track evaluates to the origin. Positive X is right and positive Y down.

| Field | Data |
|---|---|
| layers | Up to 2048 uniquely named objects in back-to-front paint order. Each has name, z from 0 distant to 1 near, optional keys for translation, optional inclusive range [first,last], and paint. Camera displacement is scaled by z. |
| paint | List of [verb,color,coordinates,surface]. Omit surface for default matte. rect and oval use [x,y,width,height], line uses inclusive endpoints, poly uses a flat list of x,y pairs filled even-odd. Coordinates within ±8192. |
| palette | Array of RRGGBB or RRGGBBAA strings without #. Stroke colors accept direct hex or @0, @1, etc. |
| surfaces | Up to 255 entries [normalX,normalY,roughness,specular,emission]. IDs start at 1. X²+Y² ≤ 1. Z faces the viewer. Roughness 0–1, specular 0–4, emission 0–100. |
| camera | Translation track in native pixels. Final placements snap to nearest integer. |
| ambient, fog | Three linear RGB intensities each. Fog is added in proportion to squared distance from the foreground. |
| lights | Up to 32 objects with kind, keys, height, radius and rgb. point, area and spot track a position. sun tracks an XY direction with height as its Z component. For spot provide aim [dx,dy]. Positive radius and height. RGB energy 0–100. |
| limbs | Up to 128 objects with root and goal tracks, lengths [upper,lower], bend sign, radius and colors cloth and hand. A two-segment IK guide connects the endpoints. Repair unreachable goals flagged by inspect. |
| wind | Horizontal and vertical acceleration keys, pixels per second squared. Gravity adds 580 downward. |
| chains | Up to 256 pinned strands with root track, length, width, drag from 0–1 (velocity retained), color, optional ribbon boolean for constant-width fabric and collisions [[x,y,radius],...]. Eight constrained segments, six relaxation iterations at 120 Hz. Limbs and chains draw above painted layers. |
| rain, water | Streak count and first reflection row. Zero disables each. A reflected sample is skipped for high foreground depth. |

The CPU rasterizer uses sparse 32×32 tiles and resolves a full G-buffer per frame. Translucent paint composites in encoded bytes. The dominant surface supplies the normal and depth. Lighting decodes RGB with power 2.2, applies diffuse, approximate Blinn highlights, sampled screen-space shadows, a one-pixel contact darkening term and emission, then encodes through a 4096-entry ramp. Area lights soften the shadow factor. These approximations miss off-screen occluders and indirect transport. Paint art-directed bounce into the scene.

## Session example

Run these lines from the checkout through target/release/celforge.

```jsonl
{"cinema":true,"open":"examples/last-train.cine"}
{"tool":"inspect","cinema":true}
{"cinema":true,"base":0,"patch":{"wind":[[0,-50,0],[90,-430,-50],[180,-120,0]]}}
{"tool":"view","cinema":true,"frame":95,"pass":"physics","rect":[230,225,250,208],"path":"wind.png"}
{"cinema":true,"base":1,"history":"undo"}
{"cinema":true,"save":"alternate.cinez"}
```

Patch replaces supplied top-level fields. The special key layer replaces one whole layer by name or appends a new one. Use layers to reorder or remove. Keep the current base revision for patch, undo and redo. An edit commits only after validation. The session keeps eight undo snapshots. Saving locks a sibling file, checks disk revision and renames a synced temporary sibling. Save-as needs a fresh path. V3 edits do not use legacy idempotency keys or autosave.

View passes include beauty, normal, depth, light, physics and albedo. Crops use [left,top,width,height]. MCP sends typed PNG and CLI writes a path. Inspect lists layers, timing, empty layers and reach warnings. The display is a visual aid. It cannot certify anatomy or acting. Export with a fresh path and optional sequence boolean. The APNG plays once. The sibling .frames folder contains full RGBA PNGs with five-digit indices.

## Timing revision

Rain displacement and reflection cadence now use elapsed time with 24 fps as the reference. Existing shots retain the v3 schema. Non-24 fps projects can look different under weather. Frame ranges are inclusive. The renderer checks the paint work limit against the highest simultaneous exposure. The existing 2,048-layer and 16 MiB limits still apply across the shot.

## Connected character meshes

A layer can specify `mesh`. Use the current binary for this optional extension. Ordinary v3 shots remain readable. The layer's paint draws a texture in atlas pixels. The layer may have neither a nonempty keys list nor a range. The mesh contains

- `size` as [width,height] up to 512 per side.
- `triangles` in back-to-front order. Each entry is [[i,j,k],[[u0,v0],[u1,v1],[u2,v2]]]. Indices are zero based. Adjacent faces must share whole indexed edges to form one connected surface. UVs are integer texture boundaries. A seam in the atlas can reuse the same geometric edge.
- `poses` as ordered [frame,[[x,y],...],blink] rows starting at frame zero. Every row specifies all vertices in world coordinates with the same ordering. Use 3–4096 vertices and at most 8192 triangles. Linear interpolation holds the last pose. Camera offset precedes pixel snapping. The renderer samples at pixel centres with nearest texels and skips edge-on faces.
- Optional `eyelids` strokes on the same atlas while the current pose's blink flag is true.

Use inspect to list mesh names, triangles and pose counts. To view actual connectivity after opening the example send `{"tool":"view","cinema":true,"frame":565,"pass":"mesh","path":"wire.png"}`. Patch the entire named layer for edits. This is a projected 2D surface with authored overlap order and per-texel materials. It does not simulate a volumetric skeleton.

## Portrait details and shot changes

An optional mesh field `accents` contains one stroke list per pose, or an empty array. Each list redraws small atlas details for that pose after the base paint and eyelids. It holds until the next pose. Provide the full local drawing for each exposure. The vertex positions continue to interpolate. The shot budget includes the most expensive simultaneous redraw.

An optional shot field `inserts` is an ordered array of objects with name, start (zero-based frame) and shot (an embedded cinematic project without further inserts). Use the same frame rate as the master. Each shot must fit its inclusive start and exclusive end within the master, without overlap. Each dimension must scale up by the same positive integer. All render passes use the insert at its local time. At the end CelForge resumes the master at the current time. Inspect returns [name,start,length] for each insert. Patch inserts as a complete array. Light and camera edits to the master affect only the wide take. Earlier builds cannot load this extension.
