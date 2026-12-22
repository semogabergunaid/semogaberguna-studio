"""1 frame/s contact sheet with safe-zone box: python3 sheet.py <mp4> <out.jpg> [cols]"""
import subprocess, sys, glob, os, tempfile
from PIL import Image, ImageDraw
mp4, out = sys.argv[1], sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 9
d = tempfile.mkdtemp()
subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', mp4, '-vf', 'fps=1,scale=180:320', f'{d}/f%03d.png'])
fs = sorted(glob.glob(d + '/f*.png')); rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * 180, rows * 320), 'black')
for i, f in enumerate(fs):
    im = Image.open(f); dr = ImageDraw.Draw(im)
    dr.rectangle([72 / 6, 260 / 6, 920 / 6, 1440 / 6], outline=(255, 0, 255)); dr.text((3, 3), f'{i}s', fill=(0, 255, 0))
    S.paste(im, ((i % cols) * 180, (i // cols) * 320))
S.save(out, quality=82)
