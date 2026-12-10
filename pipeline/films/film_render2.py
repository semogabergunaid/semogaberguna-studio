"""Render film HTML (timeline GSAP yang di-seek frame demi frame, prinsip HyperFrames/OneTake) + VO + SFX.
python3 film_render.py <film.html> <spec.json> <out.mp4>
"""
import io, json, os, sys, subprocess, threading, functools, http.server, socketserver, wave
import numpy as np
sys.path.insert(0, "/home/claude/sb")
import reel
from playwright.sync_api import sync_playwright

SR, FPS = reel.SR, 30
HERE = os.path.dirname(os.path.abspath(__file__))


def sfx_paper(dur=0.22):
    n = int(SR * dur); x = np.random.default_rng(3).normal(0, 1, n).astype(np.float32)
    x = np.convolve(x, np.ones(6) / 6, "same")
    env = np.exp(-np.linspace(0, 6, n)) * np.minimum(1, np.linspace(0, 30, n))
    return x * env * 0.5


def sfx_stamp():
    n = int(SR * 0.45); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (90 - 50 * t) * t) * np.exp(-t * 9)
    click = np.random.default_rng(5).normal(0, 1, n) * np.exp(-t * 80) * 0.6
    return (body + click).astype(np.float32) * 0.9


def sfx_ding():
    n = int(SR * 1.2); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(1318.5, .5, 3), (1975.5, .3, 4.5), (2637, .15, 6), (659.3, .25, 2.5)])
    return (x * np.minimum(1, t * 400)).astype(np.float32)


def sfx_buzz():
    n = int(SR * 0.5); t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * 110 * t)) * .5 + np.sin(2 * np.pi * 220 * t) * .3
    x = np.convolve(x, np.ones(12) / 12, "same")
    return (x * np.exp(-t * 3) * np.minimum(1, t * 200)).astype(np.float32) * .7


def sfx_type():
    n = int(SR * 0.04); t = np.arange(n) / SR
    return (np.random.default_rng(11).normal(0, 1, n) * np.exp(-t * 160)).astype(np.float32) * .6


def sfx_glitch():
    n = int(SR * 0.18); r = np.random.default_rng(13)
    x = r.normal(0, 1, n); x = np.repeat(x[::40], 40)[:n]
    return (x * np.hanning(n)).astype(np.float32) * .5


def sfx_boomlow():
    n = int(SR * 1.4); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * (55 - 20 * t) * t) * np.exp(-t * 2.5) * np.minimum(1, t * 300)).astype(np.float32)


SFX = {"paper": sfx_paper, "stamp": sfx_stamp, "pop": reel.sfx_pop, "tick": reel.sfx_tick,
       "whoosh": lambda: reel.sfx_whoosh(dur=0.3), "riser": lambda: reel.sfx_riser(dur=0.8), "ding": sfx_ding, "buzz": sfx_buzz, "type": sfx_type, "glitch": sfx_glitch, "low": sfx_boomlow}


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main(html, spec_path, out):
    spec = json.load(open(spec_path))
    sp = spec.get("speed", 1.04)
    segs = [reel.load_audio(os.path.join(spec["vo_dir"], f"{spec['prefix']}-{i:02d}.mp3"), sp)
            for i in range(spec["n_segs"])]
    segs = [reel.trim(x, 0.01) if hasattr(reel, "trim") else x for x in segs]
    hold = spec.get("hold", 0.3)
    beats, t = [], 0.0
    plan = spec["plan"]
    for p in plan:
        if "seg" in p:
            d = len(segs[p["seg"]]) / SR + p.get("hold", hold) + 0.12
            beats.append(dict(t0=t, dur=d, vo=len(segs[p["seg"]]) / SR, **p))
        else:
            beats.append(dict(t0=t, dur=p["gap"], vo=0, **p))
        t += beats[-1]["dur"]
    end_extra = dict(spec["end"]); end_seg = end_extra["seg"]
    end_t0 = t; end_dur = len(segs[end_seg]) / SR + 1.4
    total = end_t0 + end_dur
    use = [b.get("seg") for b in beats] + [end_seg]
    beats_for_audio = beats
    page_spec = dict(beats=beats, end_t0=end_t0, total=total, end=end_extra, theme=spec.get("theme", "gold"), meta=spec.get("meta", {}),
                     clips={d: len(os.listdir(os.path.join(HERE, "sb/media", d))) for d in os.listdir(os.path.join(HERE, "sb/media")) if d.startswith("c_")})

    handler = functools.partial(Q, directory=HERE)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    pw = sync_playwright().start()
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True,
                            args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = br.new_page(viewport={"width": 1080, "height": 1920})
    pg.add_init_script(f"window.SPEC = {json.dumps(page_spec)};")
    pg.goto(f"http://127.0.0.1:{httpd.server_address[1]}/{os.path.relpath(html, HERE)}")
    pg.wait_for_function("window.__ready === true", timeout=60000)
    sfx_list = pg.evaluate("window.SFX || []")

    if os.environ.get("STILLS"):
        n = int(os.environ["STILLS"]); shots = []
        for k in range(n):
            tt = total * (k + .5) / n
            pg.evaluate(f"window.__seek({tt:.4f})")
            shots.append(pg.screenshot(type="png"))
        br.close(); pw.stop(); httpd.shutdown()
        from PIL import Image, ImageDraw
        ims = [Image.open(io.BytesIO(b)).convert("RGB").resize((360, 640)) for b in shots]
        cols = 6; rows = (n + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 360, rows * 640), "black")
        for k, im in enumerate(ims):
            d = ImageDraw.Draw(im)
            d.rectangle([72 / 3, 260 / 3, 920 / 3, 1440 / 3], outline=(255, 0, 255))
            d.text((6, 6), f"{total * (k + .5) / n:.1f}s", fill=(0, 255, 0))
            sheet.paste(im, ((k % cols) * 360, (k // cols) * 640))
        sheet.save(out); print(out, f"{total:.1f}s"); return
    tmpv = out + ".v.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg",
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmpv],
                          stdin=subprocess.PIPE)
    nf = int(round(total * FPS))
    for k in range(nf):
        pg.evaluate(f"window.__seek({k / FPS:.5f})")
        ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
    ff.stdin.close(); ff.wait(); br.close(); pw.stop(); httpd.shutdown()

    audio = np.zeros(int(total * SR) + SR, np.float32)
    if spec.get("bed", True):
        d = reel.drone(total); audio[:len(d)] += d * spec.get("bed_gain", 0.8)
    for b in beats:
        if b.get("seg") is not None:
            reel.add(audio, segs[b["seg"]], b["t0"] + 0.08, 1.0)
    reel.add(audio, segs[end_seg], end_t0 + 0.45, 1.0)
    for s in sfx_list:
        if s["type"] in SFX and s["t"] >= 0:
            reel.add(audio, SFX[s["type"]](), s["t"], s.get("gain", 0.4))
    audio = audio[:int(total * SR)]
    audio = np.tanh(audio / (np.max(np.abs(audio)) or 1) * 1.3) * 0.9
    wp = out + ".a.wav"
    with wave.open(wp, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmpv, "-i", wp, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(tmpv); os.remove(wp)
    print(out, f"{total:.1f}s", len(sfx_list), "sfx")


if __name__ == "__main__":
    main(*sys.argv[1:4])
