"""Week 4 (Thu 31 Dec 2026 – Wed 6 Jan 2027) — 8 new renders (7 new reels + w3-11 rebuilt with teases); the other 14 slots reuse unposted week-3 reels (see reuse.json). Writes spec/<id>.json, vo_lines.json and items.json (queue metadata).
python3 build.py   (run from pipeline/w4)
Rules applied (LEARNINGS 2026-12-22): suspense to the first payoff (3–4 s timers with motion, first answer ~8–12 s, not < 8 s),
accusation hooks on famous beliefs (AB3 tests it against the neutral label on Real/Fake), open-loop tease after reveal 1,
classic Spot the Lie (statement by statement, own photo each, spotlight during the timer — fast lie retired), no no-timer reels,
share CTA vs comment CTA (AB4), Part 1 at 19:00 -> Part 2 at 07:00, unanswered bonus questions, loop endings.
"""
import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
VO = '/home/claude/sb/sbw4/vo'
os.makedirs(OUT + '/spec', exist_ok=True)
SPECS, VOL, ITEMS = {}, {}, []
RF = ('REAL', 'FAKE'); TF = ('TRUE', 'FALSE')


def seg_plan(plan, end):
    lines, k = [], 0
    for p in plan:
        if 'en' in p:
            p['seg'] = k; lines.append(p['en']); k += 1
    end = dict(end); end['seg'] = k; lines.append(end['en'])
    return plan, end, lines


def add(id, tpl, theme, meta, plan, end, item):
    hook_media = plan[0].get('media') or meta.get('hookImg')
    if hook_media and 'media' not in end: end = dict(end, media=hook_media)  # loop: end card over the opening image
    plan, end, lines = seg_plan(plan, end)
    SPECS[id] = dict(vo_dir=VO, prefix=id, n_segs=len(lines), theme=theme, meta=meta, plan=plan, end=end, speed=1.0, tpl=tpl)
    VOL[id] = lines
    ITEMS.append(dict(id=id, tpl=tpl, **item))


def T(n=3):
    return {'gap': n, 'kind': 'timer'}


def ts(u, b, e, s, c, v):  # topic scorecard (TOPICS.md §3)
    return {'universal': u, 'belief': b, 'emotion': e, 'share': s, 'comment': c, 'visual': v, 'total': u + b + e + s + c + v}


def rapid(id, theme, series, hookA, hookB, hookImg, hook_en, rounds, end_en, item, opts=RF, label='COMMENT REAL OR FAKE', timers=(3, 3)):
    plan = [{'kind': 'hook', 'hold': .1, 'en': hook_en, 'media': hookImg}]
    for i, r in enumerate(rounds):
        plan.append({'kind': 'q', 'hold': .1, 'media': r['img'], 'img': r['img'], 'claim': r['claim'], 'en': r.get('q', r['claim']),
                     'opts': list(opts), 'ans': r['ans'], 'verdict': opts[r['ans']], 'vgood': r['ans'] == 0})
        plan.append(T(timers[i]))
        plan.append({'kind': 'a', 'hold': .35, 'en': r['a']})
    meta = {'series': series, 'hookA': hookA, 'hookB': hookB, 'hookImg': hookImg, 'timerLabel': label}
    add(id, 'rapid', theme, meta, plan, {'en': end_en, 'media': hookImg}, item)


def ladder(id, theme, hook, levels, end_en, item, timer=(3, 3, 3)):
    plan = [{'kind': 'hook', 'hold': .1, **hook}]
    for i, (q, a) in enumerate(levels):
        plan.append({'kind': 'q', 'hold': .1, **q}); plan.append(T(timer[i])); plan.append({'kind': 'a', 'hold': .35, **a})
    add(id, 'ladder', theme, {'levels': ['90%', '50%', '1%']}, plan, {'en': end_en}, item)


def lie(id, case, hook_en, hook_media, cards, lie_i, reveal_en, fix_en, fix_media, was, big, sm, true_en, true_media, end_en, item, timer=2):
    """classic v2: each statement read with its own full-bleed photo, short 'which one?' ask, 3 s spotlight timer (no dim), reveal ~11 s"""
    plan = [{'kind': 'hook', 'hold': .1, 'en': hook_en, 'media': hook_media}]
    for c in cards:
        plan.append({'kind': 's', 'hold': .12, 's': c['s'], 'img': c['img'], 'en': c['en'], 'media': c['img']})
    plan += [T(timer),
             {'kind': 'reveal', 'hold': .15, 'en': reveal_en},
             {'kind': 'fix', 'hold': .35, 'en': fix_en, 'media': fix_media},
             {'kind': 'true', 'hold': .3, 'en': true_en, 'media': true_media}]
    meta = {'case': case, 'hook': 'SPOT<br>THE LIE', 'lie': lie_i, 'was': was, 'big': big, 'sm': sm, 'mode': 'classic',
            'timerLabel': 'WHICH ONE IS THE LIE? 1, 2 OR 3'}
    add(id, 'lie', 'gold', meta, plan, {'en': end_en}, item); SPECS[id]['speed'] = 1.08


