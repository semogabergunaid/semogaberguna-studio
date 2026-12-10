"""Semoga Berguna - mesin reel profesional.
Pakai: python3 reel.py reels/02-sibuk.json
Spec JSON:
{
  "slug": "02-sibuk",
  "assets_dir": "../posts/02",            # relatif ke file JSON
  "beats": [
    {"bg": "hook.jpg", "dur": 2.4, "text": "ANDA BUKAN [SIBUK].", "style": "hook",
     "motion": "punch", "trans": "cut", "vo": "vo-01.mp3"},
    ...
  ],
  "end_dur": 3.0
}
- bg: gambar (.jpg/.png) atau klip video AI (.mp4). Kosong = hitam.
- style: hook (besar, bawah) | body (tengah) | quote (tengah, lebih kecil) | big (1-3 kata raksasa)
- motion: push | pull | pan_l | pan_r | punch | still
- trans (masuk ke beat ini): cut | flash | whip | zoom | dip
- Teks muncul huruf per huruf (mesin tik) sinkron dengan voice-over.
- [kata] = merah, {kata} = emas (glow). Tanpa kilat merah / boom.
- anim per beat atau per reel: type (mesin tik) | kinetic (kata demi kata)
- vo: file voice-over per beat (opsional). Durasi beat otomatis menyesuaikan panjang VO.
"""
import json, os, sys, math, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from render import (font, tokens, wlen, wrap, SILVER, GOLD, BLOOD, GREY, BLACK, HANDLE, CTA,
                    grad_strip, cover_fit)

W, H, FPS, SR = 1080, 1920, 30, 44100
rng = np.random.default_rng(7)


# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(t):
    return 1 - (1 - clamp(t)) ** 3


def ease_back(t, s=1.9):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1


# ---------------- sprites ----------------
def word_sprite(text, stops, fnt, glow=False):
    """RGBA kata dengan gradasi metalik + bayangan (+ glow emas)."""
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = int(d.textlength(text, font=fnt)) + 4
    asc, desc = fnt.getmetrics()
    pad = 40
    w, h = tw + pad * 2, asc + desc + pad * 2
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((pad, pad), text, font=fnt, fill=255)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sh = mask.filter(ImageFilter.GaussianBlur(10))
    sh = Image.fromarray((np.asarray(sh) * 0.9).astype(np.uint8))
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    shadow.putalpha(sh)
    img.alpha_composite(shadow, (0, 8))
    if glow:
        g = mask.filter(ImageFilter.GaussianBlur(18))
        gl = Image.new("RGBA", (w, h), (255, 190, 60, 255))
        gl.putalpha(Image.fromarray((np.asarray(g) * 0.55).astype(np.uint8)))
        img.alpha_composite(gl)
    top = pad + asc * 0.18
    strip = grad_strip(stops, max(1, int(asc * 0.95))).resize((w, max(1, int(asc * 0.95))))
    fill = Image.new("RGB", (w, h), stops[0][1])
    fill.paste(strip, (0, int(top)))
    fill.paste(Image.new("RGB", (w, max(1, h - int(top + asc * 0.95))), stops[-1][1]), (0, int(top + asc * 0.95)))
    f = fill.convert("RGBA")
    f.putalpha(mask)
    img.alpha_composite(f)
    return img, pad


# Safe zone Reels (1080x1920): atas 260px, bawah 480px, kanan 160px (tombol IG), kiri 72px
SAFE_TOP, SAFE_BOTTOM, SAFE_L, SAFE_R = 260, 1440, 72, 920
STYLES = {
    "hook": dict(sizes=[170, 160, 150, 140, 130], maxw=W - 110, lines=4, anchor="low"),
    "body": dict(sizes=[130, 120, 112, 104, 96], maxw=SAFE_R - SAFE_L, lines=6, anchor="mid"),
    "quote": dict(sizes=[104, 96, 90, 84], maxw=SAFE_R - SAFE_L, lines=7, anchor="mid"),
    "big": dict(sizes=[260, 230, 200, 180, 160, 150, 140, 130], maxw=W - 100, lines=4, anchor="mid"),
}


