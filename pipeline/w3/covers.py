"""Week-3 covers (1080x1920 JPEG) -> ../../covers/w3/<id>.jpg + sheet.jpg. Run from pipeline/w3."""
import json, os, functools, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); FILMS = os.path.join(HERE, '..', 'films'); OUT = os.path.join(HERE, '..', '..', 'covers', 'w3')
C = {
 "w3-01-rf-xmaseve": dict(kick="REAL OR FAKE?", title="BIGGEST<br>MOON<br>OF 2026?", sub="Christmas Eve edition", img="w3_fullmoon.jpg", size=170),
 "w3-02-lie-xmasmovies": dict(kick="SPOT THE LIE", title="ONE<br>IS A<br>LIE", sub="Home Alone. Grinch. Elf.", img="w3_homealone_house.jpg", size=190),
 "w3-03-mandela-movies-p1": dict(kick="MISQUOTES · PART 1", title="YOU SAID<br>IT<br>WRONG", sub="Jaws. Forrest Gump.", img="shark.jpg", size=180),
 "w3-04-mandela-movies-p2": dict(kick="MISQUOTES · PART 2", title="NEVER<br>SAID<br>IT", sub="Star Trek. Oz.", img="w3_starfield.jpg", size=200),
 "w3-05-rf-animals": dict(kick="REAL OR FAKE?", title="WATER<br>IN THE<br>HUMP?", sub="Animal edition", img="w3_camel.jpg", theme="silver", size=180),
 "w3-06-lie-history-p1": dict(kick="HISTORY MYTHS · PART 1", title="SCHOOL<br>LIED", sub="Einstein. Eiffel. Rome.", img="w3_eiffel_build.jpg", size=210),
 "w3-07-lie-history-p2": dict(kick="HISTORY MYTHS · PART 2", title="THE<br>EXPLORER<br>MYTH", sub="One of these is a lie", img="w3_santamaria.jpg", size=170),
 "w3-08-rf-xmasfood": dict(kick="REAL OR FAKE?", title="BLAME<br>THE<br>TURKEY?", sub="Christmas dinner myths", img="w3_turkey_roast.jpg", size=180),
 "w3-09-tf-science-p1": dict(kick="TRUE OR FALSE? · PART 1", title="NEVER<br>TWICE?", sub="School science myths", img="w3_lightning.jpg", theme="silver", size=210),
 "w3-10-tf-science-p2": dict(kick="TRUE OR FALSE? · PART 2", title="THE HAT<br>MYTH", sub="Winter science", img="w3_beanie.jpg", theme="silver", size=200),
 "w3-11-ladder-geo": dict(kick="CAN YOU PASS LEVEL 3?", title="YOUR<br>MAP<br>LIES", sub="Only 1% get all three", img="w3_mercator.jpg", theme="silver", size=200),
 "w3-12-rf-newyear-p1": dict(kick="NEW YEAR · PART 1", title="12<br>GRAPES?", sub="Real or fake?", img="w3_grapes.jpg", size=220),
 "w3-13-rf-newyear-p2": dict(kick="NEW YEAR · PART 2", title="108<br>BELLS?", sub="The one nobody believes", img="w3_temple_bell.jpg", size=220),
 "w3-14-lie-inventions": dict(kick="SPOT THE LIE", title="NOT<br>NASA?", sub="Velcro. Bubble wrap. Microwave.", img="w3_burdock.jpg", size=220),
 "w3-15-rf-body-p1": dict(kick="YOUR BODY · PART 1", title="YOU<br>GLOW?", sub="Real or fake?", img="w3_silhouette.jpg", theme="silver", size=220),
 "w3-16-rf-body-p2": dict(kick="YOUR BODY · PART 2", title="THICKER<br>HAIR?", sub="The shaving myth", img="w3_razor.jpg", theme="silver", size=190),
 "w3-17-rf-space": dict(kick="REAL OR FAKE?", title="THE SUN<br>ISN'T<br>YELLOW?", sub="You've drawn it wrong", img="w3_sunwhite.jpg", theme="silver", size=170),
 "w3-18-mandela-history-p1": dict(kick="NEVER SAID · PART 1", title="LET THEM<br>EAT<br>CAKE?", sub="Famous lines, no proof", img="w3_versailles.jpg", size=170),
 "w3-19-mandela-history-p2": dict(kick="NEVER SAID · PART 2", title="NOT THE<br>MONSTER", sub="Frankenstein. Darwin.", img="w3_frankenstein.jpg", size=180),
 "w3-20-rf-dinos": dict(kick="REAL OR FAKE?", title="NOT A<br>DINOSAUR?", sub="Movies got it wrong", img="w3_trex_skel.jpg", size=180),
 "w3-21-lie-nye": dict(kick="NEW YEAR'S EVE", title="SPOT<br>THE LIE", sub="Champagne. Fireworks. Kiribati.", img="w3_fireworks.jpg", size=200),
}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
os.makedirs(OUT, exist_ok=True)
httpd = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=FILMS))
threading.Thread(target=httpd.serve_forever, daemon=True).start()
pw = sync_playwright().start(); br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)
pg = br.new_page(viewport={"width": 1080, "height": 1920})
pg.goto(f"http://127.0.0.1:{httpd.server_address[1]}/sb/cover.html")
for k, d in C.items():
    pg.evaluate(f"window.show({json.dumps(d)})"); pg.wait_for_timeout(250)
    pg.screenshot(path=f'/tmp/{k}.png'); Image.open(f'/tmp/{k}.png').convert('RGB').save(f'{OUT}/{k}.jpg', quality=88)
br.close(); pw.stop(); httpd.shutdown()
ims = [Image.open(f'{OUT}/{k}.jpg').resize((216, 384)) for k in C]
s = Image.new('RGB', (216 * 7, 384 * 3)); [s.paste(im, ((i % 7) * 216, (i // 7) * 384)) for i, im in enumerate(ims)]; s.save(f'{OUT}/sheet.jpg', quality=85)
print('ok', len(C))
