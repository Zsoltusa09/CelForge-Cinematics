# CelForge Cinematics

An open-source Rust editor and agent skill for cinematic pixel art. Paint layered shots, move a light across a face, animate a pinned scarf in the wind, and inspect depth and lighting separately.

![The Last Train at twilight](examples/platform.png)

**The Last Train** · 960×540 · 24 fps · 12 seconds · silent

[Watch or download MP4](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/The-Last-Train.mp4) · [Editable shot](examples/last-train.cine) · [All downloads](https://github.com/Zsoltusa09/CelForge-Cinematics/tree/downloads-v0.3.0)

## Download

| Package | Contents |
|---|---|
| [AI skill](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/celforge-cinematics.zip) | Instructions, 14 art guides, command examples and offline references |
| [Linux headless](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Cinematics-Headless-linux-x86_64.tar.gz) | Rust CLI, MCP server, skill and catalog |
| [Linux studio](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Cinematics-Studio-linux-x86_64.tar.gz) | Headless tools, native X11 editor and examples |
| [Source](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Cinematics-source.zip) | Rust source, lockfile, examples, tests and benchmark |
| [PNG sequence and passes](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/Production.zip) | 288 frames, layer diagnostics, character crops and editable shot |
| [APNG](https://raw.githubusercontent.com/Zsoltusa09/CelForge-Cinematics/downloads-v0.3.0/last-train.apng) | Lossless animation, one play |

This is a **0.3.0 preview**. The first shot demonstrates an illustrated approach to 2.5D lighting and motion. See [measurements and remaining work](RESULTS.md) for limitations.

## Fresh clone

Install stable Rust. On Debian or Ubuntu, install pkg-config and libx11-dev for the optional editor. Headless rendering needs no display, cloud model, credentials or subscription.

```sh
git clone https://github.com/Zsoltusa09/CelForge-Cinematics.git
cd CelForge-Cinematics
cargo build --locked --release --features editor
export PATH="$PWD/target/release:$PATH"
celforge <<'JSON'
{"cinema":true,"open":"examples/last-train.cine"}
{"tool":"view","cinema":true,"frame":220,"path":"platform.png"}
{"tool":"export","cinema":true,"path":"train.apng","sequence":true}
JSON
xdg-open platform.png
cel-editor examples/last-train.cine
```

Press Space to play. Left and Right scrub. Tab cycles render passes. L selects a light, Up and Down adjust intensity, A and D change wind, J and K move the camera. Z and Y undo and redo. S saves to the opened file. Escape closes. On slower hosts the clock skips preview frames. Export renders every frame.

For CLI only, omit `--features editor`. For downloaded binaries work inside the extracted Cel.Forge folder and put its bin directory on PATH. The example generator requires Python 3 and writes last-train.cine in the current folder. Run `python3 examples/last_train.py` from the checkout to regenerate the shot.

Convert your PNG sequence to a preview with FFmpeg.

```sh
ffmpeg -framerate 24 -i train.frames/%05d.png -c:v libx264 -preset fast -crf 13 -pix_fmt yuv420p -movflags +faststart train.mp4
```

## Codex and other agents

The project-local [skill](.agents/skills/celforge-cinematics/SKILL.md) is available in this checkout. For another project extract the AI skill archive into its .agents/skills directory. Keep the enclosing celforge-cinematics folder. Install the Rust executable separately. Start a fresh session and invoke `$celforge-cinematics`. Use a persistent workspace or commit the skill into the project to keep it available in new cloud environments.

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
