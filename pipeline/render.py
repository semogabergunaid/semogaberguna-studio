"""Stand-in for reel.py's legacy still-image helpers (the original render.py was never committed).
film_render2.py only needs reel.py's audio helpers (SR, sfx_*, drone, load_audio, trim, add); these keep reel.py importable.
Setup: cp pipeline/reel.py pipeline/render.py /home/claude/sb/"""
from PIL import Image, ImageFont
SILVER = [(0, (255, 255, 255)), (1, (94, 100, 109))]
GOLD = [(0, (252, 228, 150)), (1, (150, 100, 14))]
BLOOD, GREY, BLACK = (199, 20, 42), (128, 128, 128), (7, 6, 5)
HANDLE, CTA = '@stillbelieve.daily', 'FOLLOW'
def font(size): return ImageFont.load_default(size)
def grad_strip(stops, h): return Image.new('RGB', (1, h), stops[0][1])
tokens = wlen = wrap = cover_fit = None
