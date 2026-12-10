# Still Believe? reel pipeline
- films/film_render2.py <template.html> <spec.json> <out.mp4>  (templates in films/sb: ladder, lie, mandela, wcf, rapid; deco/ for Art Deco)
- Setup: `cd films && npm i` (gsap + @fontsource fonts), `pip install --break-system-packages playwright kokoro-onnx soundfile numpy pillow`, google-chrome headless.
- Voice: tts.py (Kokoro am_michael). Model files: https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.onnx,voices-v1.0.bin} into /home/claude/kk/.
- reel.py must sit at /home/claude/sb/reel.py (film_render2 imports it).
- Media: films/sb/media (Wikimedia Commons PD/CC0/CC BY, see credits.json). CC BY credits go in the caption.
- Week 1 specs and VO scripts: w1/. Captions: w1/posts.py.
- Loudness: ffmpeg loudnorm I=-14 TP=-1.5 after render.
- Covers: pipeline/films/sb/cover.html rendered by pipeline/w1/covers.py (title card 1080x1920, JPEG) -> covers/wN/<id>.jpg; set cover_url in queue items.
