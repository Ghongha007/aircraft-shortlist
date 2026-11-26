"""README picture: every type's reference photo in one grid, plus a credits list. Reads data.js; writes assets/types.jpg
and assets/types-credits.md.   python3 build/make_grid.py [font.ttf]"""
import base64, io, json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
s = open(os.path.join(ROOT, "data.js"), encoding="utf-8").read()
D = json.loads(s[s.index("=") + 1:].rstrip().rstrip(";"))
FONT = sys.argv[1] if len(sys.argv) > 1 else None
font = lambda n: ImageFont.truetype(FONT, n) if FONT else ImageFont.load_default()
COLS, TW, TH, LH, GAP = 6, 240, 160, 30, 4
types = D["types"]; rows = (len(types) + 1 + COLS - 1) // COLS
W, H = COLS * TW + (COLS + 1) * GAP, rows * (TH + LH) + (rows + 1) * GAP
img = Image.new("RGB", (W, H), "#0b0f14"); d = ImageDraw.Draw(img)
for i, t in enumerate(types):
    x, y = GAP + (i % COLS) * (TW + GAP), GAP + (i // COLS) * (TH + LH + GAP)
    ph = Image.open(io.BytesIO(base64.b64decode(t["photo"]["src"].split(",", 1)[1]))).convert("RGB")
    fit = ImageOps.fit if ph.width / ph.height > 1.3 else lambda im, size, m: ImageOps.pad(im, size, m, color="#0b0f14")   # tall photos: whole, not cropped
    img.paste(fit(ph, (TW, TH), Image.LANCZOS), (x, y))
    d.rectangle([x, y + TH, x + TW - 1, y + TH + LH - 1], fill="#141b23")
    d.text((x + 10, y + TH + LH / 2), f"{i + 1}  {t['short']}", font=font(17), fill="#ffb547", anchor="lm")
x, y = GAP + (len(types) % COLS) * (TW + GAP), GAP + (len(types) // COLS) * (TH + LH + GAP)
d.rectangle([x, y, x + TW - 1, y + TH + LH - 1], fill="#141b23", outline="#ffb547")
d.text((x + TW / 2, y + 70), str(len(types)), font=font(56), fill="#ffb547", anchor="mm")
d.text((x + TW / 2, y + 120), "types", font=font(20), fill="#e8eef3", anchor="mm")
d.text((x + TW / 2, y + 150), "photos: Wikimedia Commons", font=font(14), fill="#8a99a6", anchor="mm")
img.save(os.path.join(ROOT, "assets", "types.jpg"), quality=82, optimize=True, progressive=True)
lines = ["Numbers match the grid. Photos resized and cropped; each keeps its own licence.", ""]
for i, t in enumerate(types):
    p = t["photo"]; lic = f"[{p['license']}]({p['license_url']})" if p.get("license_url") else p["license"]
    lines.append(f"{i + 1}. **{t['short']}**: [{p['title']}]({p['page']}) by {p['author']}, {lic}")
open(os.path.join(ROOT, "assets", "types-credits.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"assets/types.jpg {W}x{H}, {os.path.getsize(os.path.join(ROOT, 'assets', 'types.jpg')) // 1024} KB")
