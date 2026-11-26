"""Filter, de-duplicate and split the collected photos; report what was dropped.
Image numbers come from the browser (build/image_emb.json); text numbers from build/text_emb.json and the filter prompts."""
import json, base64, collections, numpy as np, onnxruntime as ort
from tokenizers import Tokenizer
tok = Tokenizer.from_file("model/tokenizer.json"); sess = ort.InferenceSession("model/text_model_quantized.onnx", providers=["CPUExecutionProvider"])
def tembed(texts):
    ids = [(e := tok.encode(t.lower()).ids[:64]) + [1] * (64 - len(e)) for t in texts]
    v = sess.run(["pooler_output"], {"input_ids": np.array(ids, dtype=np.int64)})[0]; return v / np.linalg.norm(v, axis=1, keepdims=True)
GOOD = ["a photo of a whole military aircraft", "a photo of a military jet in flight", "a photo of a military helicopter",
        "a photo of a military drone", "a photo of a large military transport plane", "a photo of an aircraft parked on a runway"]
BAD = ["a photo of an aircraft cockpit interior", "a close-up photo of a jet engine", "a photo of a scale model aircraft",
       "a drawing of an aircraft", "a group of people posing in front of a plane", "a photo of an instrument panel",
       "a close-up photo of a missile or bomb", "a close-up photo of part of an aircraft", "a photo of aircraft wreckage"]
G, B = tembed(GOOD), tembed(BAD)
man = json.load(open("photos/manifest.json")); emb = json.load(open("build/image_emb.json"))
vec = lambda s: np.frombuffer(base64.b64decode(s), dtype=np.float32)
EXCLUDE = json.load(open("build/exclude.json")); MIN_PHOTOS = 12   # fewer than this: type left out
report, kept = {}, {}
for t in man["types"]:
    keep, drop = [], []
    for f in t["files"]:
        e = emb.get(f["file"])
        if f["file"] in EXCLUDE: drop.append((f, "removed by hand: " + EXCLUDE[f["file"]])); continue
        if not e or e.startswith("ERROR"): drop.append((f, "not embedded")); continue
        v = vec(e); g, b = float((G @ v).max()), float((B @ v).max()); bi = int((B @ v).argmax())
        allow_wreck = t["short"] in ("Shahed-136",)
        if b - g > 0.006 and not (allow_wreck and "wreckage" in BAD[bi]): drop.append((f, BAD[bi])); continue   # margin set by checking the dropped photos by eye
        if any(float(v @ vec(emb[k["file"]])) > 0.97 for k in keep): drop.append((f, "near-duplicate")); continue
        keep.append(f)
    if len(keep) < MIN_PHOTOS: drop += [(f, "type left out: too few photos") for f in keep]; keep = []
    # split: whole photographer+day groups go to test, aiming for ~25% (at least 4) of the kept photos
    groups = collections.defaultdict(list)
    for f in keep: groups[(f.get("author") or "?").strip().lower() + "|" + (f.get("date") or "")[:10]].append(f)
    order = sorted(groups.values(), key=lambda g: (len(g), g[0]["file"]))
    want = max(4, round(len(keep) * 0.25)); test = []
    for g in order:
        if len(test) >= want: break
        if len(test) + len(g) <= want + 2: test += g
    test_ids = {f["file"] for f in test}
    kept[t["short"]] = {"ref": [f for f in keep if f["file"] not in test_ids], "test": test}
    report[t["short"]] = {"collected": len(t["files"]), "kept": len(keep), "ref": len(keep) - len(test), "test": len(test),
                          "dropped": collections.Counter(r for _, r in drop)}
json.dump(kept, open("build/split.json", "w"), indent=1)
for k, r in report.items(): print(f"{k:12} collected {r['collected']:3} kept {r['kept']:3} ref {r['ref']:3} test {r['test']:3}  dropped: {dict(r['dropped'])}")