def mandela(id, hook_a, hook_b, hook_en, hook_media, rounds, end_en, item):
    plan = [{'kind': 'hook', 'hold': .1, 'a': hook_a, 'b': hook_b, 'en': hook_en, 'media': hook_media}]
    for r in rounds:
        plan.append({'kind': 'q', 'hold': .1, 'q': r['q'], 'opts': r['opts'], 'ans': r['ans'], 'note': r['note'], 'en': r['en'], 'media': r['media']})
        plan.append(T(r.get('timer', 3)))
        plan.append({'kind': 'a', 'hold': .35, 'en': r['a'], **({'media': r['amedia']} if r.get('amedia') else {})})
    add(id, 'mandela', 'gold', {}, plan, {'en': end_en}, item)


TEASE = ' But the next one fools almost everyone.'

# ======================= THU 31 DEC (New Year's Eve) — 12:00, YouTube priority =======================
rapid('w4-02-rf-newyear-world', 'gold', 'REAL OR FAKE?', 'NOT<br>TONIGHT?', 'REAL OR FAKE · NEW YEAR', 'w4_earth.jpg',
      'You think the whole world hits 2027 tonight.',
      [dict(img='w4_samoa.jpg', claim='Samoa once skipped a whole day.', ans=0,
            a='Real. In 2011, it jumped from December twenty-ninth to the thirty-first.' + TEASE),
       dict(img='w4_lalibela.jpg', claim='Every country starts its new year on 1 January.', ans=1,
            a="Fake. Ethiopia's New Year is in September. There, it's 2019.")],
      'Send this before midnight. Not everyone hits 2027 tonight.',
      dict(title='New Year around the world: real or fake', format='Real/Fake', topic='seasonal', angle='new year around the world',
           slot='2026-12-31T12:00:00+07:00', yt_title='Did Samoa really skip a whole day in 2011?',
           caption="New Year real or fake: did Samoa really skip a whole day of the calendar? Does every country start its year on 1 January?\n\nComment REAL or FAKE, then send it to a friend before midnight.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 9, 7, 8, 7, 6), mix='test', ab_test='AB3-B hook: accusation; AB4-B end CTA: share; AB5-B yt_title: myth question'))

# ======================= FRI 1 JAN (New Year's Day) — 12:00 =======================
rapid('w4-05-tf-january', 'silver', 'TRUE OR FALSE?', 'JANUARY<br>MYTH?', 'TRUE OR FALSE · NEW YEAR', 'w4_rainy.jpg',
      "You fall for this every January.",
      [dict(img='w4_calendar.jpg', claim='A 2021 calendar works perfectly for 2027.', ans=0,
            a='True. Both start on a Friday, and neither is a leap year. But the next one fools almost everyone.'),
       dict(img='w4_rainy.jpg', claim='Science proved Blue Monday is the saddest day of the year.', ans=1,
            a="False. It started as a travel company's press release in 2005.")],
      "Still believe in Blue Monday? Type yes or no.",
      dict(title='January myths: true or false', format='True/False', topic='seasonal', angle='new year myths',
           slot='2027-01-01T12:00:00+07:00', yt_title='Can you spot the January myth everyone believes?',
           caption="New Year true or false: does an old 2021 calendar really work for 2027? Is Blue Monday really the saddest day of the year?\n\nStill believe in Blue Monday? Type yes or no.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 9, 7, 7, 7, 6), mix='winner', ab_test='AB5-A yt_title: challenge question'),
      opts=TF, label='COMMENT TRUE OR FALSE')

# ======================= SAT 2 JAN — 12:00 =======================
rapid('w4-08-rf-food', 'gold', 'REAL OR FAKE?', 'THE CARROT<br>LIE?', 'REAL OR FAKE · FOOD', 'w4_carrots.jpg',
      'Your mum lied to you about carrots.',
      [dict(img='w4_tomatoes.jpg', claim='Tomatoes were once sold as medicine pills.', ans=0,
            a='Real. Tomato pills were sold as medicine in the 1830s.' + TEASE),
       dict(img='w4_carrots.jpg', claim='Carrots help you see in the dark.', ans=1,
            a='Fake. Britain spread that story in World War Two, to hide its radar.')],
      'Still eating carrots for night vision? Type yes or no. Your mum lied to you about carrots.',
      dict(title='Food myths: real or fake', format='Real/Fake', topic='food', angle='food myths',
           slot='2027-01-02T12:00:00+07:00', yt_title='Do carrots really help you see in the dark?',
           caption="Food real or fake: were tomatoes really sold as medicine? Do carrots actually help you see in the dark?\n\nStill eating carrots for night vision? Type yes or no.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 10, 7, 8, 8, 6), mix='test', ab_test='AB3-B hook: accusation; AB5-B yt_title: myth question'))

# ======================= SUN 3 JAN (perihelion day) — 12:00 / 19:00 =======================
rapid('w4-11-rf-perihelion', 'silver', 'REAL OR FAKE?', 'WINTER<br>BACKWARDS?', 'REAL OR FAKE · SPACE', 'w4_sun.jpg',
      "You've got winter backwards.",
      [dict(img='w4_earth.jpg', claim='Earth is closest to the Sun in January.', ans=0,
            a='Real. Right now. About five million kilometres closer than in July.' + TEASE),
       dict(img='w4_iss.jpg', claim="There's no gravity on the Space Station.", ans=1,
            a="Fake. Gravity up there is about ninety percent of Earth's. Astronauts float because they're falling.")],
      "Send this to someone who blames winter on distance. You've got winter backwards.",
      dict(title='Space myths: real or fake', format='Real/Fake', topic='space', angle='space myths',
           slot='2027-01-03T12:00:00+07:00', yt_title='Is Earth really closest to the Sun in January?',
           caption="Space real or fake: is Earth really closest to the Sun in January? Is there really no gravity on the Space Station?\n\nComment REAL or FAKE, then send it to someone who blames winter on distance.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 10, 7, 8, 7, 7), mix='test', ab_test='AB3-B hook: accusation; AB4-B end CTA: share; AB5-B yt_title: myth question'))

mandela('w4-12-mandela-sayings-p1', 'YOU SAY|THESE WRONG', '> PART 1/2. BE HONEST.',
        "You've been saying these wrong. Part one.", 'w4_coins.jpg',
        [dict(q='THE BIBLE SAYS...', opts=['"MONEY IS THE ROOT OF ALL EVIL"', '"THE LOVE OF MONEY IS..."'], ans=1, note='!! "THE LOVE OF MONEY"',
              media='w4_coins.jpg', amedia='w4_kjv.jpg', timer=4,
              en='The Bible. Money is the root of all evil... or, the love of money is?',
              a='The love of money.' + TEASE),
         dict(q='THE ORIGINAL PROVERB...', opts=['"CURIOSITY KILLED THE CAT"', '"CARE KILLED THE CAT"'], ans=1, note='!! "CARE" MEANT WORRY',
              media='w4_kitten.jpg', amedia='w4_kitten.jpg', timer=3,
              en='Curiosity killed the cat... or, care killed the cat?',
              a='Care. Ben Jonson, 1598. Care meant worry.')],
        "Part two tomorrow morning: the pudding. Follow for it.",
        dict(title='Sayings you get wrong, part 1', format='Mandela Effect', topic='language', angle='misquotes',
             slot='2027-01-03T19:00:00+07:00', yt_title='Does the Bible say "Money is the root of all evil"?',
             caption="Sayings you've been getting wrong, part 1: the root of all evil and the curious cat. Be honest, which one got you?\n\nType A or B. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
             topic_score=ts(10, 9, 8, 8, 8, 5), mix='winner', series='sayings 1/2'))

# ======================= MON 4 JAN — 07:00 =======================
mandela('w4-13-mandela-sayings-p2', 'STILL|SAYING IT WRONG', '> PART 2/2', 'Part two. The one everyone cuts short.', 'w4_pudding.jpg',
        [dict(q='THE ORIGINAL SAYING...', opts=['"THE PROOF IS IN THE PUDDING"', '"...IS IN THE EATING"'], ans=1, note='!! PROOF OF THE PUDDING IS IN THE EATING',
              media='w4_pudding.jpg', amedia='w4_pudding.jpg', timer=4,
              en='The proof is in the pudding... or, the proof of the pudding is in the eating?',
              a='In the eating. You only know a pudding is good by tasting it. But the last one is worse.'),
         dict(q='CHURCHILL, 1940...', opts=['"BLOOD, SWEAT AND TEARS"', '"BLOOD, TOIL, TEARS AND SWEAT"'], ans=1, note='!! FOUR WORDS, NOT THREE',
              media='w4_westminster.jpg', amedia='w4_westminster.jpg', timer=3,
              en='Churchill in 1940. I have nothing to offer but blood, sweat and tears... or, blood, toil, tears and sweat?',
              a='Blood, toil, tears and sweat. Four words, not three.')],
        "Which one got you? Type A or B. You've been saying these wrong.",
        dict(title='Sayings you get wrong, part 2', format='Mandela Effect', topic='language', angle='misquotes',
             slot='2027-01-04T07:00:00+07:00', yt_title='Did Churchill really say "blood, sweat and tears"?',
             caption="Sayings you've been getting wrong, part 2: the pudding and Churchill's famous line.\n\nType A or B: which one got you?\n\nSTILL BELIEVE?",
             topic_score=ts(9, 9, 8, 8, 8, 5), mix='winner', series='sayings 2/2'))

# ======================= TUE 5 JAN — 12:00 =======================
rapid('w4-17-rf-animals', 'silver', 'REAL OR FAKE?', 'CARTOONS<br>LIED?', 'REAL OR FAKE · ANIMALS', 'w4_bull2.jpg',
      'Cartoons lied to you about this animal.',
      [dict(img='koala.jpg', claim='Koala fingerprints look almost exactly like ours.', ans=0,
            a='Real. Even under a microscope, experts struggle to tell them apart.' + TEASE),
       dict(img='w4_bull2.jpg', claim='Bulls charge because they hate the colour red.', ans=1,
            a="Fake. Bulls can't even see red. It's the moving cape.")],
      'Send this to someone who still believes the red cape. Cartoons lied to you about this animal.',
      dict(title='Animal myths: real or fake', format='Real/Fake', topic='animals', angle='animal myths',
           slot='2027-01-05T12:00:00+07:00', yt_title='Do bulls really hate the colour red?',
           caption="Animal real or fake: do koalas really have fingerprints like ours? Do bulls really hate the colour red?\n\nComment REAL or FAKE, then send it to someone who still believes the red cape.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 10, 7, 8, 7, 7), mix='test', ab_test='AB3-B hook: accusation; AB4-B end CTA: share; AB5-B yt_title: myth question'))

# ======================= WED 6 JAN — 12:00: w3-11 rebuilt with teases (ladders lost viewers 0.4–1.5 s after answer 1) =======================
ladder('w4-20-ladder-geo', 'silver',
       {'big': '1%', 'l1': 'PASS LEVEL 3', 'l2': 'YOUR MAP IS LYING', 'en': 'Your map is lying. Can you pass level three?', 'media': 'w3_mercator.jpg'},
       [({'k1': 'AUSTRALIA', 'k2': 'What is its capital?', 'en': "Level one. Australia's capital?", 'media': 'w3_canberra.jpg'},
         {'big': 'CANBERRA', 'small': 'NOT SYDNEY. LEVEL 2 FOOLS HALF.', 'size': 230, 'en': 'Canberra. Not Sydney. Level two fools half of you.', 'media': 'w3_canberra.jpg'}),
        ({'k1': 'GREENLAND VS AFRICA', 'k2': 'How much bigger is Africa?', 'en': 'Level two. How much bigger is Africa than Greenland?', 'media': 'w3_greenland.jpg'},
         {'big': '14×', 'small': 'ONLY 1% GET LEVEL 3', 'size': 330, 'en': 'Fourteen times. Level three? Only one percent.', 'media': 'africa.jpg'}),
        ({'k1': 'BIGGEST DESERT', 'k2': 'On the whole planet?', 'en': 'Level three. The biggest desert on Earth?', 'media': 'w3_antarctica.jpg'},
         {'big': 'ANTARCTICA', 'small': 'DESERT = LITTLE RAIN, NOT HEAT', 'size': 190, 'en': 'Antarctica. Deserts are about rain, not heat.', 'media': 'w3_antarctica.jpg'})],
       'Send this to someone who said Sydney.',
       dict(title='Your map is lying: can you pass level 3?', format='1% vs 99%', topic='geography', angle='mental map',
            slot='2027-01-06T12:00:00+07:00', yt_title='Can only 1% pass this map quiz?',
            caption="Your map has been lying to you: Australia's capital, Greenland versus Africa, and the biggest desert on Earth.\n\nType 1, 2 or 3: the level that got you. Then send it to someone who said Sydney.\n\nSTILL BELIEVE?",
            topic_score=ts(10, 9, 7, 8, 7, 7), mix='test', ab_test='AB4-B end CTA: share; AB5-A yt_title: challenge question; ladder tease test'), timer=(3, 2, 3))

for k, s in SPECS.items():
    json.dump(s, open(f'{OUT}/spec/{k}.json', 'w'), indent=1, ensure_ascii=False)
json.dump(VOL, open(OUT + '/vo_lines.json', 'w'), indent=1, ensure_ascii=False)
json.dump(ITEMS, open(OUT + '/items.json', 'w'), indent=1, ensure_ascii=False)
for i in ITEMS:
    assert len(i['yt_title']) <= 60 and i['yt_title'].endswith('?'), i['yt_title']
    assert i['topic_score']['total'] >= 35, i['id']
print(len(SPECS), 'specs;', sum(len(v) for v in VOL.values()), 'VO lines;', 'min topic score', min(i['topic_score']['total'] for i in ITEMS))