LOOK = {"name": "classic"}
LOOK_STYLES = {
    # signal: editorial, rata kiri, bawah
    "signal": {"hook": dict(sizes=[170, 156, 144, 132, 120], maxw=SAFE_R - SAFE_L, lines=4, anchor="low", align="left"),
               "body": dict(sizes=[124, 114, 104, 96, 88], maxw=SAFE_R - SAFE_L, lines=6, anchor="low", align="left"),
               "quote": dict(sizes=[100, 92, 86, 80], maxw=SAFE_R - SAFE_L, lines=7, anchor="low", align="left"),
               "big": dict(sizes=[240, 210, 190, 170, 150, 136], maxw=SAFE_R - SAFE_L, lines=4, anchor="low", align="left")},
    # poster: headline raksasa di atas
    "poster": {"hook": dict(sizes=[190, 176, 160, 146, 132], maxw=SAFE_R - SAFE_L, lines=4, anchor="top", align="left"),
               "body": dict(sizes=[140, 128, 118, 108, 98], maxw=SAFE_R - SAFE_L, lines=5, anchor="top", align="left"),
               "quote": dict(sizes=[110, 100, 92, 86], maxw=SAFE_R - SAFE_L, lines=6, anchor="top", align="left"),
               "big": dict(sizes=[270, 240, 210, 186, 166, 150], maxw=SAFE_R - SAFE_L, lines=4, anchor="top", align="left")},
    # paper: teks di atas, gambar berbingkai di bawah
    "paper": {"hook": dict(sizes=[140, 128, 116, 106, 96, 88], maxw=SAFE_R - SAFE_L, lines=4, anchor="paper", align="left", maxh=540),
              "body": dict(sizes=[108, 100, 92, 86, 80, 74], maxw=SAFE_R - SAFE_L, lines=5, anchor="paper", align="left", maxh=540),
              "quote": dict(sizes=[90, 84, 78, 72, 66], maxw=SAFE_R - SAFE_L, lines=6, anchor="paper", align="left", maxh=540),
              "big": dict(sizes=[190, 170, 150, 134, 120], maxw=SAFE_R - SAFE_L, lines=3, anchor="paper", align="left", maxh=540)},
    # spotlight: teks lebih kecil, tengah-bawah
    "spotlight": {"hook": dict(sizes=[130, 120, 110, 100, 92], maxw=SAFE_R - SAFE_L - 40, lines=4, anchor="lowmid", align="center"),
                  "body": dict(sizes=[96, 90, 84, 78, 72], maxw=SAFE_R - SAFE_L - 40, lines=5, anchor="lowmid", align="center"),
                  "quote": dict(sizes=[84, 78, 72, 66], maxw=SAFE_R - SAFE_L - 40, lines=6, anchor="lowmid", align="center"),
                  "big": dict(sizes=[200, 180, 160, 140, 124], maxw=SAFE_R - SAFE_L - 40, lines=3, anchor="lowmid", align="center")},
}


def layout(text, style):
    st = LOOK_STYLES.get(LOOK["name"], {}).get(style) or STYLES[style]
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    toks = tokens(text)
    for s in st["sizes"]:
        f = font(s)
        ls = wrap(d, toks, f, st["maxw"])
        widest = max(sum(wlen(d, x, f) for x in ln) + d.textlength(" ", font=f) * (len(ln) - 1) for ln in ls)
        if len(ls) <= st["lines"] and widest <= st["maxw"] and int(f.size * 1.1) * len(ls) <= st.get("maxh", 99999):
            break
    lh = int(f.size * 1.1)
    total = lh * len(ls)
    if st["anchor"] == "low":
        y0 = (SAFE_BOTTOM - 110 if LOOK["name"] == "signal" else SAFE_BOTTOM) - total
    elif st["anchor"] == "top":
        y0 = SAFE_TOP + 40
    elif st["anchor"] == "paper":
        y0 = SAFE_TOP + 20
    elif st["anchor"] == "lowmid":
        y0 = min(H * 0.58 - total / 2, SAFE_BOTTOM - total)
    else:
        y0 = (H - total) / 2 - 60
    align = st.get("align", "center")
    sp = d.textlength(" ", font=f)
    words = []
    for li, ln in enumerate(ls):
        wdt = sum(wlen(d, x, f) for x in ln) + sp * (len(ln) - 1)
        x = ((SAFE_L + SAFE_R) / 2 - wdt / 2) if (align == "center" and LOOK["name"] != "classic") else ((W / 2 - wdt / 2) if align == "center" else SAFE_L)
        for word in ln:
            # satu kata bisa berisi beberapa segmen warna (mis. kata + tanda baca)
            segs = []
            for t, stops in word:
                segs.append((t, stops or SILVER, x))
                x += d.textlength(t, font=f)
            words.append(dict(segs=segs, y=y0 + li * lh, red=any(s is BLOOD for _, s in word),
                              gold=any(s is GOLD for _, s in word)))
            x += sp
    for wd in words:
        wd["sprites"] = []
        for t, stops, sx in wd["segs"]:
            spr, pad = word_sprite(t, stops, f, glow=(stops is GOLD))
            wd["sprites"].append((spr, sx - pad, wd["y"] - pad, t, pad))
        wd["n"] = sum(len(t) for t, _, _ in wd["segs"])
    return words, f


