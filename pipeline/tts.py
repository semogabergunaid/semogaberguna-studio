import sys, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/kk/kokoro-v1.0.onnx", "/home/claude/kk/voices-v1.0.bin")
def say(text, out, voice="am_michael", speed=1.0):
    s, sr = k.create(text, voice=voice, speed=speed, lang="en-us"); sf.write(out, s, sr)
if __name__ == "__main__":
    import time; t=time.time()
    for v in ["am_michael","am_fenrir","bm_george","am_onyx"]:
        say("Ninety-nine percent of people fail level three. Level one. How many hearts does an octopus have?", f"/tmp/kk_{v}.wav", v)
    print(time.time()-t)
