"""Week-4 covers (1080x1920 JPEG) -> ../../covers/w4/<id>.jpg + sheet.jpg. Run from pipeline/w4."""
import json, os, functools, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); FILMS = os.path.join(HERE, '..', 'films'); OUT = os.path.join(HERE, '..', '..', 'covers', 'w4')
C = {
 "w4-02-rf-newyear-world": dict(kick="REAL OR FAKE? · NEW YEAR", title="NOT<br>EVERYONE<br>HITS 2027", sub="A country skipped a whole day", img="w4_samoa.jpg", size=160),
 "w4-05-tf-january": dict(kick="TRUE OR FALSE?", title="THE<br>JANUARY<br>MYTH", sub="Blue Monday. Your 2021 calendar.", img="w4_rainy.jpg", theme="silver", size=180),
 "w4-08-rf-food": dict(kick="REAL OR FAKE?", title="THE<br>CARROT<br>LIE", sub="Your mum was wrong", img="w4_carrots.jpg", size=200),
 "w4-11-rf-perihelion": dict(kick="REAL OR FAKE? · SPACE", title="WINTER<br>BACK-<br>WARDS", sub="Closest to the Sun. Right now.", img="w4_sun.jpg", theme="silver", size=190),
 "w4-12-mandela-sayings-p1": dict(kick="SAYINGS · PART 1", title="YOU SAY<br>IT<br>WRONG", sub="Money. The curious cat.", img="w4_coins.jpg", size=190),
 "w4-13-mandela-sayings-p2": dict(kick="SAYINGS · PART 2", title="PROOF<br>OF THE<br>PUDDING", sub="And Churchill's real line", img="w4_pudding.jpg", size=170),
 "w4-17-rf-animals": dict(kick="REAL OR FAKE?", title="BULLS<br>HATE<br>RED?", sub="Cartoons lied to you", img="w4_bull2.jpg", theme="silver", size=200),
 "w4-20-ladder-geo": dict(kick="CAN YOU PASS LEVEL 3?", title="YOUR<br>MAP<br>LIES", sub="Only 1% get all three", img="w3_mercator.jpg", theme="silver", size=200),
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