# ---------------- background ----------------
class Background:
    def __init__(self, path, motion, dim, dur):
        self.motion, self.dur, self.dim = motion, dur, dim
        self.video = None
        if path and path.lower().endswith((".mp4", ".mov", ".webm")):
            self.video = subprocess.Popen(
                ["ffmpeg", "-loglevel", "error", "-stream_loop", "-1", "-i", path,
                 "-vf", f"scale={int(W*1.15)}:{int(H*1.15)}:force_original_aspect_ratio=increase,crop={int(W*1.15)}:{int(H*1.15)},fps={FPS}",
                 "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            self.vw, self.vh = int(W * 1.15), int(H * 1.15)
            self.img = None
        elif path:
            self.img = cover_fit(Image.open(path), int(W * 1.3), int(H * 1.3))
        else:
            self.img = Image.new("RGB", (int(W * 1.3), int(H * 1.3)), BLACK)

    def frame(self, t):
        u = clamp(t / max(0.01, self.dur))
        m = self.motion
        if m == "push":
            z, ox, oy = 1.0 + 0.10 * ease_out(u), 0, 0
        elif m == "pull":
            z, ox, oy = 1.12 - 0.10 * ease_out(u), 0, 0
        elif m == "pan_l":
            z, ox, oy = 1.10, 0.05 - 0.10 * u, 0
        elif m == "pan_r":
            z, ox, oy = 1.10, -0.05 + 0.10 * u, 0
        elif m == "punch":
            z = 1.0 + 0.22 * (1 - ease_out(t / 0.35)) + 0.05 * u
            ox = oy = 0
        else:
            z, ox, oy = 1.02, 0, 0
        if self.video is not None:
            raw = self.video.stdout.read(self.vw * self.vh * 3)
            if len(raw) < self.vw * self.vh * 3:
                raw = getattr(self, "_last", b"\0" * (self.vw * self.vh * 3))
            self._last = raw
            src = Image.frombytes("RGB", (self.vw, self.vh), raw)
            base = 1.15
        else:
            src, base = self.img, 1.3
        sw, sh = src.size
        cw, ch = sw / base / z * 1.0, sh / base / z * 1.0
        cx = sw / 2 + ox * sw
        cy = sh / 2 + oy * sh
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        fr = src.resize((W, H), Image.BILINEAR, box=box)
        return fr

    def close(self):
        if self.video is not None:
            self.video.kill()


def _lut(stops):
    x = np.linspace(0, 1, 256)
    out = np.zeros((256, 3), np.float32)
    for i in range(len(stops) - 1):
        (p0, c0), (p1, c1) = stops[i], stops[i + 1]
        m = (x >= p0) & (x <= p1)
        u = ((x[m] - p0) / max(1e-6, p1 - p0))[:, None]
        out[m] = np.array(c0) + (np.array(c1) - np.array(c0)) * u
    return out


LUTS = {
    "gold": _lut([(0, (6, 5, 4)), (0.35, (60, 40, 14)), (0.65, (168, 120, 48)), (1, (246, 228, 186))]),
    "mono": _lut([(0, (4, 4, 4)), (0.5, (120, 120, 120)), (1, (246, 246, 244))]),
}


def treat(a, kind):
    if kind in LUTS:
        lum = (a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114)
        lum = np.clip((lum - 128) * 1.25 + 128, 0, 255).astype(np.uint8)
        return LUTS[kind][lum]
    return a


SPOT = None


def grade(fr, dim, style):
    global SPOT
    a = np.asarray(fr).astype(np.float32)
    a = treat(a, LOOK.get("treat", "natural"))
    a *= dim
    name = LOOK["name"]
    if name == "spotlight":
        if SPOT is None:
            yy, xx = np.mgrid[0:H, 0:W]
            r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .36) / (H * .42)) ** 2)
            SPOT = np.clip(1.15 - r * .9, .1, 1).astype(np.float32)[:, :, None]
        a *= SPOT
        g = 0.75 * np.exp(-((np.arange(H) - H * 0.60) / (H * 0.16)) ** 2)
        return a * (1 - g[:, None, None] * 0.7)
    if name == "poster":
        g = np.clip(1 - (np.arange(H) - 200) / (H * 0.45), 0, 1) ** 1.2
        return a * (1 - g[:, None, None] * 0.85)
    if name == "signal":
        g = np.clip((np.arange(H) - H * 0.40) / (H * 0.40), 0, 1) ** 0.9
        return a * (1 - g[:, None, None] * 0.9)
    # gradasi gelap di area teks
    if style == "hook":
        g = np.clip((np.arange(H) - H * 0.38) / (H * 0.45), 0, 1) ** 0.9
    else:
        g = 0.15 + 0.4 * np.exp(-((np.arange(H) - H * 0.47) / (H * 0.2)) ** 2)
    a *= (1 - g[:, None, None] * 0.85)
    top = np.clip(1 - np.arange(H) / (H * 0.12), 0, 1)
    a *= (1 - top[:, None, None] * 0.6)
    return a


VIG = None
GRAIN = None


