#!/usr/bin/env python3
"""Objective creative QA for rendered reels (no opinions, only measurable signals).
Usage: python3 pipeline/qa/creative_check.py reels/w2/*.mp4  [--json out.json]
Needs ffmpeg/ffprobe. Prints a table and FAIL/WARN flags per reel.
"""
import json, re, subprocess, sys

LIMITS = {
    'duration_s': (20, 35),        # target length
    'first_voice_s': (None, 0.4),  # voice must start almost immediately (hook < 1 s)
    'longest_gap_s': (None, 1.2),  # dead air kills retention
    'sound_ratio': (0.70, None),  # share of the reel with sound/voice
    'cuts_per_10s': (3.0, None),   # visual change at least every ~3 s
    'mean_luma': (45, None),       # not too dark on a phone (0-255); brand is dark but must read on a dim screen
    'lufs': (-15.5, -12.5),        # loudness target -14
}


def ff(args):
    return subprocess.run(args, capture_output=True, text=True).stderr


def measure(path):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                               capture_output=True, text=True).stdout)
    sil = ff(['ffmpeg', '-hide_banner', '-i', path, '-af', 'silencedetect=n=-38dB:d=0.35', '-f', 'null', '-'])
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', sil)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', sil)]
    gaps = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else dur
        gaps.append((s, e))
    first_voice = next((e for s, e in gaps if s <= 0.05), 0.0)
    inner = [e - s for s, e in gaps if s > 0.05 and e < dur - 3.5]  # ignore the end card
    silent = sum(e - s for s, e in gaps)
    lufs = re.findall(r'I:\s+(-?[\d.]+) LUFS', ff(['ffmpeg', '-hide_banner', '-i', path, '-af', 'ebur128', '-f', 'null', '-']))
    sc = ff(['ffmpeg', '-hide_banner', '-i', path, '-vf',
             "fps=10,scale=270:-1,select='gte(scene,0)',metadata=print:key=lavfi.scene_score", '-an', '-f', 'null', '-'])
    scores = [float(x) for x in re.findall(r'scene_score=([\d.]+)', sc)]
    # a "visual beat" = a burst of change (hard cut or fast crossfade); bursts closer than 1 s count once
    cuts, last = 0, -99
    for i, v in enumerate(scores):
        if v > 0.025 and i - last >= 10:
            cuts += 1
            last = i
    luma = re.findall(r'YAVG=([\d.]+)', ff(['ffmpeg', '-hide_banner', '-i', path, '-vf',
                                              'fps=1,scale=270:-1,signalstats,metadata=print:key=lavfi.signalstats.YAVG',
                                              '-an', '-f', 'null', '-']))
    luma = [float(x) for x in luma] or [0]
    return {
        'duration_s': round(dur, 1),
        'first_voice_s': round(first_voice, 2),
        'longest_gap_s': round(max(inner, default=0), 2),
        'sound_ratio': round(1 - silent / dur, 2),
        'cuts_per_10s': round(cuts / dur * 10, 1),
        'mean_luma': round(sum(luma) / len(luma)),
        'lufs': float(lufs[-1]) if lufs else None,
    }


def flags(m):
    out = []
    for k, (lo, hi) in LIMITS.items():
        v = m.get(k)
        if v is None:
            continue
        if lo is not None and v < lo:
            out.append(f'{k} {v} < {lo}')
        if hi is not None and v > hi:
            out.append(f'{k} {v} > {hi}')
    return out


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a.endswith('.mp4')]
    res = {}
    for p in args:
        name = p.rsplit('/', 1)[-1].removesuffix('.mp4')
        m = measure(p)
        m['flags'] = flags(m)
        res[name] = m
        print(f"{name:24} {m['duration_s']:5}s voice@{m['first_voice_s']:<4} gap{m['longest_gap_s']:<5} "
              f"speech{m['sound_ratio']:<5} cuts/10s {m['cuts_per_10s']:<5} luma {m['mean_luma']:<4} {m['lufs']} LUFS"
              f"  {'OK' if not m['flags'] else 'FLAG: ' + '; '.join(m['flags'])}")
    if '--json' in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1)
