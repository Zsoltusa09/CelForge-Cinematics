# Cinematic studies

The curated catalog contains 35 public-domain paintings from The Metropolitan Museum of Art and four public-domain motion studies by Eadweard Muybridge from Wikimedia Commons. The paintings are distributed under [The Met Open Access policy](https://www.metmuseum.org/about-the-met/policies-and-documents/open-access). Each motion study links to its individual Commons file description and public-domain evidence. The MIT license covers the code and original notes. Third-party works retain the status recorded in manifest.json.

Each PNG preserves the complete composition at study size or all decoded poses in row-major order, eight columns, 128×100 cells. Timings refer to the distributed GIFs. The camera cadence is unknown. Use these for anatomy and movement, not as animation timing prescriptions.

Search from the repository root with `{"tool":"inspect","refs":{"tag":"side"}}`. Other useful tags include candle, skin, profile, cloth, beard, hair, window, stone, metal, jump, sunset and haze. Combine exact fields such as subject, action, view, lighting and material. Up to two hits are returned. Send `{"tool":"view","ref":"motion-2"}` to see the image.

For opt-in retrieval run `python3 refs/curate.py /path/to/empty/cache` with Pillow. This rebuilds local derivatives and metadata from publisher files. Check the manifest diff before accepting new source hashes. Original downloads stay in the cache.

## Human movement

Thirty six-pose strips sampled from Buster Keaton's [Sherlock Jr. (1924)](https://commons.wikimedia.org/wiki/File:Sherlock_Jr._(1924).webm), public domain. The director and source are credited in each record. Samples are 160×120, in time order at eight decoded frame intervals. Times are approximate playback cues. Some excerpts include edits. Do not copy timing across cuts. For examples query the tag human, or view gesture-08, gesture-11 and gesture-30 directly. Use the poses as studies. The railway cast and scene are original.

Rebuild the human strips with FFmpeg using the exact Commons transcode below. The helper verifies the download against the recorded SHA-256. Transcode or scaling differences across FFmpeg versions can affect output hashes.

```sh
curl -fL 'https://upload.wikimedia.org/wikipedia/commons/transcoded/9/95/Sherlock_Jr._%281924%29.webm/Sherlock_Jr._%281924%29.webm.240p.vp9.webm' -o /tmp/silent.webm
python3 refs/human.py /tmp/silent.webm
```

## Continuous studies

Run `python3 refs/continuous.py /tmp/silent.webm` with the verified transcode above. Twenty-four new one-second studies from other times in the same film each preserve 24 consecutive decoded frames in six columns. Read left to right. The frame interval is 1001/24 milliseconds in the transfer. Repeated frames can belong to the transfer. Use the tag `continuous` and consult continuous.txt for the cue and observed movement. These are mechanics references. The salute and lantern lift are original choreography.
