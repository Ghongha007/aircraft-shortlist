# Building data.js

These scripts made `data.js` and `credits.json`. You only need them to add types or rebuild the references; the page
itself needs nothing from this folder.

Work in a separate folder (not inside the repo), next to the repo checkout:

```
work/                        # run every step from here
  types.json  types_meta.json  overrides.json   # copied from this folder
  model/                     # SigLIP files, see step 1
  photos/                    # written by collect.py
  build/                     # the scripts from this folder; outputs go here too
aircraft-shortlist/          # the repo; make_data.py writes data.js here (or set AS_REPO)
```

1. **Model.** Download from [Xenova/siglip-base-patch16-224](https://huggingface.co/Xenova/siglip-base-patch16-224),
   at the revision named in `data.js` (`model.revision`): `onnx/vision_model_quantized.onnx`,
   `onnx/text_model_quantized.onnx` and `tokenizer.json`, into `model/`. Put the revision in `model/REVISION`.
2. **Photos.** `python3 build/collect.py run` collects up to 40 openly licensed photos per type from Wikimedia
   Commons, slowly (a few seconds between requests), and records each photo's author, licence and page in
   `photos/manifest.json`. `overrides.json` names the Commons category where the obvious one is wrong. It takes
   several hours for 60 types and can be stopped and restarted.
3. **Text numbers.** `python3 build/text_embed.py` (needs `onnxruntime`, `tokenizers`, `numpy`).
4. **Image numbers.** Serve the work folder and the repo from one local web server so that
   `build/embed_refs.html` can load `../../aircraft-shortlist/embed.js`, start Chrome with `--remote-debugging-port=9340`, then
   `node --experimental-websocket build/run_embed.mjs 9340 <url of embed_refs.html> build/image_emb.json`.
   The photos go through the page's own code (`embed.js`) in the browser, because resizing in Python gives slightly
   different numbers.
5. **Filter and split.** `python3 build/prepare.py` drops pictures that look more like models, drawings,
   cockpits, close-ups or groups of people than like a whole aircraft, removes near-duplicates, and holds back
   about a quarter of each type's photos for testing, grouped by photographer and date. `exclude.json` lists
   the photos removed by hand after looking at them, with the reason; a type with fewer than 12 photos is left out.
6. **Choose settings and measure.** `python3 build/evaluate.py` picks k and w on the reference photos only, then
   measures accuracy once on the held-back photos, and calibrates the close-call note.
7. **Pack.** `python3 build/make_data.py` writes `data.js` and `credits.json` into the repo. It picks each type's
   display photo automatically, except where `display.json` names one chosen by hand, and fills in or completes
   authors from the Commons file pages where `credit_fixes.json` says so.

`types_meta.json` holds each type's name, role and the text of its entry in TC 3-01.80 (country of origin,
look-alikes, wings, engines, fuselage, tail), with a note where that text is withheld. See [DATASETS.md](DATASETS.md)
for the other datasets and models that were checked.

The README pictures are made from `data.js`: `python3 build/make_banner.py` writes the animated banner
(`assets/banner.svg`, three real test results), and `python3 build/make_grid.py [font.ttf]` writes the grid of the 59
reference photos (`assets/types.jpg`) and its credits list (`assets/types-credits.md`), which is pasted into the README.