def finish(a, t):
    global VIG, GRAIN
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
        VIG = (1 - np.clip(r - 0.35, 0, 1) * 0.75).astype(np.float32)[:, :, None]
        GRAIN = [np.repeat(np.repeat(rng.normal(0, 9, (H // 2, W // 2, 1)).astype(np.float32), 2, 0), 2, 1)
                 for _ in range(6)]
    a = a * VIG + GRAIN[int(t * FPS) % 6]
    return a


# ---------------- audio ----------------
def sfx_boom(sr=SR):
    n = int(sr * 1.4)
    t = np.arange(n) / sr
    f = 40 + 90 * np.exp(-t * 9)
    ph = 2 * np.pi * np.cumsum(f) / sr
    s = np.sin(ph) * np.exp(-t * 3.2)
    s[: int(sr * 0.012)] += rng.normal(0, 0.6, int(sr * 0.012))
    return s * 0.9


def sfx_whoosh(sr=SR, dur=0.45):
    n = int(sr * dur)
    x = rng.normal(0, 1, n)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    k = np.linspace(40, 4, n).astype(int)
    out = np.zeros(n)
    c = np.cumsum(np.insert(x, 0, 0))
    for i in range(n):
        a = max(0, i - k[i])
        out[i] = (c[i + 1] - c[a]) / (i + 1 - a)
    return out * env * 1.6


def sfx_tick(sr=SR):
    n = int(sr * 0.05)
    t = np.arange(n) / sr
    return np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 120) * 0.35


def sfx_riser(sr=SR, dur=1.2):
    n = int(sr * dur)
    t = np.arange(n) / sr
    f = 200 + 900 * (t / dur) ** 2
    s = np.sin(2 * np.pi * np.cumsum(f) / sr) * 0.15 + rng.normal(0, 0.12, n) * (t / dur)
    return s * (t / dur) ** 1.5


def sfx_pop(sr=SR):
    n = int(sr * 0.06)
    t = np.arange(n) / sr
    return np.sin(2 * np.pi * (600 - 3000 * t) * t) * np.exp(-t * 70) * 0.25


def drone(total, sr=SR):
    t = np.arange(int(total * sr)) / sr
    s = (np.sin(2 * np.pi * 55 * t) + 0.6 * np.sin(2 * np.pi * 82.4 * t) + 0.3 * np.sin(2 * np.pi * 110.3 * t))
    s *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.15 * t)
    return s * 0.05


def load_audio(path, speed=1.0):
    af = ["-af", f"atempo={speed}"] if abs(speed - 1.0) > 1e-3 else []
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, *af, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def trim(x, thr):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    a = max(0, idx[0] - int(0.03 * SR)); b = min(len(x), idx[-1] + int(0.08 * SR))
    return x[a:b]


def split_vo(x, n, weights):
    """Potong satu file VO jadi n bagian di jeda-jeda terpanjang."""
    hop = int(0.02 * SR)
    fr = len(x) // hop
    rms = np.sqrt(np.mean(x[: fr * hop].reshape(fr, hop) ** 2, axis=1))
    thr = max(0.008, np.percentile(rms, 95) * 0.08)
    sil = rms < thr
    runs, i = [], 0
    while i < fr:
        if sil[i]:
            j = i
            while j < fr and sil[j]:
                j += 1
            if i > 0 and j < fr and (j - i) * 0.02 >= 0.18:
                runs.append((i, j))
            i = j
        else:
            i += 1
    if len(runs) >= n - 1:
        # pilih n-1 jeda yang paling cocok dengan proporsi panjang teks tiap beat (DP), jeda panjang diutamakan
        tot = float(sum(weights)); exp = np.cumsum(weights)[:-1] / tot
        mids = [((a + b) // 2) * hop for a, b in runs]
        lens = [(b - a) * 0.02 for a, b in runs]
        L = len(x); C = len(runs); INF = 1e18
        cost = [[INF] * C for _ in range(n - 1)]; prev = [[-1] * C for _ in range(n - 1)]
        def c_(k, j):
            return ((mids[j] / L - exp[k]) * 10) ** 2 - min(lens[j], 1.2) * 1.5
        for j in range(C):
            cost[0][j] = c_(0, j)
        for k in range(1, n - 1):
            for j in range(C):
                best, bi = INF, -1
                for i in range(j):
                    if cost[k - 1][i] < best:
                        best, bi = cost[k - 1][i], i
                if bi >= 0:
                    cost[k][j] = best + c_(k, j); prev[k][j] = bi
        j = int(np.argmin(cost[n - 2])); sel = []
        for k in range(n - 2, -1, -1):
            sel.append(j); j = prev[k][j]
        cuts = [mids[j] for j in reversed(sel)]
    else:
        tot = sum(weights)
        acc, cuts = 0, []
        for w in weights[:-1]:
            acc += w
            cuts.append(int(len(x) * acc / tot))
    bounds = [0] + cuts + [len(x)]
    return [trim(x[bounds[k]:bounds[k + 1]], thr * 1.5) for k in range(n)]


def add(buf, clip, t, gain=1.0):
    i = int(t * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(clip))
    buf[i:j] += clip[: j - i] * gain


# ---------------- main ----------------
CHAR_MEASURE = ImageDraw.Draw(Image.new("L", (1, 1)))


def total_chars(words):
    return sum(w["n"] for w in words) + max(0, len(words) - 1)


def draw_typed(img, words, f, shown, shake=(0, 0), red_active=False, cursor=True, t=0.0, last_alpha=1.0, last_rise=0):
    """Gambar teks dengan efek mesin tik: hanya `shown` huruf pertama yang terlihat."""
    r = shown
    cur_pos = None
    asc, _ = f.getmetrics()
    for wd in words:
        if r <= 0:
            break
        for spr, px, py, txt, pad in wd["sprites"]:
            if r <= 0:
                break
            k = min(len(txt), int(r))
            if k <= 0:
                break
            if k < len(txt):
                wpx = pad + CHAR_MEASURE.textlength(txt[:k], font=f)
                part = spr.crop((0, 0, int(wpx) + 2, spr.height))
            else:
                part = spr
                wpx = pad + CHAR_MEASURE.textlength(txt, font=f)
            off = shake if (wd["red"] and red_active) else (0, 0)
            is_last = r <= len(txt) + 1 and last_alpha < 1.0
            if is_last:
                part = part.copy()
                part.putalpha(part.getchannel("A").point(lambda v: int(v * last_alpha)))
                off = (off[0], off[1] + last_rise)
            img.alpha_composite(part, (int(px + off[0]), int(py + off[1])))
            cur_pos = (px + wpx + 6, py + pad)
            r -= k
        r -= 1  # spasi
    if cursor and cur_pos is not None:
        x, y = cur_pos
        bar = Image.new("RGBA", (max(6, f.size // 18), int(asc * 0.78)), (242, 183, 5, 235))
        img.alpha_composite(bar, (int(x), int(y + asc * 0.2)))


OVERLAY = {"img": None}
PAPER = {}


def paper_bg():
    if "bg" not in PAPER:
        a = np.ones((H, W, 3), np.float32) * np.array([22, 20, 18], np.float32)
        n = Image.fromarray(rng.normal(128, 30, (H, W)).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))
        a += (np.asarray(n).astype(np.float32)[..., None] - 128) * .14
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * .7) / H) ** 2)
        a += np.array([70, 50, 16], np.float32) * np.clip(.5 - r, 0, 1)[..., None]
        PAPER["bg"] = a
        fw, fh = 820, 900
        PAPER["box"] = ((SAFE_L + SAFE_R) // 2 - fw // 2 + 4, 860, fw, fh)
        bw = 12
        frame = Image.new("RGBA", (fw + bw * 2, fh + bw * 2), (0, 0, 0, 0))
        fm = Image.new("L", frame.size, 0)
        ImageDraw.Draw(fm).rectangle((0, 0, frame.width - 1, frame.height - 1), fill=255)
        ImageDraw.Draw(fm).rectangle((bw, bw, frame.width - bw - 1, frame.height - bw - 1), fill=0)
        strip = grad_strip(GOLD, frame.height).resize(frame.size).convert("RGBA")
        strip.putalpha(fm)
        PAPER["frame"] = strip
        sh = Image.new("L", (frame.width + 120, frame.height + 120), 0)
        ImageDraw.Draw(sh).rectangle((60, 70, frame.width + 60, frame.height + 70), fill=210)
        PAPER["shadow"] = sh.filter(ImageFilter.GaussianBlur(28))
    return PAPER


def paper_compose(fr, t):
    P = paper_bg()
    x, y, fw, fh = P["box"]
    img = Image.fromarray(P["bg"].clip(0, 255).astype(np.uint8))
    img.paste((0, 0, 0), (x - 72, y - 72), P["shadow"]) if False else img.paste(Image.new("RGB", P["shadow"].size, (0, 0, 0)), (x - 72, y - 72), P["shadow"])
    photo = fr.resize((fw, int(fw * H / W)), Image.BILINEAR)
    oy = (photo.height - fh) // 2
    photo = photo.crop((0, oy, fw, oy + fh))
    pa = treat(np.asarray(photo).astype(np.float32), LOOK.get("treat", "gold")) * 0.92
    img.paste(Image.fromarray(pa.clip(0, 255).astype(np.uint8)), (x, y))
    img = img.convert("RGBA")
    img.alpha_composite(P["frame"], (x - 12, y - 12))
    return img.convert("RGB")


def make_overlay(spec):
    name = LOOK["name"]
    if name != "signal":
        return None
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    y = SAFE_BOTTOM - 80
    d.line((72, y, SAFE_R, y), fill=(120, 96, 50, 255), width=3)
    from PIL import ImageFont
    fb = ImageFont.truetype(os.path.join(HERE, "fonts/Inter-Bold.ttf"), 34)
    fs = ImageFont.truetype(os.path.join(HERE, "fonts/Inter-SemiBold.ttf"), 20)
    d.text((72, y + 34), f"{spec.get('num', 1):02d}", font=fb, fill=(227, 178, 60, 255))
    d.text((150, y + 38), spec.get("series", "").upper(), font=fb, fill=(235, 232, 225, 255))
    d.text((SAFE_R, y + 30), "MINDSET. KARIER.", font=fs, fill=(170, 165, 155, 255), anchor="ra")
    d.text((SAFE_R, y + 58), "BISNIS. HIDUP.", font=fs, fill=(170, 165, 155, 255), anchor="ra")
    return ov


def render(spec_path):
    spec = json.load(open(spec_path))
    LOOK.update({"name": spec.get("look", "classic"), "treat": spec.get("treat", "natural")})
    OVERLAY["img"] = make_overlay(spec)
    base = os.path.dirname(os.path.abspath(spec_path))
    adir = os.path.join(base, spec.get("assets_dir", "."))
    outdir = os.path.join(HERE, "out", spec["slug"])
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, f"{spec['slug']}-reel.mp4")
    hold = spec.get("hold", 0.3)        # jeda baca setelah suara selesai
    speed = spec.get("vo_speed", 1.08)  # sedikit dipercepat supaya pace cepat

    beats = spec["beats"]
    end_vo = None
    for b in beats:
        b["_vo"] = None
    full = spec.get("vo_full")
    cand = [full] if full else []
    if full:
        stem = os.path.splitext(full)[0]
        cand += [stem + ext for ext in (".wav", ".mp3", ".m4a")]
    vpath = next((os.path.join(adir, c) for c in cand if os.path.exists(os.path.join(adir, c))), None)
    if vpath:
        x = load_audio(vpath, speed)
        segs = split_vo(x, len(beats) + 1, [len(b["text"]) for b in beats] + [15])
        for b, seg in zip(beats, segs):
            b["_vo"] = seg
        end_vo = segs[-1]
        print("VO dipotong jadi", len(segs), "bagian:", [round(len(v) / SR, 2) for v in segs])
    if vpath is None and not spec.get("allow_no_vo"):
        raise SystemExit("STOP: setiap reel wajib punya voice-over (vo_full tidak ditemukan).")
    for b in beats:
        if b["_vo"] is not None:
            b["dur"] = len(b["_vo"]) / SR + hold + (0.12 if b.get("trans", "cut") != "cut" else 0.05)
    end_dur = spec.get("end_dur", 2.6)
    if end_vo is not None:
        end_dur = max(end_dur, len(end_vo) / SR + 1.4)
    total = sum(b["dur"] for b in beats) + end_dur
    audio = np.zeros(int(total * SR) + SR, np.float32)
    if spec.get("drone", True):
        d = drone(total)
        audio[: len(d)] += d

    MOTION = None
    if spec.get("engine") == "motion":
        from motion_overlay import Overlay
        ob, tt = [], 0.0
        for b in beats:
            tr = b.get("trans", "cut")
            st0 = 0.05 if tr == "cut" else 0.14
            td = max(0.35, len(b["_vo"]) / SR * 0.78) if b["_vo"] is not None else min(b["dur"] * 0.6, len(b["text"]) * 0.035)
            ob.append(dict(t0=tt, dur=b["dur"], start=st0, type_dur=td, text=b["text"], style=b.get("style", "body"),
                           anim=b.get("anim", spec.get("anim", "type"))))
            tt += b["dur"]
        MOTION = Overlay(dict(look=LOOK["name"], num=spec.get("num", 1), series=spec.get("series", ""), beats=ob,
                              end_t0=tt, dust=spec.get("dust", True), dustAmount=spec.get("dust_amount", 0.55),
                              dustColor="#d9d9d9" if LOOK.get("treat") == "mono" else "#e8b65a"))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(outdir, "_v.mp4")], stdin=subprocess.PIPE)
    t0 = 0.0
    for bi, b in enumerate(beats):
        style = b.get("style", "body")
        words, f = layout(b["text"], style)
        nch = total_chars(words)
        trans = b.get("trans", "cut")
        if trans == "flash":
            trans = "zoom"  # kilat dihapus atas permintaan
        start = 0.05 if trans == "cut" else 0.14
        if b["_vo"] is not None:
            type_dur = max(0.35, len(b["_vo"]) / SR * 0.78)
            add(audio, b["_vo"], t0 + start, 1.0)
        else:
            type_dur = min(b["dur"] * 0.6, nch * 0.035)
        cps = nch / type_dur
        # waktu kata merah selesai diketik
        red_times, pos = [], 0
        for wd in words:
            pos += wd["n"]
            if wd["red"]:
                red_times.append(start + pos / cps)
            pos += 1
        # audio beat
        if trans in ("whip", "zoom"):
            add(audio, sfx_whoosh(dur=0.3), t0 - 0.12, 0.45)
        if trans == "flash":
            add(audio, sfx_boom(), t0, 0.3)
        anim = b.get("anim", spec.get("anim", "type"))   # type = mesin tik, kinetic = kata demi kata
        # awal tiap kata (dalam satuan huruf) untuk mode kinetik
        wstarts, acc = [], 0
        for wd in words:
            wstarts.append(acc); acc += wd["n"] + 1
        if anim == "type":
            for k in range(0, nch, 2):
                add(audio, sfx_tick(), t0 + start + k / cps, 0.10)
        for tk in b.get("ticks", []):
            add(audio, sfx_tick(), t0 + tk, 0.9)

        # visual: beat panjang dipecah jadi 2 gambar supaya pace tetap cepat
        bgs = [b.get("bg")]
        b2 = b.get("bg2")
        pool = [p for p in spec.get("pool", []) if p and p != b.get("bg")]
        if not b2 and pool and b.get("bg"):
            b2 = pool[bi % len(pool)]
        if b2 and b["dur"] > 2.6:
            bgs.append(b2)
        seg_dur = b["dur"] / len(bgs)
        dim = b.get("dim", 0.95 if style == "hook" else 0.8)
        bg_objs = []
        for i, name in enumerate(bgs):
            p = os.path.join(adir, name) if name else None
            hv = b.get("hook_video")
            if i == 0 and hv and os.path.exists(os.path.join(adir, hv)):
                p = os.path.join(adir, hv)
            mo = b.get("motion", "push") if i == 0 else ("pull" if b.get("motion") == "push" else "push")
            bg_objs.append(Background(p, mo, dim, seg_dur))

        nb = int(round(b["dur"] * FPS))
        for k in range(nb):
            t = k / FPS
            si = min(len(bg_objs) - 1, int(t / seg_dur))
            lt = t - si * seg_dur
            fr = bg_objs[si].frame(lt)
            if si > 0 and lt < 0.12:  # potongan cepat di tengah beat
                u = 1 - lt / 0.12
                z = 1 + 0.12 * u
                cw, chh = W / z, H / z
                fr = fr.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - chh) / 2, (W + cw) / 2, (H + chh) / 2))
            if trans == "whip" and t < 0.15:
                u = 1 - t / 0.15
                a0 = np.asarray(fr).astype(np.float32)
                acc = np.zeros_like(a0)
                for s_ in range(8):
                    acc += np.roll(a0, int(u * 140) - s_ * int(u * 30), axis=1)
                fr = Image.fromarray((acc / 8).astype(np.uint8))
            if trans == "zoom" and t < 0.2:
                u = 1 - t / 0.2
                z = 1 + 0.35 * u
                cw, chh = W / z, H / z
                fr = fr.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - chh) / 2, (W + cw) / 2, (H + chh) / 2))
                fr = fr.filter(ImageFilter.GaussianBlur(10 * u))
            if LOOK["name"] == "paper":
                fr = paper_compose(fr, t0 + t)
                a = np.asarray(fr).astype(np.float32)
            else:
                a = grade(fr, dim, style)
            shake = 0.0
            img = Image.fromarray(np.clip(finish(a, t0 + t), 0, 255).astype(np.uint8)).convert("RGBA")
            sh = (int(rng.normal(0, shake)), int(rng.normal(0, shake))) if shake else (0, 0)
            shown = max(0.0, (t - start) * cps)
            if MOTION is not None:
                img.alpha_composite(MOTION.frame(t0 + t))
            elif anim == "kinetic":
                # kata muncul utuh satu per satu, kata terbaru naik halus + memudar masuk (bukan pop)
                k_i = max([i for i, ws in enumerate(wstarts) if ws <= shown] or [-1])
                if k_i >= 0:
                    age = (shown - wstarts[k_i]) / cps
                    u = min(1.0, age / 0.14)
                    vis = wstarts[k_i] + words[k_i]["n"]
                    draw_typed(img, words, f, vis, sh, False, cursor=False, t=t,
                               last_alpha=0.15 + 0.85 * u, last_rise=int((1 - u) * 22))
            else:
                typing = shown < nch
                blink = typing or (int(t * 3) % 2 == 0 and t < start + type_dur + 0.6)
                draw_typed(img, words, f, min(nch, shown), sh, bool(shake), cursor=blink, t=t)
            if MOTION is None:
                if OVERLAY.get("img") is not None:
                    img.alpha_composite(OVERLAY["img"])
                img.alpha_composite(LOGO, (int(W / 2 - LOGO.width / 2), 120))
            a = np.asarray(img.convert("RGB")).astype(np.float32)
            if trans == "flash" and t < 0.1:
                a = a + (255 - a) * (1 - t / 0.1) * 0.85
            if trans == "dip" and t < 0.15:
                a = a * (t / 0.15)
            ff.stdin.write(np.clip(a, 0, 255).astype(np.uint8).tobytes())
        for o in bg_objs:
            o.close()
        t0 += b["dur"]

    if end_vo is not None:
        add(audio, end_vo, t0 + 0.45, 1.0)
    if MOTION is not None:
        add(audio, sfx_riser(dur=0.8), t0 - 0.7, 0.5)
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * .45) / H) ** 2)
        glow = (np.array([10, 9, 8], np.float32) + np.array([110, 76, 18], np.float32) * np.clip(.45 - r, 0, 1)[..., None])
        for k in range(int(round(end_dur * FPS))):
            t = k / FPS
            img = Image.fromarray(np.clip(finish(glow.copy(), t0 + t), 0, 255).astype(np.uint8)).convert("RGBA")
            img.alpha_composite(MOTION.frame(t0 + t))
            ff.stdin.write(np.asarray(img.convert("RGB")).tobytes())
        MOTION.close()
    else:
        end_frames(ff, audio, t0, end_dur)
    ff.stdin.close()
    ff.wait()

    audio = audio[: int(total * SR)]
    peak = np.max(np.abs(audio)) or 1
    audio = np.tanh(audio / peak * 1.3) * 0.9
    wp = os.path.join(outdir, "_a.wav")
    with wave.open(wp, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(outdir, "_v.mp4"), "-i", wp,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(os.path.join(outdir, "_v.mp4")); os.remove(wp)
    print(out, f"{total:.1f}s")


END_HANDLE_Y = [1380]


def end_frames(ff, audio, t0, dur):
    saved = dict(LOOK); LOOK["name"] = "classic"
    title, ft = layout("{SEMOGA} {BERGUNA.}", "hook")
    t_top = min(w["y"] for w in title); t_bot = max(w["y"] for w in title) + int(ft.size * 1.0)
    dy = 560 - t_top
    for wd in title:
        wd["sprites"] = [(s, x, y + dy, tx, p) for s, x, y, tx, p in wd["sprites"]]
    t_bot += dy
    cta, fc = layout(CTA, "quote")
    c_top = min(w["y"] for w in cta)
    dc = t_bot + 80 - c_top
    for wd in cta:
        wd["sprites"] = [(s, x, y + dc, tx, p) for s, x, y, tx, p in wd["sprites"]]
    END_HANDLE_Y[0] = min(SAFE_BOTTOM - 50, max(w["y"] for w in cta) + dc + int(fc.size * 1.0) + 60)
    n_title, n_cta = total_chars(title), total_chars(cta)
    LOOK.clear(); LOOK.update(saved)
    hs, _ = word_sprite(HANDLE, GREY, font(40))
    add(audio, sfx_riser(dur=0.8), t0 - 0.7, 0.5)
    cps_t, cps_c = n_title / 0.55, n_cta / 0.9
    for k in range(0, n_cta, 2):
        add(audio, sfx_tick(), t0 + 0.8 + k / cps_c, 0.1)
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([W * 0.05, H * 0.3, W * 0.95, H * 0.62], fill=50)
    glow = np.asarray(glow.filter(ImageFilter.GaussianBlur(200))).astype(np.float32)[:, :, None] / 255
    base = np.ones((H, W, 3), np.float32) * 8 + glow * np.array([120, 80, 10], np.float32)
    for k in range(int(dur * FPS)):
        t = k / FPS
        img = Image.fromarray(np.clip(finish(base.copy(), t0 + t), 0, 255).astype(np.uint8)).convert("RGBA")
        img.alpha_composite(LOGO_BIG, (int(W / 2 - LOGO_BIG.width / 2), 360))
        st = max(0.0, (t - 0.1) * cps_t)
        draw_typed(img, title, ft, min(n_title, st), cursor=st < n_title)
        sc = max(0.0, (t - 0.8) * cps_c)
        if sc > 0:
            draw_typed(img, cta, fc, min(n_cta, sc), cursor=(sc < n_cta) or int(t * 3) % 2 == 0)
        if t > 1.8:
            hh = hs.copy()
            hh.putalpha(Image.fromarray((np.asarray(hh.split()[3]) * clamp((t - 1.8) / 0.3)).astype(np.uint8)))
            img.alpha_composite(hh, (int(W / 2 - hs.width / 2), int(END_HANDLE_Y[0])))
        ff.stdin.write(np.asarray(img.convert("RGB")).tobytes())


def make_logo(size):
    spr, pad = word_sprite("SB", SILVER, font(size))
    return spr


LOGO = make_logo(52)
LOGO_BIG = make_logo(90)

if __name__ == "__main__":
    render(sys.argv[1])
