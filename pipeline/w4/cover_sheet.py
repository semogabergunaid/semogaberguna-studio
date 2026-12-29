"""All 21 week-4 covers in slot order (new ones from covers/w4, re-slotted ones from covers/w3) -> covers/w4/sheet.jpg. Run from repo root."""
import json
from PIL import Image, ImageDraw
items = json.load(open('pipeline/w4/items.json')); reuse = json.load(open('pipeline/w4/reuse.json'))
rows = [(i['id'], i['slot'], f"covers/w4/{i['id']}.jpg") for i in items] + [(k, v['slot'], f"covers/w3/{v['from']}.jpg") for k, v in reuse.items()]
rows.sort(key=lambda r: r[1])
W, H = 216, 384
s = Image.new('RGB', (W * 7, (H + 26) * 3), (8, 7, 6)); d = ImageDraw.Draw(s)
for n, (k, slot, p) in enumerate(rows):
    x, y = (n % 7) * W, (n // 7) * (H + 26)
    s.paste(Image.open(p).convert('RGB').resize((W, H)), (x, y))
    d.text((x + 4, y + H + 4), f"{slot[5:10]} {slot[11:16]}  {k[:5]}", fill=(240, 190, 60))
s.save('covers/w4/sheet.jpg', quality=85); print(len(rows))
