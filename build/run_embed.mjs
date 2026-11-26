// node --experimental-websocket run_embed.mjs PORT URL OUTFILE [EXISTING]  -> embeds photos in Chrome, merges into OUTFILE (JSON)
import fs from "node:fs";
const [port, url, outFile] = process.argv.slice(2);
const prev = fs.existsSync(outFile) ? JSON.parse(fs.readFileSync(outFile, "utf8")) : {};
let ver; for (let i = 0; i < 40 && !ver; i++) { try { ver = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch { await new Promise(r => setTimeout(r, 500)); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const pend = new Map(); ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
const send = (method, params = {}, sessionId) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
const { result: { targetId } } = await send("Target.createTarget", { url: "about:blank", newWindow: true });
const { result: { sessionId: s } } = await send("Target.attachToTarget", { targetId, flatten: true });
await send("Page.enable", {}, s);
await send("Page.addScriptToEvaluateOnNewDocument", { source: `window.__skip = ${JSON.stringify(Object.keys(prev).filter(k => !String(prev[k]).startsWith("ERROR")))};` }, s);
await send("Page.navigate", { url }, s);
const ev = async (x) => (await send("Runtime.evaluate", { expression: x, returnByValue: true }, s)).result?.result?.value;
for (;;) {
  await new Promise(r => setTimeout(r, 3000));
  const st = await ev(`document.getElementById("status").textContent`);
  if (st && st.startsWith("Done")) { console.log(st); break; }
}
const keys = await ev(`Object.keys(window.__emb)`);
for (let i = 0; i < keys.length; i += 100) {
  const chunk = await ev(`JSON.stringify(Object.fromEntries(${JSON.stringify(keys.slice(i, i + 100))}.map(k => [k, window.__emb[k]])))`);
  Object.assign(prev, JSON.parse(chunk));
}
fs.writeFileSync(outFile, JSON.stringify(prev));
console.log("saved", Object.keys(prev).length, "embeddings");
process.exit(0);
