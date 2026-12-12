# CelForge Cinematics

An open-source Rust editor and agent skill for cinematic pixel art. Paint layered shots, move a light across a face, animate a pinned scarf in the wind, and inspect depth and lighting separately.

## Studio Edition 1

**[Download the standalone AI skill](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-studio-1/celforge-cinematics.zip)** · [SHA256](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-studio-1/SHA256SUMS.txt) · [Setup and troubleshooting](.agents/skills/celforge-cinematics/references/start.md)

Extract the complete ZIP into your project's `.agents/skills/` directory and start a fresh session with `$celforge-cinematics`. The archive includes the After Hours and railway generators, visual references and the v0.4.0 Linux x86-64 renderer. Python 3 and a compatible glibc environment are required for the bundled workflow. On other platforms set `CELFORGE_BIN` to your native Cinematics CLI.

From your project root, choose a new output directory and try the offline rehearsal.

```sh
python3 .agents/skills/celforge-cinematics/scripts/studio.py start city rehearsal
```

Open the wide and close-up PNGs in `rehearsal/reference/`. Edit `rehearsal/shot.py` for your own scene. For the railway example use `start rail railway`. To test the archive from a source checkout run `python3 tests/portable_skill.py /path/to/celforge-cinematics.zip`.

## Engine downloads v0.4.0

[Linux studio](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/Cinematics-Studio-linux-x86_64.tar.gz) · [Linux headless](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/Cinematics-Headless-linux-x86_64.tar.gz) · [Source](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/Cinematics-source.zip) · [Checksums](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/SHA256SUMS.txt)

