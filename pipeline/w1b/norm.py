import json, re, subprocess, sys
def meas(p):
    e = subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
for src in sys.argv[1:]:
    dst = 'final/' + src.rsplit('/',1)[-1]
    gain = -14.0 - meas(src)
    for _ in range(3):
        af = f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0"
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-c:v','copy','-af',af,'-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',dst])
        got = meas(dst)
        if abs(got + 14) <= 0.4: break
        gain += (-14 - got)
    print(dst, got)
