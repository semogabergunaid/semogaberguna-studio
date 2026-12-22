"""Week 3 (Thu 24 – Wed 30 Dec 2026) — 21 reels. Writes spec/<id>.json, vo_lines.json and items.json (queue metadata).
python3 build.py   (run from pipeline/w3)
Rules applied (LEARNINGS 2026-12-22): suspense to the first payoff (3–4 s timers with motion, first answer ~8–12 s, not < 8 s),
accusation hooks on famous beliefs (AB3 tests it against the neutral label on Real/Fake), open-loop tease after reveal 1,
classic Spot the Lie (statement by statement, own photo each, spotlight during the timer — fast lie retired), no no-timer reels,
share CTA vs comment CTA (AB4), Part 1 at 19:00 -> Part 2 at 07:00, unanswered bonus questions, loop endings.
"""
import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
VO = '/home/claude/sb/sbw3/vo'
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
D = '2026-12-'

# ======================= THURSDAY 24 DEC (Christmas Eve) =======================
rapid('w3-01-rf-xmaseve', 'gold', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'CHRISTMAS EVE EDITION', 'w3_fullmoon.jpg',
      'Real or fake? Christmas Eve edition.',
      [dict(img='w3_fullmoon.jpg', claim="The Christmas Eve full moon is the biggest of 2026.", ans=0,
            a='Real. The closest full moon since 2018.' + TEASE),
       dict(img='w2_santa_nast.jpg', claim='Christmas has always been a US federal holiday.', ans=1,
            a='Fake. It only became one in 1870.')],
      'Bonus: in which country do millions watch Donald Duck every Christmas Eve? Comment your guess.',
      dict(title='Real or Fake: Christmas Eve edition', format='Real/Fake', topic='seasonal', angle='christmas myths',
           slot=D + '24T07:00:00+07:00', yt_title='Is the Christmas Eve full moon the biggest of 2026?',
           caption="Christmas Eve real or fake: is tonight's full moon the biggest of the year? And has Christmas always been a US holiday?\n\nBonus: in which country do millions watch Donald Duck every Christmas Eve? Comment your guess.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 7, 7, 7, 7, 8), mix='winner', ab_test='AB3-A hook: neutral label'))

lie('w3-02-lie-xmasmovies', 'CHRISTMAS MOVIES', 'One of these movie facts is a lie.', 'w2_cinema_1940s.jpg',
    [dict(s="Home Alone's house is a real family home near Chicago.", en='One. The Home Alone house is a real home.', img='w3_homealone_house.jpg'),
     dict(s='Jim Carrey needed a CIA torture trainer to survive the Grinch make-up.', en='Two. The Grinch make-up needed a C.I.A. torture trainer.', img='w3_makeup.jpg'),
     dict(s='Elf was a box-office flop.', en='Three. Elf was a flop.', img='w2_cinema_1940s.jpg')],
    2, 'Number three.', 'Elf made over two hundred million dollars, on a thirty-three million budget.', 'w2_cinema_1940s.jpg',
    '“A FLOP”', '$220M+', 'On a $33 million budget.', 'The real house and the C.I.A. trainer? Both true.', 'w3_homealone_house.jpg',
    'Send this to someone who picked the Grinch.',
    dict(title='Christmas movies: spot the lie', format='Spot the Lie', topic='pop culture', angle='movie secrets',
         slot=D + '24T12:00:00+07:00', yt_title='Which Christmas movie secret is a lie?',
         caption="Christmas movie secrets: Home Alone, The Grinch and Elf. Two are true, one is a lie.\n\nComment 1, 2 or 3. Then send it to the friend who got it wrong.\n\nSTILL BELIEVE?",
         topic_score=ts(10, 8, 8, 8, 7, 6), mix='test', ab_test='AB4-B end CTA: share'))

mandela('w3-03-mandela-movies-p1', 'YOU QUOTED|THESE WRONG', '> PART 1/2. BE HONEST.',
        "You've been quoting these wrong your whole life. Part one.", 'filmreel.jpg',
        [dict(q='JAWS (1975)...', opts=['"WE\'RE GONNA NEED..."', '"YOU\'RE GONNA NEED..."'], ans=1, note='!! IT WAS "YOU\'RE"', media='shark.jpg', amedia='pacific.jpg', timer=4,
              en="Jaws. We're gonna need a bigger boat... or, you're gonna need a bigger boat?",
              a="You're. Not we." + TEASE),
         dict(q='FORREST GUMP: "LIFE..."', opts=['"...IS LIKE A BOX"', '"...WAS LIKE A BOX"'], ans=1, note='!! "WAS", NOT "IS"', media='w3_chocolates.jpg', amedia='w2_cinema_1940s.jpg', timer=3,
              en='Forrest Gump. Life is like a box of chocolates... or, life was?',
              a='Was. Life was like a box of chocolates.')],
        "Part two tomorrow: Star Trek and Oz. Follow for it.",
        dict(title="Movie lines you quote wrong, part 1", format='Mandela Effect', topic='pop culture', angle='misquotes',
             slot=D + '24T19:00:00+07:00', yt_title='Did Jaws really say "We\'re gonna need a bigger boat"?',
             caption="Movie lines you've been quoting wrong, part 1: Jaws and Forrest Gump. Be honest, which one got you?\n\nType A or B. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
             topic_score=ts(10, 10, 8, 8, 8, 5), mix='winner', series='misquotes 1/2'))

# ======================= FRIDAY 25 DEC (Christmas Day) =======================
mandela('w3-04-mandela-movies-p2', 'STILL|QUOTING WRONG', '> PART 2/2', 'Part two. The one everyone gets wrong.', 'filmreel.jpg',
        [dict(q='STAR TREK: DOES KIRK SAY...', opts=['"BEAM ME UP, SCOTTY"', 'NEVER THAT EXACT LINE'], ans=1, note='!! NOT IN THE ORIGINAL SERIES', media='w2_earth_orbit.jpg', amedia='moon.jpg', timer=4,
              en='Star Trek. Does Captain Kirk ever say, beam me up, Scotty?',
              a='Never. Not those exact words, in the whole original series. But the last one is worse.'),
         dict(q='WIZARD OF OZ: "TOTO..."', opts=['"I DON\'T THINK WE\'RE..."', '"I\'VE A FEELING WE\'RE..."'], ans=1, note='!! "I\'VE A FEELING"', media='w3_tornado.jpg', amedia='w2_oz_cover.jpg', timer=3,
              en="The Wizard of Oz. Toto, I don't think we're in Kansas anymore... or, Toto, I've a feeling we're not in Kansas anymore?",
              a="I've a feeling. Toto, I've a feeling we're not in Kansas anymore.")],
        'Which one got you? Type A or B.',
        dict(title="Movie lines you quote wrong, part 2", format='Mandela Effect', topic='pop culture', angle='misquotes',
             slot=D + '25T07:00:00+07:00', yt_title='Did Captain Kirk ever say "Beam me up, Scotty"?',
             caption="Movie lines you've been quoting wrong, part 2: Star Trek and The Wizard of Oz.\n\nType A or B: which one got you?\n\nSTILL BELIEVE?",
             topic_score=ts(10, 9, 8, 8, 8, 5), mix='winner', series='misquotes 2/2'))

rapid('w3-05-rf-animals', 'silver', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'ANIMAL EDITION', 'w3_camel.jpg',
      'Real or fake? Animal edition.',
      [dict(img='octopus.jpg', claim='Octopuses have three hearts.', ans=0, a='Real. Three hearts, and blue blood.' + TEASE),
       dict(img='w3_camel.jpg', claim='Camels store water in their humps.', ans=1, a='Fake. The hump is fat, not water.')],
      'Bonus: does a goldfish really have a three-second memory? Comment yes or no.',
      dict(title='Real or Fake: animal edition', format='Real/Fake', topic='animals', angle='animal myths',
           slot=D + '25T12:00:00+07:00', yt_title='Do camels really store water in their humps?',
           caption="Animal real or fake: do octopuses really have three hearts? Do camels store water in their humps?\n\nBonus: does a goldfish really have a three-second memory? Comment yes or no.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 7, 7, 7, 7), mix='winner', ab_test='AB3-A hook: neutral label'))

lie('w3-06-lie-history-p1', 'HISTORY MYTHS · 1/2', 'History class lied. One is fake. Part one.', 'w3_eiffel_build.jpg',
    [dict(s='The Eiffel Tower was only meant to stand for 20 years.', en='One. The Eiffel Tower was meant to last twenty years.', img='w3_eiffel_build.jpg'),
     dict(s='Ancient Romans had fast-food counters.', en='Two. Romans had fast-food counters.', img='w3_thermopolium.jpg'),
     dict(s='Einstein failed maths at school.', en='Three. Einstein failed maths.', img='w3_blackboard.jpg')],
    2, 'Number three.', 'He said he never failed in mathematics. He had mastered calculus before fifteen.', 'w3_blackboard.jpg',
    '“FAILED MATHS”', 'NEVER', 'Calculus mastered before age 15.', 'The twenty-year tower and Roman fast food? Both true.', 'w3_thermopolium.jpg',
    "Part two tomorrow morning: the explorer myth. Follow so you don't miss it.",
    dict(title='History myths: spot the lie, part 1', format='Spot the Lie', topic='history', angle='history myths',
         slot=D + '25T19:00:00+07:00', yt_title='Did Einstein really fail maths at school?',
         caption="History class lied to you, part 1: the Eiffel Tower, Roman fast food and Einstein's maths. One is a lie.\n\nComment 1, 2 or 3. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
         topic_score=ts(10, 9, 7, 8, 7, 6), mix='winner', series='history myths 1/2'))

# ======================= SATURDAY 26 DEC (Boxing Day) =======================
lie('w3-07-lie-history-p2', 'HISTORY MYTHS · 2/2', 'Part two. One of these is a lie.', 'w3_santamaria.jpg',
    [dict(s='Ancient Olympic athletes competed naked.', en='One. Olympians competed naked.', img='w3_olympia.jpg'),
     dict(s='Columbus sailed to prove the Earth was round.', en='Two. Columbus sailed to prove Earth was round.', img='w3_santamaria.jpg'),
     dict(s='The Statue of Liberty used to be copper-brown.', en='Three. Lady Liberty used to be copper brown.', img='w3_liberty.jpg')],
    1, 'Number two.', 'Educated Europeans already knew it was round. The argument was about its size.', 'w3_santamaria.jpg',
    '“TO PROVE IT ROUND”', 'KNOWN', 'The debate was how big Earth is.', 'Naked Olympians and a copper Liberty? Both true.', 'w3_liberty.jpg',
    'Did you pick number two? Type yes or no. History class lied to you.',
    dict(title='History myths: spot the lie, part 2', format='Spot the Lie', topic='history', angle='history myths',
         slot=D + '26T07:00:00+07:00', yt_title='Did Columbus really sail to prove the Earth was round?',
         caption="History myths, part 2: naked Olympians, Columbus and the Statue of Liberty. One is a lie.\n\nDid you pick number two? Type yes or no.\n\nSTILL BELIEVE?",
         topic_score=ts(10, 9, 7, 7, 8, 6), mix='winner', series='history myths 2/2'))

rapid('w3-08-rf-xmasfood', 'gold', 'REAL OR FAKE?', 'BLAME<br>THE TURKEY?', 'REAL OR FAKE', 'w3_turkey_roast.jpg',
      "You've been blaming the turkey for years.",
      [dict(img='w3_cranberry.jpg', claim='Fresh cranberries can bounce.', ans=0, a='Real. Tiny air pockets inside make fresh ones bounce.' + TEASE),
       dict(img='w3_turkey_roast.jpg', claim='Turkey makes you sleepy because of tryptophan.', ans=1,
            a="Fake. Turkey has no more of it than chicken. It's the giant meal.")],
      "Still blaming the turkey? Type yes or no. You've been blaming the turkey for years.",
      dict(title='Christmas food: real or fake', format='Real/Fake', topic='food', angle='food myths',
           slot=D + '26T12:00:00+07:00', yt_title='Does turkey really make you sleepy?',
           caption="Christmas dinner real or fake: do fresh cranberries really bounce? Does turkey make you sleepy?\n\nStill blaming the turkey? Type yes or no.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 10, 7, 8, 8, 6), mix='test', ab_test='AB3-B hook: accusation'))

rapid('w3-09-tf-science-p1', 'silver', 'TRUE OR FALSE?', 'TRUE<br>OR FALSE?', 'SCHOOL MYTHS · PART 1/2', 'w3_lightning.jpg',
      'School taught you these. True or false? Part one.',
      [dict(img='w3_lightning.jpg', claim='Lightning never strikes the same place twice.', ans=1,
            a='False. The Empire State Building gets hit about twenty times a year. But the next one sounds even more fake.'),
       dict(img='w2_bananas.jpg', claim='Bananas are slightly radioactive.', ans=0, a='True. A tiny bit of natural potassium-forty. Totally harmless.')],
      "Part two tomorrow morning: the winter hat myth. Follow so you don't miss it.",
      dict(title='Science myths: true or false, part 1', format='True/False', topic='science', angle='school myths',
           slot=D + '26T19:00:00+07:00', yt_title='Can lightning really strike the same place twice?',
           caption="Science myths school taught you, part 1: can lightning strike the same place twice? Are bananas radioactive?\n\nComment TRUE or FALSE. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 7, 7, 7, 7), mix='winner', series='school myths 1/2'),
      opts=TF, label='COMMENT TRUE OR FALSE')

# ======================= SUNDAY 27 DEC =======================
rapid('w3-10-tf-science-p2', 'silver', 'TRUE OR FALSE?', 'TRUE<br>OR FALSE?', 'SCHOOL MYTHS · PART 2/2', 'w3_beanie.jpg',
      'Part two. The winter hat myth.',
      [dict(img='w3_beanie.jpg', claim='You lose most of your body heat through your head.', ans=1,
            a='False. Only about ten percent. Your head is not special. But the last one is the real surprise.'),
       dict(img='pacific.jpg', claim='Sound travels about four times faster in water than in air.', ans=0,
            a='True. Around fifteen hundred metres a second underwater.')],
      'Which one got you? Type one or two. School taught you these.',
      dict(title='Science myths: true or false, part 2', format='True/False', topic='science', angle='school myths',
           slot=D + '27T07:00:00+07:00', yt_title='Do you really lose most body heat through your head?',
           caption="Science myths, part 2: do you really lose most of your body heat through your head? And how fast is sound underwater?\n\nType 1 or 2: which one got you?\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 7, 7, 7, 6), mix='winner', series='school myths 2/2'),
      opts=TF, label='COMMENT TRUE OR FALSE')

ladder('w3-11-ladder-geo', 'silver',
       {'big': '1%', 'l1': 'PASS LEVEL 3', 'l2': 'YOUR MAP IS LYING', 'en': 'Your map is lying. Can you pass level three?', 'media': 'w3_mercator.jpg'},
       [({'k1': 'AUSTRALIA', 'k2': 'What is its capital?', 'en': "Level one. What's the capital of Australia?", 'media': 'w3_canberra.jpg'},
         {'big': 'CANBERRA', 'small': 'NOT SYDNEY. NOT MELBOURNE.', 'size': 230, 'en': 'Canberra. Not Sydney.', 'media': 'w3_canberra.jpg'}),
        ({'k1': 'GREENLAND VS AFRICA', 'k2': 'How much bigger is Africa?', 'en': 'Level two. How much bigger is Africa than Greenland?', 'media': 'w3_greenland.jpg'},
         {'big': '14×', 'small': 'FLAT MAPS STRETCH THE POLES', 'size': 330, 'en': 'Fourteen times. Flat maps stretch the poles.', 'media': 'africa.jpg'}),
        ({'k1': 'BIGGEST DESERT', 'k2': 'On the whole planet?', 'en': 'Level three. What is the biggest desert on Earth?', 'media': 'w3_antarctica.jpg'},
         {'big': 'ANTARCTICA', 'small': "DESERT = LITTLE RAIN, NOT HEAT", 'size': 190, 'en': 'Antarctica. A desert is about how little rain falls, not heat.', 'media': 'w3_antarctica.jpg'})],
       'Send this to someone who said Sydney.',
       dict(title='Your map is lying: can you pass level 3?', format='1% vs 99%', topic='geography', angle='mental map',
            slot=D + '27T12:00:00+07:00', yt_title='Is Greenland really as big as Africa?',
            caption="Your map has been lying to you: Australia's capital, Greenland versus Africa, and the biggest desert on Earth.\n\nType 1, 2 or 3: the level that got you. Then send it to someone who said Sydney.\n\nSTILL BELIEVE?",
            topic_score=ts(10, 9, 7, 8, 7, 7), mix='test', ab_test='AB4-B end CTA: share; ladder with accusation hook'), timer=(3, 2, 3))

rapid('w3-12-rf-newyear-p1', 'gold', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'NEW YEAR · PART 1/2', 'w3_fireworks.jpg',
      'New Year around the world. Real or fake? Part one.',
      [dict(img='w3_grapes.jpg', claim='In Spain, people eat 12 grapes at midnight.', ans=0, a='Real. One grape for each chime of the clock.' + TEASE),
       dict(img='w3_timessquare.jpg', claim='The Times Square ball drop started in the 1990s.', ans=1, a='Fake. The first ball dropped in 1907.')],
      "Part two tomorrow morning. It's the one nobody believes. Follow so you don't miss it.",
      dict(title='New Year around the world, part 1', format='Real/Fake', topic='seasonal', angle='new year traditions',
           slot=D + '27T19:00:00+07:00', yt_title='Do people in Spain really eat 12 grapes at midnight?',
           caption="New Year around the world, part 1: do people in Spain really eat 12 grapes at midnight? When did the Times Square ball drop start?\n\nComment REAL or FAKE. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 7, 7, 7, 7, 7), mix='winner', series='new year 1/2', ab_test='AB3-A hook: neutral label'))

# ======================= MONDAY 28 DEC =======================
rapid('w3-13-rf-newyear-p2', 'gold', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'NEW YEAR · PART 2/2', 'w3_temple_bell.jpg',
      'Part two. The one nobody believes.',
      [dict(img='w3_temple_bell.jpg', claim='In Japan, temple bells ring 108 times at New Year.', ans=0,
            a='Real. One for each earthly desire, in Buddhist belief. But the last one is wilder.'),
       dict(img='w2_letterpress.jpg', claim="England's New Year has always been on 1 January.", ans=1,
            a="Fake. Until 1752, England's legal year started on 25 March.")],
      'Bonus: which country sees the New Year first? Comment your guess.',
      dict(title='New Year around the world, part 2', format='Real/Fake', topic='seasonal', angle='new year traditions',
           slot=D + '28T07:00:00+07:00', yt_title="Did England's New Year once start in March?",
           caption="New Year around the world, part 2: why do Japanese temple bells ring 108 times? And did England's year really start in March?\n\nBonus: which country sees the New Year first? Comment your guess.\n\nSTILL BELIEVE?",
           topic_score=ts(8, 9, 6, 7, 7, 6), mix='winner', series='new year 2/2'))

lie('w3-14-lie-inventions', 'INVENTIONS', 'One of these inventions is a lie.', 'w3_bubblewrap.jpg',
    [dict(s='Bubble wrap started as a failed wallpaper.', en='One. Bubble wrap began as wallpaper.', img='w3_bubblewrap.jpg'),
     dict(s='NASA invented Velcro.', en='Two. NASA invented Velcro.', img='w3_burdock.jpg'),
     dict(s='The microwave oven began with a melted chocolate bar.', en='Three. The microwave began with a melted chocolate bar.', img='w3_magnetron.jpg')],
    1, 'Number two.', 'A Swiss engineer invented it after burrs stuck to his dog. NASA just used it.', 'w3_burdock.jpg',
    '“NASA”', 'BURRS', 'George de Mestral, patented 1955.', 'The wallpaper and the melted chocolate? Both true.', 'w3_bubblewrap.jpg',
    'Send this to the friend who said NASA.',
    dict(title='Inventions: spot the lie', format='Spot the Lie', topic='weird facts', angle='invention origins',
         slot=D + '28T12:00:00+07:00', yt_title='Did NASA really invent Velcro?',
         caption="Invention secrets: bubble wrap, Velcro and the microwave. Two are true, one is a lie.\n\nComment 1, 2 or 3. Then send it to the friend who said NASA.\n\nSTILL BELIEVE?",
         topic_score=ts(9, 9, 7, 8, 7, 6), mix='test', ab_test='AB4-B end CTA: share'))

rapid('w3-15-rf-body-p1', 'silver', 'REAL OR FAKE?', 'YOUR OWN<br>BODY', 'REAL OR FAKE · PART 1/2', 'w3_silhouette.jpg',
      "You don't know your own body. Real or fake? Part one.",
      [dict(img='w3_silhouette.jpg', claim='Your body glows in the dark.', ans=0, a='Real. A faint glow, about a thousand times too weak to see.' + TEASE),
       dict(img='w3_hands.jpg', claim='Cracking your knuckles causes arthritis.', ans=1, a='Fake. A doctor cracked one hand for decades. No arthritis in either hand.')],
      "Part two tomorrow morning: the shaving myth. Follow so you don't miss it.",
      dict(title='Your body: real or fake, part 1', format='Real/Fake', topic='human body', angle='body myths',
           slot=D + '28T19:00:00+07:00', yt_title='Does cracking your knuckles cause arthritis?',
           caption="You don't know your own body, part 1: do humans really glow in the dark? Does cracking your knuckles cause arthritis?\n\nComment REAL or FAKE. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 7, 8, 8, 5), mix='test', series='body myths 1/2', ab_test='AB3-B hook: accusation'))

# ======================= TUESDAY 29 DEC =======================
rapid('w3-16-rf-body-p2', 'silver', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'YOUR BODY · PART 2/2', 'w3_razor.jpg',
      "Part two. You've believed this one for years.",
      [dict(img='w3_stomach.jpg', claim='Your stomach grows a new lining every few days.', ans=0,
            a='Real. Otherwise its own acid would eat it. But the last one fools almost everyone.'),
       dict(img='w3_razor.jpg', claim='Shaving makes hair grow back thicker.', ans=1, a='Fake. The cut tip just feels blunt. Same hair.')],
      "Did the shaving one get you? Type yes or no. You've believed it for years.",
      dict(title='Your body: real or fake, part 2', format='Real/Fake', topic='human body', angle='body myths',
           slot=D + '29T07:00:00+07:00', yt_title='Does shaving really make hair grow back thicker?',
           caption="Your body, part 2: does your stomach really grow a new lining every few days? Does shaving make hair thicker?\n\nDid the shaving one get you? Type yes or no.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 7, 7, 8, 5), mix='test', series='body myths 2/2', ab_test='AB3-B hook: accusation'))

rapid('w3-17-rf-space', 'silver', 'REAL OR FAKE?', 'WRONG<br>COLOUR?', 'REAL OR FAKE · SPACE', 'w3_sunwhite.jpg',
      "You've been drawing the Sun the wrong colour.",
      [dict(img='w3_forest.jpg', claim='Earth has more trees than the Milky Way has stars.', ans=0,
            a='Real. About three trillion trees. Up to four hundred billion stars.' + TEASE),
       dict(img='w3_sunwhite.jpg', claim='The Sun is yellow.', ans=1, a="Fake. It's white. Our air makes it look yellow.")],
      "Send this to someone who draws it yellow. You've been drawing the Sun the wrong colour.",
      dict(title='Space: real or fake', format='Real/Fake', topic='space', angle='space myths',
           slot=D + '29T12:00:00+07:00', yt_title='What colour is the Sun really?',
           caption="Space real or fake: are there really more trees on Earth than stars in our galaxy? And is the Sun actually yellow?\n\nComment REAL or FAKE, then send it to someone who draws the Sun yellow.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 10, 7, 8, 8, 6), mix='test', ab_test='AB3-B hook: accusation; AB4-B end CTA: share'))

mandela('w3-18-mandela-history-p1', 'THEY NEVER|SAID THAT', '> PART 1/2. BE HONEST.', "Famous lines that were never said. Part one.", 'w3_versailles.jpg',
        [dict(q='MARIE ANTOINETTE SAID...', opts=['"LET THEM EAT CAKE"', 'NO PROOF SHE SAID IT'], ans=1, note='!! NO EVIDENCE AT ALL', media='w3_versailles.jpg', timer=4,
              en='Did Marie Antoinette say, let them eat cake?',
              a='No proof she ever did. The line was in print when she was a child.' + TEASE),
         dict(q='SHERLOCK HOLMES, IN THE BOOKS...', opts=['"ELEMENTARY, MY DEAR WATSON"', 'NEVER SAYS IT'], ans=1, note='!! NOT IN ANY DOYLE STORY', media='sherlock.jpg', timer=3,
              en="In Conan Doyle's books, does Sherlock Holmes ever say, elementary, my dear Watson?",
              a='Never. Not once in all the stories.')],
        "Part two tomorrow morning: the monster's real name. Follow so you don't miss it.",
        dict(title='Famous lines never said, part 1', format='Mandela Effect', topic='history', angle='misquotes',
             slot=D + '29T19:00:00+07:00', yt_title='Did Marie Antoinette really say "Let them eat cake"?',
             caption="Famous lines that were never said, part 1: Marie Antoinette and Sherlock Holmes.\n\nType A or B: which one got you? Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
             topic_score=ts(10, 10, 8, 8, 8, 5), mix='winner', series='never said 1/2'))

# ======================= WEDNESDAY 30 DEC =======================
mandela('w3-19-mandela-history-p2', 'STILL|BELIEVE IT?', '> PART 2/2', "Part two. The monster's real name.", 'w3_frankenstein.jpg',
        [dict(q='"FRANKENSTEIN" IS THE NAME OF...', opts=['THE MONSTER', 'THE SCIENTIST'], ans=1, note='!! VICTOR FRANKENSTEIN', media='w3_frankenstein.jpg', timer=4,
              en='Frankenstein is the name of... the monster, or the scientist?',
              a='The scientist. Victor Frankenstein. His creature has no name. But the last one is worse.'),
         dict(q='"SURVIVAL OF THE FITTEST" WAS COINED BY...', opts=['CHARLES DARWIN', 'HERBERT SPENCER'], ans=1, note='!! SPENCER, 1864', media='w3_finches.jpg', timer=3,
              en='Survival of the fittest. Coined by Charles Darwin... or Herbert Spencer?',
              a='Herbert Spencer, in 1864. Darwin borrowed it later.')],
        'Which one got you? Type A or B. Still believe it?',
        dict(title='Famous lines never said, part 2', format='Mandela Effect', topic='history', angle='misquotes',
             slot=D + '30T07:00:00+07:00', yt_title='Who really coined "survival of the fittest"?',
             caption="Famous lines, part 2: is Frankenstein the monster or the scientist? And who really coined \"survival of the fittest\"?\n\nType A or B: which one got you?\n\nSTILL BELIEVE?",
             topic_score=ts(9, 9, 7, 7, 8, 5), mix='winner', series='never said 2/2'))

rapid('w3-20-rf-dinos', 'gold', 'REAL OR FAKE?', 'DINOSAURS<br>WRONG?', 'REAL OR FAKE', 'w3_trex_skel.jpg',
      'Movies taught you dinosaurs wrong. Real or fake?',
      [dict(img='w3_stegosaurus.jpg', claim='T. rex lived closer to us than to Stegosaurus.', ans=0,
            a='Real. Stegosaurus was gone more than eighty million years before T. rex.' + TEASE),
       dict(img='w3_pteranodon.jpg', claim='Pterodactyls were dinosaurs.', ans=1, a='Fake. Flying reptiles, but not dinosaurs.')],
      'Bonus: was a real Velociraptor bigger or smaller than a turkey? Comment your guess.',
      dict(title='Dinosaurs: real or fake', format='Real/Fake', topic='science', angle='dinosaur myths',
           slot=D + '30T12:00:00+07:00', yt_title='Was the pterodactyl really a dinosaur?',
           caption="Dinosaur real or fake: did T. rex live closer to us than to Stegosaurus? Were pterodactyls dinosaurs?\n\nBonus: was a real Velociraptor bigger or smaller than a turkey? Comment your guess.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 7, 7, 8, 7), mix='test', ab_test='AB3-B hook: accusation'))

lie('w3-21-lie-nye', "NEW YEAR'S EVE", "New Year's Eve. One of these is a lie.", 'w3_fireworks.jpg',
    [dict(s='Kiribati is the first country to see the New Year.', en='One. Kiribati sees the New Year first.', img='w3_kiritimati.jpg'),
     dict(s='Fireworks were invented in China.', en='Two. China invented fireworks.', img='w3_fireworks.jpg'),
     dict(s='A monk called Dom Pérignon invented champagne.', en='Three. A monk invented champagne.', img='w3_champagne.jpg')],
    2, 'Number three.', 'No proof. An English scientist described making wine sparkle back in 1662.', 'w3_champagne.jpg',
    '“INVENTED IT”', 'MYTH', 'Sparkling wine was described in 1662.', 'Kiribati first, and fireworks from China? Both true.', 'w3_fireworks.jpg',
    'Send this to the friend opening champagne tomorrow.',
    dict(title="New Year's Eve: spot the lie", format='Spot the Lie', topic='seasonal', angle='new year traditions',
         slot=D + '30T19:00:00+07:00', yt_title='Did a monk really invent champagne?',
         caption="New Year's Eve spot the lie: Kiribati, fireworks and Dom Pérignon. Two are true, one is a lie.\n\nComment 1, 2 or 3, then send it to the friend opening champagne tomorrow.\n\nSTILL BELIEVE?",
         topic_score=ts(9, 8, 7, 8, 7, 7), mix='winner', ab_test='AB4-B end CTA: share'))

for k, s in SPECS.items():
    json.dump(s, open(f'{OUT}/spec/{k}.json', 'w'), indent=1, ensure_ascii=False)
json.dump(VOL, open(OUT + '/vo_lines.json', 'w'), indent=1, ensure_ascii=False)
json.dump(ITEMS, open(OUT + '/items.json', 'w'), indent=1, ensure_ascii=False)
assert len(ITEMS) == 21 and len({i['slot'] for i in ITEMS}) == 21
for i in ITEMS:
    assert len(i['yt_title']) <= 60 and i['yt_title'].endswith('?'), i['yt_title']
    assert i['topic_score']['total'] >= 35, i['id']
print(len(SPECS), 'specs;', sum(len(v) for v in VOL.values()), 'VO lines;', 'min topic score', min(i['topic_score']['total'] for i in ITEMS))
