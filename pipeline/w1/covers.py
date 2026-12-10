import json, os, functools, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image
C = {
 "r8-myth-school": dict(kick="FACT OR MYTH?", title="SCHOOL<br>LIED", sub="4 things you still believe", img="greatwall.jpg"),
 "r1-ladder-animals": dict(kick="1% VS 99%", title="99%<br>FAIL", sub="Level 3 of this animal quiz", img="octopus2.jpg"),
 "r9-wcf-quickfire": dict(kick="WHICH CAME FIRST?", title="4<br>ROUNDS", sub="Sharks or trees?", img="shark.jpg"),
 "r2-wcf-mammoth": dict(kick="WHICH CAME FIRST?", title="PYRAMID<br>OR<br>MAMMOTH", sub="Most people get this backwards", img="mammoth.jpg", size=170),
 "r10-real-fake": dict(kick="REAL OR FAKE?", title="3 REAL<br>1 FAKE", sub="Can you spot it?", img="pluto.jpg", theme="silver"),
 "r3-mandela": dict(kick="MANDELA EFFECT", title="YOUR<br>MEMORY<br>LIES", sub="3 rounds. Be honest.", img="monocle.jpg", size=190),
 "r13-tf-geo": dict(kick="TRUE OR FALSE?", title="YOUR MAP<br>IS WRONG", sub="Geography test", img="africa.jpg", theme="silver", size=170),
 "r4-lie-cinema": dict(kick="SPOT THE LIE", title="MOVIE<br>SECRETS", sub="2 true. 1 lie.", img="shark.jpg"),
 "r12-mandela-quotes": dict(kick="MANDELA EFFECT", title="NOBODY<br>SAID<br>THIS", sub="Famous quotes you got wrong", img="apollo13.jpg", size=190),
 "r5-wcf-oxford": dict(kick="WHICH CAME FIRST?", title="OXFORD<br>OR<br>AZTEC", sub="One is 200+ years older", img="oxford.jpg", size=180),
 "r11-lie-nostalgia": dict(kick="SPOT THE LIE", title="NOKIA<br>KIDS", sub="One of these is a lie", img="oldphone.jpg"),
 "r6-ladder-geo": dict(kick="1% VS 99%", title="ONLY 1%<br>PASS", sub="Geography: 3 levels", img="moon.jpg", theme="silver", size=190),
 "r7-lie-history": dict(kick="SPOT THE LIE", title="HISTORY<br>LIED", sub="Most people pick wrong", img="bicorne.jpg"),
 "r14-week-exam": dict(kick="WEEK 1 EXAM", title="FINAL<br>EXAM", sub="5 questions. No googling.", img="koala.jpg"),
}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
os.makedirs('covers', exist_ok=True)
httpd = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory="/home/claude/sb/films"))
threading.Thread(target=httpd.serve_forever, daemon=True).start()
pw = sync_playwright().start(); br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)
pg = br.new_page(viewport={"width": 1080, "height": 1920})
pg.goto(f"http://127.0.0.1:{httpd.server_address[1]}/sb/cover.html")
for k, d in C.items():
    pg.evaluate(f"window.show({json.dumps(d)})"); pg.wait_for_timeout(150)
    pg.screenshot(path=f'covers/{k}.png'); Image.open(f'covers/{k}.png').convert('RGB').save(f'covers/{k}.jpg', quality=90)
br.close(); pw.stop(); httpd.shutdown()
ims=[Image.open(f'covers/{k}.jpg').resize((216,384)) for k in C]
s=Image.new('RGB',(216*7,384*2)); [s.paste(im,((i%7)*216,(i//7)*384)) for i,im in enumerate(ims)]; s.save('covers/sheet.jpg',quality=85)
print('ok')
