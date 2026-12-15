// Still Believe? — pustaka bersama. Semua deterministik terhadap t (dirender frame demi frame).
export const S = window.SPEC, B = S.beats, END = S.end_t0;
export const SFX = []; window.SFX = SFX;
export const sfx = (t, type, gain = .35) => SFX.push({ t, type, gain });
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const eo = x => 1 - Math.pow(1 - x, 3);
export const eio = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
export const back = (x, s = 1.7) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);
export const lerp = (a, b, k) => a + (b - a) * k;
export const $ = s => document.querySelector(s);
export const kinds = k => B.filter(b => b.kind === k);
export const by = k => B.find(b => b.kind === k);
// jendela tampil sebuah beat: masuk cepat, keluar di akhir
export const win = (t, b, inD = .35, outD = .25, extend = 0) => b ? seg(t, b.t0, b.t0 + inD) * (1 - seg(t, b.t0 + b.dur + extend - outD, b.t0 + b.dur + extend)) : 0;

if (S.theme === 'silver') document.body.classList.add('silver');

document.body.insertAdjacentHTML('beforeend', `
<div id="sb-media"><img id="mA"><img id="mB"><div class="tint"></div><div class="shade"></div></div>
<div id="sb-timer"><svg class="ring" viewBox="0 0 240 240"><defs><linearGradient id="tg" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="var(--m1)"/><stop offset=".5" stop-color="var(--m2)"/><stop offset="1" stop-color="var(--m4)"/></linearGradient></defs>
<circle cx="120" cy="120" r="104" fill="rgba(0,0,0,.55)" stroke="rgba(255,255,255,.12)" stroke-width="10"/>
<circle id="tarc" cx="120" cy="120" r="104" fill="none" stroke="url(#tg)" stroke-width="12" stroke-linecap="round" transform="rotate(-90 120 120)"/></svg>
<div class="n metal"></div><div class="lbl">PAUSE &amp; COMMENT YOUR ANSWER</div></div>
<div id="sb-end"><div class="name metal">STILL<br>BELIEVE?</div><div class="rule metal-bg"></div>
<div class="tag">NEW TRIVIA EVERY DAY · FOLLOW</div></div>
<div id="sb-sub"><div class="card"><div class="en"></div></div></div>`);

const subEl = $('#sb-sub'), subCard = $('#sb-sub .card'), subEn = $('#sb-sub .en');
let lastKey = null;
export function subtitles(t) {
  let cur = B.find(b => t >= b.t0 && t < b.t0 + b.dur && b.en);
  if (t >= END) cur = { t0: END + .3, dur: S.total - END + 5, en: S.end.en };
  if (!cur) { subEl.style.opacity = 0; return; }
  if (lastKey !== cur.t0) { subEn.textContent = cur.en; lastKey = cur.t0; }
  const k = win(t, cur, .22, .16);
  subEl.style.opacity = k;
  subCard.style.transform = `translateY(${(1 - eo(seg(t, cur.t0, cur.t0 + .3))) * 26}px)`;
}

// timer di posisi y (pusat cincin); beat bertipe gap
const tEl = $('#sb-timer'), tArc = $('#tarc'), tN = $('#sb-timer .n'), tL = $('#sb-timer .lbl');
const C = 2 * Math.PI * 104; tArc.style.strokeDasharray = C;
export function timer(t, b, y = 640, label = 'PAUSE & COMMENT YOUR ANSWER') {
  if (!b || t < b.t0 || t >= b.t0 + b.dur) { tEl.style.opacity = 0; return; }
  const lt = t - b.t0, secs = Math.round(b.dur), n = Math.max(1, secs - Math.floor(lt));
  tEl.style.opacity = seg(t, b.t0, b.t0 + .2) * (1 - seg(t, b.t0 + b.dur - .15, b.t0 + b.dur));
  tEl.style.top = (y - 120) + 'px';
  tL.style.top = '262px'; tL.textContent = label;
  tArc.style.strokeDashoffset = C * clamp(lt / b.dur);
  tN.textContent = n;
  const pulse = 1 + .14 * Math.exp(-(lt % 1) * 7);
  tN.style.transform = `scale(${pulse})`;
}
export function timerSfx(b) { if (!b) return; for (let k = 0; k < Math.round(b.dur); k++) sfx(b.t0 + .05 + k, 'tick', .5); }

