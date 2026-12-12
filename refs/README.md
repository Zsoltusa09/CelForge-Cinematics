# Cinematic studies

The curated catalog contains 35 public-domain paintings from The Metropolitan Museum of Art and four public-domain motion studies by Eadweard Muybridge from Wikimedia Commons. The paintings are distributed under [The Met Open Access policy](https://www.metmuseum.org/about-the-met/policies-and-documents/open-access). Each motion study links to its individual Commons file description and public-domain evidence. The MIT license covers the code and original notes. Third-party works retain the status recorded in manifest.json.

Each PNG preserves the complete composition at study size or all decoded poses in row-major order, eight columns, 128×100 cells. Timings refer to the distributed GIFs. The camera cadence is unknown. Use these for anatomy and movement, not as animation timing prescriptions.

Search from the repository root with `{"tool":"inspect","refs":{"tag":"side"}}`. Other useful tags include candle, skin, profile, cloth, beard, hair, window, stone, metal, jump, sunset and haze. Combine exact fields such as subject, action, view, lighting and material. Up to two hits are returned. Send `{"tool":"view","ref":"motion-2"}` to see the image.

For opt-in retrieval run `python3 refs/curate.py /path/to/empty/cache` with Pillow. This rebuilds local derivatives and metadata from publisher files. Check the manifest diff before accepting new source hashes. Original downloads stay in the cache.
