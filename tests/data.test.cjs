// node --test tests/   Checks the generated data and the scoring, without a browser or the model.
const test = require("node:test"), assert = require("node:assert"), fs = require("node:fs"), path = require("node:path"), vm = require("node:vm");
const root = path.join(__dirname, ".."), ctx = { window: {}, globalThis: {} };
ctx.globalThis = ctx.window; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(root, "data.js"), "utf8"), ctx);
vm.runInContext(fs.readFileSync(path.join(root, "embed.js"), "utf8"), ctx);
const D = ctx.window.AS_DATA, AS = ctx.window.AS;
const buf = (b) => Buffer.from(b, "base64"), f32 = (b) => { const u = buf(b); return new Float32Array(u.buffer, u.byteOffset, u.length / 4); };
const T = { TEXT: f32(D.text), Q: new Int8Array(buf(D.refs.q)), SCALE: f32(D.refs.scale) };
const OK_LICENSES = /^(Public domain|PD|CC0|CC BY(-SA)? [0-9.]+|CC BY(-SA)?|OGL|Open Government Licence)/i;

test("table sizes agree", () => {
  assert.strictEqual(T.TEXT.length, D.types.length * D.dim);
  assert.strictEqual(T.Q.length, D.refs.label.length * D.dim);
  assert.strictEqual(T.SCALE.length, D.refs.label.length);
  assert.strictEqual(D.credits.length, D.refs.label.length);
  D.types.forEach((t, c) => assert.ok(D.refs.label.filter((l) => l === c).length >= D.params.k, `${t.short} has too few reference photos`));
});

test("every type has a credited, openly licensed display photo", () => {
  for (const t of D.types) {
    assert.match(t.photo.src, /^data:image\/jpeg;base64,/);
    assert.ok(t.photo.author, `${t.short}: no author`);
    assert.ok(t.photo.title, `${t.short}: no title`);
    assert.match(t.photo.page, /^https:\/\/commons\.wikimedia\.org\//, `${t.short}: page`);
    assert.match(t.photo.license, OK_LICENSES, `${t.short}: licence ${t.photo.license}`);
  }
  for (const c of D.credits) { assert.match(c.license, OK_LICENSES, `${c.title}: licence ${c.license}`); assert.ok(c.author, `${c.title}: no author`); }
});

test("manual notes are either shown in full or withheld", () => {
  for (const t of D.types) {
    if (!t.manual) continue;
    assert.ok(t.manual.figure, `${t.short}: figure`);
    if (!t.manual.withheld) assert.ok(t.manual.wings && t.manual.engines && t.manual.fuselage && t.manual.tail, `${t.short}: WEFT`);
  }
});

test("scores are sorted and cover every type once", () => {
  const q = new Float32Array(D.dim); q[0] = 1;
  const r = AS.rank(D, q, T);
  assert.strictEqual(r.length, D.types.length);
  assert.deepStrictEqual([...new Set(r.map((x) => x.c))].length, D.types.length);
  for (let i = 1; i < r.length; i++) assert.ok(r[i - 1].score >= r[i].score);
});

test("a reference photo's own numbers rank its type first", () => {
  // Sanity check of the int8 tables and the scoring, not an accuracy measure (the photo is in the references).
  let first = 0, n = 0;
  for (let c = 0; c < D.types.length; c++) {
    const r0 = D.refs.label.indexOf(c), q = new Float32Array(D.dim);
    for (let d = 0; d < D.dim; d++) q[d] = T.Q[r0 * D.dim + d] * T.SCALE[r0];
    const norm = Math.hypot(...q); for (let d = 0; d < D.dim; d++) q[d] /= norm;
    first += AS.rank(D, q, T)[0].c === c; n++;
  }
  assert.ok(first / n >= 0.9, `only ${first} of ${n}`);
});

test("measured accuracy is recorded and plausible", () => {
  const e = D.eval;
  assert.ok(e.n_test >= 100 && e.test_top1 > e.text_only_top1 && e.test_top5 >= e.test_top1);
  assert.ok(e.close_err > e.clear_err, "a close call should be more often wrong");
});