const endEl = $('#sb-end');
export function endCard(t) {
  const k = seg(t, END - .1, END + .4);
  endEl.style.opacity = k;
  if (k <= 0) return;
  const lt = t - END;
  $('#sb-end .name').style.opacity = seg(lt, .05, .6);
  $('#sb-end .name').style.letterSpacing = lerp(.22, .04, eo(seg(lt, .05, 1.1))) + 'em';
  $('#sb-end .name').style.transform = `scale(${lerp(.9, 1, eo(seg(lt, 0, .9)))})`;
  $('#sb-end .rule').style.transform = `scaleX(${eo(seg(lt, .6, 1.2))})`;
  $('#sb-end .tag').style.opacity = seg(lt, .9, 1.3);
}
export function endSfx() { sfx(END + .05, 'low', .5); sfx(END + .4, 'ding', .25); }

// ---- media: beat.media = 'nama.jpg' | 'c_klip' (urutan frame 30fps); bertahan sampai beat ber-media berikutnya
const MSEG = []; { let cur = null;
  B.forEach(b => { if ('media' in b && b.media !== (cur && cur.m)) { if (cur) cur.t1 = b.t0; cur = b.media ? { m: b.media, t0: b.t0, t1: Infinity, o: b.mop } : null; if (cur) MSEG.push(cur); } });
  if (S.end && S.end.media) { if (cur) cur.t1 = END; MSEG.push({ m: S.end.media, t0: END, t1: Infinity }); } else if (cur) cur.t1 = Math.min(cur.t1, END); }
const mImgs = [document.getElementById('mA'), document.getElementById('mB')];
const NFR = (window.SPEC.clips || {});
function mediaSrc(s, t) { if (!s.m.startsWith('c_')) return 'media/' + s.m; const n = NFR[s.m] || 240; const i = Math.min(n, 1 + Math.floor((t - s.t0) * 30) % n); return `media/${s.m}/f${String(i).padStart(4, '0')}.jpg`; }
let mediaOpacity = 1;
export function setMediaOpacity(o) { mediaOpacity = o; }
// beat punch: short zoom kick at every beat start (and every second of a timer) = a visual beat every 1-3 s
const BT = B.map(b => b.t0).sort((a, b) => a - b);
// meta.subBeats: extra zoom kick every 2 s inside long beats (no-timer formats have no per-second timer punches)
if (S.meta && S.meta.subBeats) { B.forEach(b => { for (let x = b.t0 + 2; x < b.t0 + (b.dur || 0) - .6; x += 2) BT.push(x); }); BT.sort((a, b) => a - b); }
function punch(t) {
  let last = -99; for (const x of BT) { if (x <= t) last = x; else break; }
  let k = .07 * Math.exp(-(t - last) * 7);
  const g = B.find(b => b.kind === 'timer' && t >= b.t0 && t < b.t0 + (b.dur || 0));
  if (g) k = Math.max(k, .035 * Math.exp(-((t - g.t0) % 1) * 7));
  return 1 + k;
}
async function media(t) {
  const pk = punch(t);
  const act = MSEG.map((s, i) => ({ s, i })).filter(({ s }) => t >= s.t0 - .01 && t < s.t1 + .45);
  const waits = [];
  mImgs.forEach(im => im.style.opacity = 0);
  act.slice(-2).forEach(({ s, i }) => {
    const im = mImgs[i % 2], src = mediaSrc(s, t);
    if (!im.src.endsWith(src)) { im.src = src; waits.push(im.decode().catch(() => {})); }
    const k = seg(t, s.t0, s.t0 + .45) * (1 - seg(t, s.t1, s.t1 + .45));
    im.style.opacity = k * (s.o ?? mediaOpacity);
    const p = clamp((t - s.t0) / Math.max(1, Math.min(8, s.t1 - s.t0)));
    im.style.transform = `scale(${(1.04 + .08 * p) * pk}) translate(${(i % 2 ? -1 : 1) * 14 * p}px, ${-10 * p}px)`;
  });
  await Promise.all(waits);
}

export async function boot(frame) {
  await document.fonts.ready;
  for (const f of ['64px Anton', '900 40px Inter', '500 italic 30px Inter', '26px Mono', '40px VT', '40px Slab', '900 40px Cinzel', '600 40px Cinzel', '900 40px Playfair', '900 italic 40px Playfair', '700 40px Grotesk', '500 40px Grotesk'])
    await document.fonts.load(f);
  const PANELS = [...document.querySelectorAll('.ph, #photo')];
  window.__seek = async t => { frame(t); subtitles(t); endCard(t); const k = punch(t); PANELS.forEach(el => el.style.scale = String(1 + (k - 1) * .8)); await media(t); return true; };
  window.__ready = true;
}

// teks mengetik (untuk CRT)
export const typed = (s, t, t0, cps = 28) => s.slice(0, Math.max(0, Math.floor((t - t0) * cps)));

// kecilkan font sampai muat satu baris
export function fit(el, base, maxW) { el.style.fontSize = base + 'px'; let f = base; while (el.scrollWidth > el.clientWidth + 1 && f > 40) { f -= 4; el.style.fontSize = f + 'px'; } }
