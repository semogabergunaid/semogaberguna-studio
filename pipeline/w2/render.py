"""Render week-2 reels (or contact sheets with STILLS=n). python3 render.py <id> [id...]   out: /home/claude/sb/sbw2/out/<id>.mp4"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FILMS = os.path.join(HERE, '..', 'films')
OUT = '/home/claude/sb/sbw2/out'; os.makedirs(OUT, exist_ok=True)
for rid in sys.argv[1:]:
    spec = os.path.join(HERE, 'spec', rid + '.json'); tpl = json.load(open(spec))['tpl']
    out = os.path.join(OUT, rid + ('-sheet.png' if os.environ.get('STILLS') else '.mp4'))
    r = subprocess.run(['python3', 'film_render2.py', f'sb/{tpl}.html', spec, out], cwd=FILMS, capture_output=True, text=True)
    print((r.stdout + r.stderr).strip().splitlines()[-1:] , flush=True)
