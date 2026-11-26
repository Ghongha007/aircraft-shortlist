"""Score = mean of the k closest reference photos of each type + w * text similarity.
k and w are chosen by leave-one-out on the REFERENCE photos only; accuracy is then measured once on the held-out TEST photos."""
import json, base64, itertools, numpy as np
split = json.load(open("build/split.json")); emb = json.load(open("build/image_emb.json")); txt = json.load(open("build/text_emb.json"))["embeddings"]
vec = lambda s: np.frombuffer(base64.b64decode(s), dtype=np.float32)
types = [t for t in split if split[t]["ref"]]
R = [(t, vec(emb[f["file"]])) for t in types for f in split[t]["ref"]]
X = [(t, vec(emb[f["file"]])) for t in types for f in split[t]["test"]]
RV = np.stack([v for _, v in R]); RL = np.array([types.index(t) for t, _ in R]); TV = np.stack([np.array(txt[t], dtype=np.float32) for t in types])

def scores(q, k, w, exclude=None):
    sims = RV @ q
    if exclude is not None: sims = sims.copy(); sims[exclude] = -9
    s = np.array([np.sort(sims[RL == c])[-k:].mean() for c in range(len(types))])
    return s + w * (TV @ q)

def accuracy(queries, k, w, loo=False):
    top1 = top5 = 0
    for i, (t, q) in enumerate(queries):
        s = scores(q, k, w, exclude=i if loo else None); order = np.argsort(-s); c = types.index(t)
        top1 += order[0] == c; top5 += c in order[:5]
    return top1 / len(queries), top5 / len(queries)

grid = list(itertools.product([1, 3, 5, 8], [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0]))
loo = {(k, w): accuracy(R, k, w, loo=True) for k, w in grid}
best = max(loo, key=lambda kw: (loo[kw][0], loo[kw][1]))
t1, t5 = accuracy(X, *best)
text_only = accuracy(X, 1, 1e6)    # effectively text alone
print(f"{len(types)} types, {len(R)} reference and {len(X)} test photos")
print(f"chosen on references (leave-one-out): k={best[0]} w={best[1]}  LOO top-1 {loo[best][0]:.1%}")
print(f"TEST: top-1 {t1:.1%}  top-5 {t5:.1%}   |  text alone: top-1 {text_only[0]:.1%} top-5 {text_only[1]:.1%}")
# ---- calibration for the page's two warnings, from LOO on the references (not the test photos)
k, w = best
def detail(q, exclude=None, drop_type=None):
    sims = RV @ q
    if exclude is not None: sims = sims.copy(); sims[exclude] = -9
    if drop_type is not None: sims = sims.copy(); sims[RL == drop_type] = -9
    s = np.array([np.sort(sims[RL == c])[-k:].mean() for c in range(len(types))]) + w * (TV @ q)
    if drop_type is not None: s[drop_type] = -9
    o = np.argsort(-s); return o, s[o[0]] - s[o[1]], sims[RL == o[0]].max()
known = [(detail(q, exclude=i), types.index(t)) for i, (t, q) in enumerate(R)]
unknown = [detail(q, drop_type=types.index(t))[2] for t, q in R]   # photo of a type the tool doesn't know
best_ok = np.array([b for (o, g, b), c in known if o[0] == c]); best_bad = np.array([b for (o, g, b), c in known if o[0] != c])
gaps = np.array([g for (o, g, b), c in known]); right = np.array([o[0] == c for (o, g, b), c in known])
unk = np.array(unknown)
print("best reference cosine  correct:", np.percentile(best_ok, [10, 25, 50]).round(3), " wrong:", np.percentile(best_bad, [25, 50, 75]).round(3), " unknown type:", np.percentile(unk, [50, 75, 90]).round(3))
for th in [0.6, 0.65, 0.7, 0.72, 0.75, 0.78, 0.8]:
    print(f"  weak if best < {th}: flags {np.mean(best_ok < th):.0%} of correct, {np.mean(best_bad < th):.0%} of wrong, {np.mean(unk < th):.0%} of unknown-type photos")
for th in [0.005, 0.01, 0.02, 0.03, 0.05]:
    m = gaps < th; print(f"  close if gap < {th}: {m.mean():.0%} of photos, error rate {1 - right[m].mean():.0%} vs {1 - right[~m].mean():.0%} otherwise")
CLOSE = 0.01      # chosen on the reference LOO numbers above: a third of photos, about two in three wrong
tg = []; 
for t, q in X:
    o, g, b = detail(q); tg.append((g < CLOSE, o[0] == types.index(t)))
tg = np.array(tg, dtype=bool)
close_err, clear_err, close_share = 1 - tg[tg[:, 0], 1].mean(), 1 - tg[~tg[:, 0], 1].mean(), tg[:, 0].mean()
print(f"TEST close-call warning (gap < {CLOSE}): shown for {close_share:.0%}; first pick wrong {close_err:.0%} when shown, {clear_err:.0%} when not")
json.dump({"close_gap": CLOSE, "close_share": close_share, "close_err": close_err, "clear_err": clear_err, "k": best[0], "w": best[1], "types": types, "n_ref": len(R), "n_test": len(X), "test_top1": t1, "test_top5": t5,
           "text_only_top1": text_only[0], "text_only_top5": text_only[1]}, open("build/eval.json", "w"), indent=1)
