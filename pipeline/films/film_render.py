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


SFX = {"paper": sfx_paper, "stamp": sfx_stamp, "pop": reel.sfx_pop, "tick": reel.sfx_tick,
       "whoosh": lambda: reel.sfx_whoosh(dur=0.3), "riser": lambda: reel.sfx_riser(dur=0.8)}


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main(html, spec_path, out):
    spec = json.load(open(spec_path))
    x = reel.load_audio(spec["vo"], spec.get("vo_speed", 1.08))
    segs = reel.split_vo(x, len(spec["weights"]), spec["weights"])
    hold = spec.get("hold", 0.35)
    beats, t = [], 0.0
    if "plan" in spec:
        plan = spec["plan"]
        use = [p.get("seg") for p in plan[:-1]] + [plan[-1]["seg"]]
        for p in plan[:-1]:
            if "seg" in p:
                d = len(segs[p["seg"]]) / SR + p.get("hold", hold) + 0.15
                beats.append(dict(t0=t, dur=d, vo=len(segs[p["seg"]]) / SR, **{k: v for k, v in p.items() if k not in ("seg",)}))
            else:
                d = p["gap"]
                beats.append(dict(t0=t, dur=d, vo=0, **p))
            t += d
        end_extra = {k: v for k, v in plan[-1].items() if k != "seg"}
    else:
        use = spec["use_segments"]
        for i in use[:-1]:
            d = len(segs[i]) / SR + hold + 0.15
            beats.append(dict(t0=t, dur=d, vo=len(segs[i]) / SR)); t += d
        end_extra = {}
    end_t0 = t; end_dur = max(2.6, len(segs[use[-1]]) / SR + 1.6)
    total = end_t0 + end_dur
    page_spec = dict(beats=beats, end_t0=end_t0, total=total, end=end_extra)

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
    for b, i in zip(beats, use[:-1]):
        if i is not None:
            reel.add(audio, segs[i], b["t0"] + 0.12, 1.0)
    reel.add(audio, segs[use[-1]], end_t0 + 0.5, 1.0)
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
