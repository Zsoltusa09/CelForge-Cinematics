# Fresh workspace

The standalone studio ZIP includes a Linux x86-64 CelForge CLI, two editable generators, an original scene, reference frames and a local study catalog. Extract the entire folder. A pasted SKILL.md alone cannot supply them. Use a trusted package. The helper uses Python 3 and the standard library, makes no network requests and never installs software globally. The embedded checksum detects accidental damage.

If the skill is in a repository, examples live in the repository's examples directory. Build the release CLI with `cargo build --locked --release` when needed. For a compatible native installation set `CELFORGE_BIN` to the absolute CLI path. The bundled build requires Linux x86-64 with glibc and an executable temporary directory. If execution is disabled, use an available Cinematics MCP session and the bundled After-Hours.cinez to inspect the study. If no renderer works, report the exact missing capability. Do not silently downgrade the artwork.

## What to reuse

Open the visual target first. The city wide frame is [street.png](frames/street.png). The railway wide is [wide.png](frames/wide.png). The portrait is [portrait.png](frames/portrait.png). The release ZIP also provides frames/after-hours.png and frames/platform.png. Those last two live under examples/ in a source checkout.

| Problem | Read a small section of the working maker | Carry into a different scene |
|---|---|---|
| A generic face or flat coat | City `tailor` | Establish asymmetrical landmarks, shadow masses and fabric planes before glints. Replace the actual silhouette, facial proportions, seams, palette and texture clusters for each new person. |
| Detached or robotic limbs | City `actor`, `edge`, `quad`, `pace` | Preserve shared vertex indices and the sleeve cross-sections. Recompute stance, joint targets, overlap and wrist rotation for this action. The torso and elbow carry the reach. |
| A character touching a prop | Rail `reach`, `actor`, `BEATS` | Track wrist depth, shoulder, load and grip together. Author new keys and attachment offsets. |
| Close facial performance | Rail `portraits.py`, especially `face`, `make` and `CUTS` | Draw the profile at portrait scale. Match the wide design and light. Design new changes in eyelid coverage, eyeline and tension. |
| Empty set or uniform light | City before `tailor`, rail before `engine` | Keep drawing helpers. Rebuild the place, horizon, occlusion order, material normals and light plot. Ground each figure individually using lighting.md. |
| An insert drifting from the wide shot | City `close` | Derive the insert from the same world poses. Update its crop, lens, light and shot boundaries. Recheck both sides of the cut. |

Use `grep -nE '^def |^class '` on a maker to find a function. Read just the relevant section. For an unrelated brief keep the helpers you need and start an original scene dictionary. Remove old actions, set dressing, timed events and inserts that do not belong. The rehearsal figures and the simple light demo test mechanics only.

## One actual repair

Open [the early wide frame](frames/early.png). The centre lamp crowds the joined hands, passing vehicles collide visually, and the two palms meet as bright flat blocks. Compare the final city wide and contact shots. The final version clears the space behind the grip, staggers the cars, turns the cuffs with the forearms and changes finger clusters in the mesh texture. The closer angle preserves the original movement. For a different scene, find its equivalent problem by opening its own pixels. More frames would have left that lamp in place.

## Rehearse without repeating a full export

`start` copies a generator and makes a read-only reference in the sense that new takes never overwrite it. Work in a new directory each time. `proof` executes a trusted Python generator defining the shot dictionary `s` or opens a .cine or .cinez. Never execute an unknown generator from an untrusted source. Keep portrait imports beside the script. Paths in a generator are relative to the new output directory. Frame indices start at zero. Choose the active cut's screen coordinates for a crop.

Use `--view mesh` to locate a seam, `--view light` for illumination, and `--view beauty` for the final judgment. The default preview returns three frames. The small receipt includes mesh counts, cuts and warnings. For complete per-asset signoff use review.md. For output use `--movie` once after approval. The APNG is silent. For a silent MP4 with FFmpeg, use `ffmpeg -i film.apng -vf "scale=iw*2:ih*2:flags=neighbor" -c:v libx264 -pix_fmt yuv420p -movflags +faststart film.mp4`. Check the duration. The optional after_rain_mix.py specifically scores the original 216-frame city sequence. It assumes its own filenames, timing and PNG sequence. Re-time any sound to the new work.

## Check consistency across accounts

Use the identical skill archive and exact prompt. Record the model and available tools when visible, creative constraints and any tool errors. First render the unchanged reference. If that works, compare **new** outputs at identical size and action beats. Record character identity, limb continuity, planted contact, hand readability, motivated shadows and set finish separately. A matching reference tests installation only. Avoid showing earlier attempts to the person grading a new take until they have scored it independently.
