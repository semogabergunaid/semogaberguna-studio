import json, subprocess, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/kk/kokoro-v1.0.onnx", "/home/claude/kk/voices-v1.0.bin")
V = json.load(open('vo_lines.json'))
for rid, lines in V.items():
    for i, t in enumerate(lines):
        s, sr = k.create(t, voice="am_michael", speed=1.1, lang="en-us")
        w = f'/tmp/{rid}-{i:02d}.wav'; sf.write(w, s, sr)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-b:a','192k',f'vo/{rid}-{i:02d}.mp3'])
    print(rid, len(lines), flush=True)
