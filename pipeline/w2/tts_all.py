"""Kokoro am_michael VO for week 2. python3 tts_all.py [ids...]  (speed 1.12)"""
import json, subprocess, sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/kk/kokoro-v1.0.onnx", "/home/claude/kk/voices-v1.0.bin")
V = json.load(open('vo_lines.json'))
import re
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = {2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty', 6: 'sixty', 7: 'seventy', 8: 'eighty', 9: 'ninety'}
def two(n): return ONES[n] if n < 20 else TENS[n // 10] + ('' if n % 10 == 0 else '-' + ONES[n % 10])
def year(m):
    y, s = int(m.group(1)), m.group(2) or ''
    hi, lo = divmod(y, 100)
    if s: return two(hi) + ' ' + (TENS[lo // 10][:-1] + 'ies' if lo % 10 == 0 and lo >= 20 else two(lo) + 's')
    return two(hi) + ' ' + ('hundred' if lo == 0 else ('oh-' + ONES[lo] if lo < 10 else two(lo)))
def speak(t):  # Kokoro reads "1931" as "one thousand nine hundred..." (5.7 s lines) -> say years the way people do
    return re.sub(r"\b(1[0-9]{3})(s)?\b", year, t)
for rid, lines in V.items():
    if len(sys.argv) > 1 and rid not in sys.argv[1:]: continue
    for i, t in enumerate(lines):
        s, sr = k.create(speak(t), voice="am_michael", speed=1.12, lang="en-us")
        w = f'/tmp/{rid}-{i:02d}.wav'; sf.write(w, s, sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-b:a', '192k', f'/home/claude/sb/sbw2/vo/{rid}-{i:02d}.mp3'])
    print(rid, len(lines), flush=True)
