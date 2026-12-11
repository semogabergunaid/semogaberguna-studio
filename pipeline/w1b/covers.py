import json, os, functools, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image
C = {
 "r2-wcf-mammoth": dict(kick="WHICH CAME FIRST?", title="PYRAMID<br>OR<br>MAMMOTH", sub="Most people get this backwards", img="mammoth.jpg", size=170),
 "r10a-real-fake-p1": dict(kick="REAL OR FAKE? · PART 1", title="REAL<br>OR<br>FAKE?", sub="Wombats. Venus. Be honest.", img="wombat.jpg", theme="silver", size=180),
 "r10b-real-fake-p2": dict(kick="REAL OR FAKE? · PART 2", title="HARDER<br>ROUND", sub="Russia vs Pluto", img="pluto.jpg", theme="silver", size=180),
 "r3a-mandela-p1": dict(kick="MANDELA EFFECT · PART 1", title="YOUR<br>MEMORY<br>LIES", sub="Monocle? Mirror?", img="monocle.jpg", size=190),
 "r3b-mandela-p2": dict(kick="MANDELA EFFECT · PART 2", title="EIN<br>OR<br>AIN?", sub="The one everyone gets wrong", img="oldbooks.jpg", size=200),
 "r13a-tf-geo-p1": dict(kick="TRUE OR FALSE? · PART 1", title="YOUR MAP<br>IS WRONG", sub="Reno vs Los Angeles", img="reno.jpg", theme="silver", size=170),
 "r13b-tf-geo-p2": dict(kick="TRUE OR FALSE? · PART 2", title="BIGGEST<br>MAP LIE", sub="Everest. Africa.", img="africa.jpg", theme="silver", size=170),
 "r4-lie-cinema": dict(kick="SPOT THE LIE", title="MOVIE<br>SECRETS", sub="2 true. 1 lie.", img="shark.jpg"),
 "r12a-quotes-p1": dict(kick="MANDELA EFFECT · PART 1", title="NOBODY<br>SAID<br>THIS", sub="Quotes you got wrong", img="moon.jpg", size=190),
 "r12b-quotes-p2": dict(kick="MANDELA EFFECT · PART 2", title="HOUSTON...", sub="NASA's most misquoted line", img="apollo13.jpg", size=170),
 "r11-lie-nostalgia": dict(kick="SPOT THE LIE", title="NOKIA<br>KIDS", sub="One of these is a lie", img="oldphone.jpg"),
 "r6-ladder-geo": dict(kick="1% VS 99%", title="ONLY 1%<br>PASS", sub="Geography: 3 levels", img="moon.jpg", theme="silver", size=190),
 "r7-lie-history": dict(kick="SPOT THE LIE", title="HISTORY<br>LIED", sub="Most people pick wrong", img="bicorne.jpg"),
 "r14a-exam-p1": dict(kick="WEEK 1 EXAM · PART 1", title="FINAL<br>EXAM", sub="No googling.", img="koala.jpg"),
 "r14b-exam-p2": dict(kick="WEEK 1 EXAM · PART 2", title="FINAL<br>EXAM", sub="Questions 4 and 5", img="mammoth.jpg"),
}
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
os.makedirs('/home/claude/sb/sbw1b/covers', exist_ok=True)
httpd = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory="/home/claude/sb/films"))
threading.Thread(target=httpd.serve_forever, daemon=True).start()
pw = sync_playwright().start(); br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)
pg = br.new_page(viewport={"width": 1080, "height": 1920})
pg.goto(f"http://127.0.0.1:{httpd.server_address[1]}/sb/cover.html")
for k, d in C.items():
    pg.evaluate(f"window.show({json.dumps(d)})"); pg.wait_for_timeout(150)
    pg.screenshot(path=f'/home/claude/sb/sbw1b/covers/{k}.png'); Image.open(f'/home/claude/sb/sbw1b/covers/{k}.png').convert('RGB').save(f'/home/claude/sb/sbw1b/covers/{k}.jpg', quality=90)
br.close(); pw.stop(); httpd.shutdown()
ims=[Image.open(f'/home/claude/sb/sbw1b/covers/{k}.jpg').resize((216,384)) for k in C]
s=Image.new('RGB',(216*8,384*2)); [s.paste(im,((i%8)*216,(i//8)*384)) for i,im in enumerate(ims)]; s.save('/home/claude/sb/sbw1b/covers/sheet.jpg',quality=85)
print('ok')
