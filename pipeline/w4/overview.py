"""Week-4 overview (21 reels in slot order; re-slotted week-3 reels read from reels/w3) contact sheet: one row per reel, frames at fixed seconds + first-answer second. Run from repo root.
python3 pipeline/w4/overview.py reels/w4 reels/w4/contact-sheet.jpg"""
import json, subprocess, sys, os
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
tl = {**json.load(open('pipeline/w3/timeline.json')), **json.load(open('pipeline/w4/timeline.json'))}
Q = [i for i in json.load(open('stillbelieve/queue.json')) if i['id'].startswith('w4-')]
items = [dict(id=i['id'], src=i.get('reused_from', i['id']), slot=i['slot'], format=i['format'], topic=i['topic']) for i in Q]
W, H, LBL = 135, 240, 230
T = [0.5, 2.5, 4.5, 'A', 10, 14, 18, 'E']
sheet = Image.new('RGB', (LBL + W * len(T), H * len(items)), (8, 7, 6)); d = ImageDraw.Draw(sheet)
for r, it in enumerate(items):
    k = it['src']; mp4 = (f'{src}/{k}.mp4' if k.startswith('w4-') else f'reels/w3/{k}.mp4'); fa = tl[k]['first_answer'] + .8; tot = tl[k]['total']
    d.text((6, r * H + 8), it['id'], fill=(240, 190, 60)); d.text((6, r * H + 80), ('' if k == it['id'] else 'reuse ' + k[:5]), fill=(150, 150, 150)); d.text((6, r * H + 26), it['slot'][5:16].replace('T', ' '), fill=(200, 200, 200))
    d.text((6, r * H + 44), f"{it['format']} · {it['topic']}", fill=(200, 200, 200)); d.text((6, r * H + 62), f"answer {tl[k]['first_answer']}s · {tot:.0f}s", fill=(0, 255, 0))
    for c, t in enumerate(T):
        tt = fa if t == 'A' else (tot - 1.5 if t == 'E' else t)
        f = f'/tmp/ov_{k}_{c}.png'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{tt:.2f}', '-i', mp4, '-frames:v', '1', '-vf', f'scale={W}:{H}', f])
        if os.path.exists(f):
            im = Image.open(f); dr = ImageDraw.Draw(im); dr.rectangle([72 / 8, 260 / 8, 920 / 8, 1440 / 8], outline=(255, 0, 255))
            dr.text((3, 2), f'{tt:.1f}s', fill=(0, 255, 0)); sheet.paste(im, (LBL + c * W, r * H))
sheet.save(out, quality=84); print(out, sheet.size)
