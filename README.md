# aircraft-shortlist

Upload a photo of a military aircraft and get a **shortlist of candidate types to compare**, each with an openly
licensed reference photo and the recognition features to check: wings, engines, fuselage and tail.

**Try it in your browser:** [huggingface.co/spaces/Ghongha007/aircraft-shortlist](https://huggingface.co/spaces/Ghongha007/aircraft-shortlist).
The model runs in your browser tab. Your photo is not uploaded anywhere. The page downloads the model from Hugging
Face and its runtime from jsDelivr, which see your IP address as with any web page; the photo itself never leaves
the browser.

> **This is not an identification.** It is an AI model's guess at which of 59 types a photo looks most like. It
> is often wrong, especially between look-alikes and on small, distant or blurry aircraft. It always lists its nearest
> matches, even when the aircraft is a type it doesn't know. Confirm a type yourself from the features, and ideally
> from more than one photo and source.

## What you get

- The five closest types, each with a reference photo from Wikimedia Commons (credited), its role and country of
  origin, its look-alikes, and its wings, engines, fuselage and tail as described in the US Army's recognition manual.
- A **close-call** note when the first two candidates scored almost the same.
- Drag a box around the aircraft to compare just that part of the photo. A tight crop helps a lot with small aircraft.

## How well it works

Measured on 530 Commons photos that were held back from the references. Each held-back photo was taken by a
different photographer, or on a different day, from every reference photo of its type.

| | Right type first | Right type in the top five |
| --- | --- | --- |
| This tool | 66% | 88% |
| Type names only, no reference photos | 22% | 50% |

- When the close-call note was shown (34% of test photos), the first pick was wrong 57% of the time.
  Otherwise it was wrong 22% of the time.
- The most common mix-ups are between look-alikes, for example Mi-24 and Mi-28, Su-34 and Su-35, Su-27 and Su-35, and Rafale and Mirage 2000.
- Commons photos are mostly clear, well-framed shots by aviation photographers. Photos in the news are often harder
  (distance, haze, heavy crops, unusual angles, low resolution), so expect worse results on them.
- The tool can't tell when an aircraft is outside its list: in testing, photos of types it didn't know matched its
  reference photos as closely as photos of types it did.

## How it works

1. An image model, Google's [SigLIP base](https://huggingface.co/google/siglip-base-patch16-224) (Apache-2.0), turns
   the photo into a list of 768 numbers that describe what it looks like. The page runs the
   [ONNX version](https://huggingface.co/Xenova/siglip-base-patch16-224) (pinned revision) with
   [ONNX Runtime Web](https://onnxruntime.ai/). The model file is about 100 MB and is downloaded once.
2. The same was done in advance for 1,571 reference photos of the 59 types.
3. Each type's score is the average similarity of its 5 closest reference photos, plus a small weight (0.1) for
   the similarity to the type's name. Both were chosen on the reference photos alone, before the held-back photos
   were tested once.

No model was trained or fine-tuned. Adding a type means adding reference photos.

## Sources

- **Reference photos:** [Wikimedia Commons](https://commons.wikimedia.org/), only public domain, CC0, CC BY,
  CC BY-SA and Open Government Licence photos (508 public domain, 47 CC0, 295 CC BY, 697 CC BY-SA, 24 Open Government Licence). Each shown photo is credited under it on the page, and
  every reference photo is listed with its author, licence and page in [credits.json](credits.json). The page shows
  small, resized copies of the photos; the licences of the originals apply to them.
- **Recognition notes:** US Army Training Circular TC 3-01.80, *Visual Aircraft Recognition* (May 2017), approved for
  public release; distribution unlimited. The manual doesn't cover eight of the types (Su-34, Su-35, Su-57, J-20,
  Tejas, Bayraktar TB2, Shahed-136, E-3), so they have no notes. In the manual, the F-35's description repeats the
  F/A-18's word for word, and the J-10 and JF-17 share the same wings, fuselage and tail text, so the notes for those
  three types are not shown. Where the manual's country of origin is wrong or incomplete (it gives "Russia" for Soviet
  and Antonov designs and "France" for the NH90), the page shows a correction next to what the manual says.
- **Model:** SigLIP base patch16-224 by Google, Apache-2.0, via Xenova's ONNX conversion.

Public aircraft datasets on Hugging Face and elsewhere were checked first and not used. FGVC-Aircraft is for
non-commercial research only and mostly civil aircraft. The military aircraft sets give no source for their photos,
and a licence tag added by an uploader doesn't clear the photographers' rights. The satellite sets show aircraft
from above, not the views in news photos. Details: [build/DATASETS.md](build/DATASETS.md).

## Limits

- Only 59 types. Wing Loong II was planned but left out: its Wikimedia Commons category had only four photos.
  The Shahed-136 has only 13 usable photos, mostly of wreckage and displays, Results vary a lot by type:
  in testing, the Mi-24 and MiG-29 came first only 1 time in 9. Variants of a type are not told apart (for example, a Su-30 may come up as a Su-27).
- Markings, camouflage and operators are not used. A type's appearance can differ between countries and
  modifications, and the manual is from 2017.
- Photos of models, drawings, cockpits, close-ups and ground equipment were removed automatically, and 52 more
  (several types in one picture, people in the foreground, the wrong type) were removed by hand after checking.
  Some remaining reference photos still show other aircraft, for example Tu-95s with the fighters escorting them.
- The page needs a recent browser with WebAssembly. On a slow connection the first download takes a while.

## Run it yourself

It is a static page: open `index.html` through any local web server, for example `python3 -m http.server`, and visit
<http://localhost:8000>. `data.js` holds the reference numbers and display photos; the build scripts that made it are
in `build/`.

## Tests

```
node --test tests/
```

The tests check that the data tables agree, that every photo has an author and an allowed licence, that the scoring
returns every type once in order, and that the recorded accuracy figures are consistent.

## Licence

Code: MIT. Reference photos: their own licences, listed in [credits.json](credits.json). The SigLIP model: Apache-2.0.

Made by [OSINT JOURNO](https://github.com/OSINT-JOURNO).

## Related

- [id-decoder](https://github.com/Ghongha007/id-decoder): what a ship or aircraft identifier tells you
- [video-keyframes](https://github.com/Ghongha007/video-keyframes): sharp frames from each scene, for reverse image search
- [aitrace](https://github.com/Ghongha007/aitrace): check what an image or video file says about how it was made