The [lighting guide](.agents/skills/celforge-cinematics/references/lighting.md#character-shadows) covers moving shadows and includes a [runnable contact study](.agents/skills/celforge-cinematics/references/shadow.jsonl).

## After Hours

[![Two people meet in the rain](examples/after-hours.png)](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/After-Hours.mp4)

[Watch the film](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/After-Hours.mp4) · [Project with audio](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/After-Hours-project.zip) · [Editable shot](examples/After-Hours.cinez)

Open the shot with `cel-editor examples/After-Hours.cinez`. The MP4 includes the stereo mix. To regenerate from source after building, run `python3 examples/after_rain.py take export` in the repository root with a fresh output directory. For audio and MP4, install NumPy, SciPy and FFmpeg and run `python3 examples/after_rain_mix.py take`.

## Motion rehearsal and connected meshes

[Download the editable motion examples and comparison videos](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.4.0/Cinematics-motion-examples.zip)

[Open the motion guide](.agents/skills/celforge-cinematics/references/gait.md) · [See the measured comparison](MOTION.md)

[Watch the side-by-side walk](examples/gait-art/compare-1.apng) · [Slow replay](examples/gait-art/compare-3.apng) · [Editable connected mesh](examples/gait-art/boardwalk.cine)

![Station walk from the connected mesh study](examples/gait-art/stage.png)

Build with stable Rust, Python 3 and Pillow. Use a fresh output directory. FFmpeg is optional for the final command.

```sh
cargo build --locked --release --features editor
python3 examples/gait.py /tmp/gait-demo
python3 examples/boardwalk.py /tmp/gait-demo
python3 examples/gait_video.py /tmp/gait-demo
```

Open `/tmp/gait-demo/walk.mp4` for the six-pose original on the left and the revised walk on the right. Run `target/release/cel-editor /tmp/gait-demo/boardwalk.cine` to play the connected mesh. Use `walk.cel` for editable indexed pixels. Press Space to toggle playback. Source builds include these changes. Older release downloads predate them.

![The Last Train at twilight](examples/platform.png)

**The Last Train — Departure Signal** · 960×540 · 60 fps · 12 seconds · silent

[Open the new 12-second cut with three animated portraits](examples/departure.cine) · [Study the facial acting](.agents/skills/celforge-cinematics/references/close-acting.md)

The film embeds its close-ups. The underlying [wide take](examples/last-train.cine) keeps every body movement visible. Run `python3 examples/last_train.py` from the repository root to regenerate the projects in the current directory. The generator overwrites same-named files. Edit the portrait expressions in `examples/portraits.py` and regenerate to update the embedded copies.

The [scene generator](examples/last_train.py) builds one connected textured triangle mesh per person, including the five commuters. Each actor has one pose track. The face, neck and collar share a texture, and the sleeve roots share chest vertices. The station master gives one low, measured dispatch signal. Edit the BEATS rows in the generator and regenerate in a fresh directory, or patch the named mesh layer. Use the included build to open this shot. Earlier binaries cannot read the mesh field. The roof glass catches cool sky and warm light above Platform 2. The traveller walks in over the first three seconds, the lamp rises by 7 seconds and the station master extends his arm around 10 seconds. The linked v0.3.0 downloads below show the original edition. See the [asset inventory](examples/last-train.review.json), [visual notes](examples/last-train.ledger.json) and [crop review instructions](.agents/skills/celforge-cinematics/references/review.md) to repeat the inspection with Python 3 and the Rust CLI.

[Original v0.3.0 MP4](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/The-Last-Train.mp4) · [Editable shot](examples/last-train.cine) · [All downloads](https://github.com/Zsoltusa09/CelForge-Cinematics/tree/downloads-v0.3.0)

## Archived 0.3.0 downloads

| Package | Contents |
|---|---|
| [AI skill](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/celforge-cinematics.zip) | Instructions, 14 art guides, command examples and offline references |
| [Linux headless](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Cinematics-Headless-linux-x86_64.tar.gz) | Rust CLI, MCP server, skill and catalog |
| [Linux studio](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Cinematics-Studio-linux-x86_64.tar.gz) | Headless tools, native X11 editor and examples |
| [Source](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Cinematics-source.zip) | Rust source, lockfile, examples, tests and benchmark |
| [PNG sequence and passes](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Production.zip) | 288 frames, layer diagnostics, character crops and editable shot |
| [APNG](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/last-train.apng) | Lossless animation, one play |

These archived files are from the **0.3.0 preview**. The first shot demonstrates an illustrated approach to 2.5D lighting and motion. See [measurements and remaining work](RESULTS.md) for limitations.

## Motion revision

The 60 fps edition includes authored gesture tracks and a [review command](.agents/skills/celforge-cinematics/references/review.md) for consecutive frames, trajectory traces and slow playback. Its [catalog](refs/README.md) includes 54 live-action studies, including 24 consecutive-frame excerpts. Use the paired Rust build for wall-clock rain and ripples. Run the following build and render steps inside the extracted source tree. The GitHub archive links above and below point to the earlier 24 fps release.

## Build locally

Install stable Rust. On Debian or Ubuntu, install pkg-config and libx11-dev for the optional editor. Headless rendering needs no display, cloud model, credentials or subscription.

```sh
cargo build --locked --release --features editor
export PATH="$PWD/target/release:$PATH"
celforge <<'JSON'
{"cinema":true,"open":"examples/departure.cine"}
{"tool":"view","cinema":true,"frame":472,"path":"platform.png"}
{"tool":"export","cinema":true,"path":"train.apng","sequence":true}
JSON
xdg-open platform.png
cel-editor examples/departure.cine
```

Press Space to play. Left and Right scrub. Tab cycles render passes. L selects a light, Up and Down adjust intensity, A and D change wind, J and K move the camera. Z and Y undo and redo. S saves to the opened file. Escape closes. On slower hosts the clock skips preview frames. Export renders every frame.

For CLI only, omit `--features editor`. For downloaded binaries work inside the extracted Cel.Forge folder and put its bin directory on PATH. The example generator requires Python 3 and writes last-train.cine in the current folder. Run `python3 examples/last_train.py` from the checkout to regenerate the shot.

Convert your PNG sequence to a preview with FFmpeg.

```sh
ffmpeg -framerate 60 -i train.frames/%05d.png -c:v libx264 -preset fast -crf 13 -pix_fmt yuv420p -movflags +faststart train.mp4
```

## Codex and other agents

The project-local [skill](.agents/skills/celforge-cinematics/SKILL.md) is available in this checkout. For another project extract the AI skill archive into its .agents/skills directory. Keep the enclosing celforge-cinematics folder. For the standalone helper, the Linux x86-64 executable is included. For direct CLI or MCP use, install the executable on PATH. Start a fresh session and invoke `$celforge-cinematics`. Use a persistent workspace or commit the skill into the project to keep it available in new cloud environments.

For MCP register the absolute executable with the mcp argument. Example for Codex config.toml follows.

```toml
[mcp_servers.cinematics]
command = "/absolute/path/to/celforge"
args = ["mcp"]
env = { CELFORGE_REFS = "/absolute/path/to/CelForge-Cinematics/refs" }
```

A standalone skill ZIP stores its catalog inside references/refs. Set CELFORGE_REFS accordingly. The four tools are edit, inspect, view and export. The server reads and writes local paths supplied by the client. Use a trusted workspace. No rendering API key is required.

Try asking the agent to open a copy of The Last Train, soften the platform lamps, increase the gust just before the train arrives, inspect the woman's hair against the station wall, and export a new take.

[Shot format and commands](CINEMA.md) · [Study catalog](refs/README.md) · [Legacy editor contract](CONTRACT.md) · [Tests and results](RESULTS.md)

Independent project derived from [CelForge 0.2.0](https://github.com/Zsoltusa09/CelForge/tree/d847570). Code and original artwork are MIT licensed. See [third-party notices](THIRD_PARTY.txt) and [reference provenance](refs/manifest.json).
