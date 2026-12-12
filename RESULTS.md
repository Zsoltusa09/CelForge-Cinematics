# Preview results

Timing and size measurements refer to the original v0.3.0 build. The edited Departure film and its uninterrupted wide take each passed 720/720 PNG comparisons at 960×540 with 720 distinct frames. The three portrait inserts occupy frames 154–243, 244–339 and 438–515 inclusive. Boundary checks compare the compiled film with integer enlargements of the source inserts. The MP4 runs 12 seconds. The catalog now has 93 entries including 54 human excerpts from one film and four animal studies. The following table records the earlier build.

Internal review used 26 wide-shot crops, sampled gesture strips, a portrait blink strip and a twelve-frame cut sheet. The current detector flagged no isolated flashes or landmark warnings. Its return-to-baseline rule changed, so counts are not comparable to earlier reviews. Small edge shifts remain. Grip and foot tracks are authored approximations. The wrist deformation, distant acting and live-action likeness still need independent visual judgment. No real-time viewing panel was available.

## Original 0.3.0

Linux x86_64, AMD EPYC 9V74, stable Rust 1.100.1. The repository includes raw engine timing samples. A warm view includes JSON, simulation from the start, rendering a 960×540 frame, PNG encoding and local output. This is a local engineering measurement. It does not measure model speed or art quality.

| Check | Goal | Observed |
|---|---|---|
| Railway shot | 12 s, 24 fps | 288 distinct frames, 960×540, 12 s |
| PNG versus APNG | Exact match | 288/288, source blend, no disposal, one play |
| Sequential simulation cache | Same output as replay | Full APNG byte-identical on test host |
| Warm view, 24 samples | Report local median | 70.34 ms size build and 67.44 ms speed build. Speed build peak 125.51 ms. One run each, no general speed claim. |
| Study catalog | 300 including 60 motion sequences | 39 including 4 sequences. Shortfall 261 total and 56 motion. |
| Visual evaluation | 90/100 with blind review | Unverified. No independent review panel or matched agent runs. |
| Token or end-to-end gains | Matched telemetry | Unverified |
| Platforms | Native editor | Linux virtual X11 smoke. Windows and macOS untested. |

## Boundaries

The first production scene has three principal characters, five background passengers, hand-authored profiles and limited acting. Its simplified figures, clouds and fabric are development artwork. Dedicated face controls, full anatomy and contact diagnostics, complete turnarounds, interconnected fabric meshes, moving colliders, optical zoom, multi-shot editing and automatic bounce lighting are pending. Cloth uses constrained ribbons. Depth shadows and wet reflections are screen-space approximations. The native shot editor handles playback, lighting, wind and camera settings. Surface, rig and drawing changes are currently authored through JSON, CLI or MCP. Pixel painting in the editor is available for legacy projects.

## Reproduce

After building the release from the README, use Python 3 and install bench/requirements.txt in a virtual environment. The film check expects an exported APNG with its sibling sequence directory.

```sh
cargo test --locked --features editor
for t in cinema motion review protocol sessions studio production png_chunks; do python3 tests/$t.py || exit 1; done
python3 tests/film.py train.apng
python3 bench/render.py
./target/release/cel-editor examples/last-train.cine --smoke
python3 bench/production.py schedule
python3 bench/package.py --out dist
```

For the speed profile use the default release. The archived size sample used opt-level s before sequential caching. Use CARGO_PROFILE_RELEASE_OPT_LEVEL=s to repeat with the current source. Individual requests do not share the export simulation cache.

## External evaluation

The frozen schedule has 15 briefs × 3 seeds × 3 variants. Supply separate installs for the original CelForge d847570, that build with the unpublished detailed skill, and this candidate. The earlier skill is deliberately excluded from this cinematic distribution. Supply an external fresh-session model driver with telemetry and two blind reviewers, plus a third on disagreement. All variants get the same model, effort, prompt, hardware, context policy and limits. Each driver reads one JSON job on stdin, writes a .cel or .cine, first-frame PNG and APNG per shot to the job folder, and prints JSON counts input, output, cached, reasoning, repairs, turns, tools and views. Include tool and image usage in provider-reported input and output totals. Cached and reasoning counts are subsets. The structural check covers decoding, size, timing and order count. Reviewers must check image fidelity and continuity separately.

```sh
python3 bench/production.py run --old "$OLD" --revised "$REVISED" --new "$PWD" --driver "$DRIVER" --model "$MODEL" --out trials
python3 bench/production.py blind --out trials
# Fill trials/reviews.json keyed by blinded case, arrays of score objects with critical boolean and each dimension in production.json. Use null for inapplicable dimensions.
python3 bench/production.py grade --out trials
```

Large media on the downloads branch uses losslessly recompressed PNG streams. The APNG has the same pixels and timings as the native export. Verify downloads against SHA256SUMS.txt on that branch.
