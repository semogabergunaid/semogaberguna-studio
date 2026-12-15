"""Week-2 covers (1080x1920 JPEG) -> ../../covers/w2/<id>.jpg + sheet.jpg. Run from pipeline/w2."""
import json, os, functools, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); FILMS = os.path.join(HERE, '..', 'films'); OUT = os.path.join(HERE, '..', '..', 'covers', 'w2')
C = {
 "w2-01-rf-xmas": dict(kick="REAL OR FAKE?", title="SANTA'S<br>BIGGEST<br>MYTH", sub="Coca-Cola? Be honest.", img="w2_santa_red.jpg", size=180),
 "w2-02-ladder-winter": dict(kick="1% VS 99%", title="ONLY 1%<br>GET IT", sub="When is Earth closest to the Sun?", img="w2_earth_orbit.jpg", theme="silver", size=190),
 "w2-03-lie-movies-p1": dict(kick="MOVIE SECRETS · PART 1", title="SPOT<br>THE LIE", sub="Home Alone. Die Hard. Oz.", img="w2_tinwoodman.jpg", size=200),
 "w2-04-lie-movies-p2": dict(kick="MOVIE SECRETS · PART 2", title="SPOT<br>THE LIE", sub="Psycho's shower scene", img="w2_showerhead.jpg", size=200),
 "w2-05-rf-animals-timer": dict(kick="REAL OR FAKE?", title="BLUE<br>EYES?", sub="Reindeer in winter", img="w2_reindeer_face.jpg", theme="silver", size=210),
 "w2-06-lie-movies-p3": dict(kick="MOVIE SECRETS · PART 3", title="T. REX<br>ROAR?", sub="One of these is a lie", img="w2_trex.jpg", size=200),
 "w2-07-mandela-quotes": dict(kick="MANDELA EFFECT", title="NOBODY<br>SAID<br>THIS", sub="Quotes you get wrong", img="w2_baseball.jpg", size=190),
 "w2-08-ladder-tech": dict(kick="1% VS 99%", title="FIRST<br>TEXT<br>EVER", sub="What did it say?", img="w2_stanford.jpg", theme="silver", size=190),
 "w2-09-tf-xmas-p1": dict(kick="TRUE OR FALSE? · PART 1", title="CHRISTMAS<br>MYTHS", sub="Xmas. The 1647 ban.", img="w2_santa_nast.jpg", size=150),
 "w2-10-tf-xmas-p2": dict(kick="TRUE OR FALSE? · PART 2", title="CHRISTMAS<br>MYTHS", sub="12 days. Poinsettias.", img="w2_poinsettia.jpg", size=150),
 "w2-11-rf-animals-notimer": dict(kick="REAL OR FAKE?", title="CAN THEY<br>JUMP?", sub="No timer. Be quick.", img="w2_elephant.jpg", theme="silver", size=180),
 "w2-12-qf-food-p1": dict(kick="FOOD LIES · PART 1", title="NOT<br>ORANGE", sub="The real carrot colour", img="w2_purplecarrot.jpg", size=210),
 "w2-13-qf-food-p2": dict(kick="FOOD LIES · PART 2", title="SECRET<br>BERRY", sub="Banana or strawberry?", img="w2_bananas.jpg", size=200),
 "w2-14-ladder-body": dict(kick="1% VS 99%", title="PINCH<br>& HUM", sub="Try it now", img="w2_skull_baby.jpg", size=200),
 "w2-15-mf-words-p1": dict(kick="MYTH OR FACT? · PART 1", title="WHAT<br>OK<br>MEANS", sub="Words you say every day", img="w2_letterpress.jpg", theme="silver", size=190),
 "w2-16-mf-words-p2": dict(kick="MYTH OR FACT? · PART 2", title="SOS<br>MEANS?", sub="Not what you think", img="titanic.jpg", theme="silver", size=200),
 "w2-17-ladder-xmas": dict(kick="1% VS 99%", title="SONG<br>IN SPACE", sub="Christmas trivia: 3 levels", img="w2_gemini6.jpg", size=180),
 "w2-18-rf-xmasworld-p1": dict(kick="CHRISTMAS · PART 1", title="KFC<br>FOR<br>XMAS?", sub="Real or fake?", img="w2_tokyo_xmas.jpg", size=190),
 "w2-19-rf-xmasworld-p2": dict(kick="CHRISTMAS · PART 2", title="REAL<br>SILVER?", sub="Tinsel. Reindeer.", img="w2_tinsel.jpg", size=190),
 "w2-20-ladder-geo": dict(kick="1% VS 99%", title="NOT<br>EGYPT", sub="Most pyramids on Earth?", img="w2_meroe.jpg", theme="silver", size=210),
 "w2-21-lie-xmas": dict(kick="SPOT THE LIE", title="ONE<br>IS A<br>LIE", sub="Rudolph. Silent Night. Boston.", img="w2_santa_sleigh.jpg", size=180),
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
