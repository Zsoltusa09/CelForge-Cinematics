# Motion upgrade verification

Built in CelForge Cinematics 0.3.0 on Linux x86-64. The original drawing and six-pose cycle come from tests/fixtures/courier.cel. The first six frames last 95, 85, 110, 95, 85 and 110 ms. The pivot stays at (16,29). The original floor convention advances three pixels per pose. That gives 18 pixels in 580 ms or about 31.0345 px/s on average. This is a reconstructed playback speed. No external game integration was available.

Both sides of compare-1.apng use the same elapsed-time floor at that speed. The drawing on the left is unchanged. The right uses 75, 70, 75 and 70 ms twice, with 1.125× stride. Compare-3 uses three times the exposure duration. The preview retains the union of both sets of exposure boundaries. The optional MP4 samples them at 60 fps. Use APNG for exact timing.

The sheet reconstructed exactly. At native scale the old forward shoe starts at x=21, passes x=18 and x=14, then becomes the trailing shoe at x=8. From frames 3 to 4 and again 6 to 1 that shoe moves 6 px in 110 ms while the time-based floor moves 3.41. The same arm gesture repeats on both steps. The first repair separated the swing shoe from the stance leg in frames 3 and 7. Moving the far shoulder forward revealed the other hand. For the connected mesh, orienting the cuff around the forearm removed a pinched horizontal sleeve.

| Check | Baseline | Upgrade |
|---|---:|---:|
| Absolute world shift through the trailing contact, inferred from the old shoe edge | 4 px | 0 px at the corresponding half-cycle boundary |
| Worst drift during declared stance at the matched speed | No tracks | 0.6724 px |
| Controlled 20 px/s walk, 8 × 100 ms | No tracks | 0 px |
| Shorter scout, run, idle and one-shot jump | No tracks | 0 px at supported exposures |
| Wrong speed control, 40 px/s | — | 6 px detected |
| Translated leg cel on f3 | — | 3 px detected with 0 px solver drift |
| Editable courier file | 35,182 bytes | 79,413 bytes for controlled walk |
| Stripped Linux CLI, editor feature build | 1,418,168 bytes | 1,610,776 bytes |
| Median CLI startup with help, 21 processes | 1.262 ms | 1.142 ms |
| Warm summary, 101 calls | 31.3 µs | 19.4 µs |
| Warm sampled PNG, 101 calls | 239.3 µs | 202.9 µs |
| Summary request + response, JSONL | 34 + 95 bytes | 34 + 95 bytes |
| Compact walk bake, 51 calls after create | unavailable | 278.4 µs, 83 + 96 bytes |

Times are local observations from sequential runs against the saved pre-upgrade Cinematics executable. Small timing differences may reflect cache and scheduling. No provider token, paired model-quality or agent speedup claim. Run `python3 bench/gait.py /path/to/previous/celforge` to compare builds. No new Rust dependency. The two licensed reference strips together add 3,952 bytes. The guide and reference index are loaded on demand.

## Reproduce

Follow the README. Run these from the source checkout. The editor test needs X11, XTest, xwininfo and Xvfb. Packaging uses Linux release binaries.

```sh
cargo test --locked --features editor
for t in protocol sessions png_chunks studio production motion review portraits cinema gait; do python3 tests/$t.py || exit 1; done
xvfb-run -a -s '-screen 0 800x560x24' python3 tests/editor_linux.py
printf '%s\n' '{"cinema":true,"open":"examples/last-train.cine"}' '{"tool":"export","cinema":true,"path":"/tmp/film.apng","sequence":true}' | target/release/celforge
python3 tests/film.py /tmp/film.apng
python3 bench/package.py --out /tmp/cine-pack
python3 tests/release.py /tmp/cine-pack
```

The PNG sequence test matched all 720 distinct frames of the existing railway wide take at 60 fps. The new boardwalk study is a separate 80-frame, 50 fps shot. It tests a welded mesh and moving contacts. Its small face, rigid cap and simple satchel remain stylized. The indexed rehearsal uses a flat sole and has no modeled heel roll. Its lowest shoe row is a heuristic on a dedicated layer. Between held sprite exposures continuous game travel can still show stepping. Retest any game-specific pivot, scroll and animation clock. Visual review used actual native and enlarged crops, a mesh pass, sampled normal and slow comparisons and seam strips. No real-time human viewing or blind scoring was performed.

## Implementation and studies

- src/motion.rs contains the guide, editable phase data, solver, raster bake, diagnostics and the connected vertex binding. src/cinema.rs, src/lib.rs, src/studio.rs, src/output.rs and src/main.rs integrate transactions, rendering and the four existing tools. Mesh binding consumes a rest pose and stores sampled vertices. Keep the generator for retiming. Changing the indexed guide requires another bake.
- examples/gait.py and examples/boardwalk.py generate the studies. tests/gait.rs and tests/gait.py cover the solver, history, guardrails, reference files, MCP images and decoded exports. The paired APNG and contact sheets are generated locally.
- See [the skill](.agents/skills/celforge-cinematics/SKILL.md) and [action references](.agents/skills/celforge-cinematics/references/gait.md). Reviewed study-852 from [Sherlock Jr.](https://commons.wikimedia.org/wiki/File:Sherlock_Jr._(1924).webm), [Pixel Frog's CC0 pack](https://pixelfrog-assets.itch.io/pixel-adventure-1) and original jump poses. The supplied YouTube entries remain unplayed links and chapter cues.
