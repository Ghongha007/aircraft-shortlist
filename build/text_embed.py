"""Text side of the shortlist: SigLIP text embeddings for each type (prompt ensemble), computed offline.
Text needs no image resizing, so Python and the browser model agree here."""
import json, numpy as np, onnxruntime as ort
from tokenizers import Tokenizer
TEMPLATES = ["a photo of a {name}, a {role}.", "a photo of the {name} {role}.", "a {name} in flight.", "a {name} on the ground.", "a {name}."]
tok = Tokenizer.from_file("model/tokenizer.json")
sess = ort.InferenceSession("model/text_model_quantized.onnx", providers=["CPUExecutionProvider"])
def embed(texts):
    ids = []
    for t in texts:
        e = tok.encode(t.lower()).ids[:64]                    # SigLIP: lowercase, pad with </s> (id 1) to 64
        ids.append(e + [1] * (64 - len(e)))
    v = sess.run(["pooler_output"], {"input_ids": np.array(ids, dtype=np.int64)})[0]
    return v / np.linalg.norm(v, axis=1, keepdims=True)
M = json.load(open("types_meta.json"))
out = {}
for o in M:
    v = embed([t.format(name=o["name"], role=o["role"]) for t in TEMPLATES]).mean(0)
    out[o["short"]] = (v / np.linalg.norm(v)).astype(np.float32).tolist()
json.dump({"templates": TEMPLATES, "model": "Xenova/siglip-base-patch16-224@" + open("model/REVISION").read().strip(), "embeddings": out}, open("build/text_emb.json", "w"))
V = np.array(list(out.values())); S = V @ V.T; np.fill_diagonal(S, -1)
names = list(out); i, j = np.unravel_index(S.argmax(), S.shape)
print(len(out), "types; most similar pair:", names[i], names[j], round(float(S[i, j]), 3))
