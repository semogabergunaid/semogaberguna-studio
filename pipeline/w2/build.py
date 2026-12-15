"""Week 2 (17-23 Dec 2026) — 21 reels. Writes spec/<id>.json, vo_lines.json and items.json (queue metadata).
python3 build.py   (run from pipeline/w2)
Rules applied (LEARNINGS 2026-12-14 + 2026-12-15): timers <= 3 s with motion, first answer < 8 s (except the classic-lie
control in AB2), open-loop tease after reveal 1, binary comment prompts, loop endings, ladder structure favoured.
"""
import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
VO = '/home/claude/sb/sbw2/vo'
os.makedirs(OUT + '/spec', exist_ok=True)
SPECS, VOL, ITEMS = {}, {}, []


def seg_plan(plan, end):
    """assign seg numbers to beats that have VO ('en'); returns (plan, vo lines)"""
    lines, k = [], 0
    for p in plan:
        if 'en' in p:
            p['seg'] = k; lines.append(p['en']); k += 1
    end = dict(end); end['seg'] = k; lines.append(end['en'])
    return plan, end, lines


def add(id, tpl, theme, meta, plan, end, item):
    hook_media = plan[0].get('media')
    if hook_media and 'media' not in end: end = dict(end, media=hook_media)  # loop: end card over the opening image
    plan, end, lines = seg_plan(plan, end)
    SPECS[id] = dict(vo_dir=VO, prefix=id, n_segs=len(lines), theme=theme, meta=meta, plan=plan, end=end, speed=1.0, tpl=tpl)
    VOL[id] = lines
    ITEMS.append(dict(id=id, tpl=tpl, **item))


def T(n=3):
    return {'gap': n, 'kind': 'timer'}


def P(n=.6):
    return {'gap': n, 'kind': 'pause'}


# ---------- rapid (Real/Fake, True/False, Myth/Fact, quick-fire) ----------
def rapid(id, theme, series, hookA, hookB, hookImg, hook_en, rounds, end_en, item, timer=3, opts=('REAL', 'FAKE'), label=None):
    plan = [{'kind': 'hook', 'hold': .1, 'media': hookImg, 'en': hook_en}]
    for r in rounds:
        q = {'kind': 'q', 'hold': .1, 'media': r['img'], 'img': r['img'], 'claim': r['claim'], 'en': r['q']}
        if opts:
            q.update(opts=list(opts), ans=r['ans'], verdict=opts[r['ans']], vgood=r.get('vgood', True))
        plan.append(q)
        plan.append(T(r.get('timer', timer)) if timer else P(r.get('pause', .6)))
        a = {'kind': 'a', 'hold': .35, 'en': r['a']}
        if not opts:
            a['big'] = r['big']
        plan.append(a)
    meta = {'series': series, 'hookA': hookA, 'hookB': hookB, 'hookImg': hookImg}
    if label: meta['timerLabel'] = label
    if not timer: meta['subBeats'] = True
    add(id, 'rapid', theme, meta, plan, {'en': end_en}, item)


# ---------- ladder (1% vs 99%) ----------
def ladder(id, theme, hook, levels, end_en, item, timer=[2, 3, 3]):
    plan = [{'kind': 'hook', 'hold': .1, **hook}]
    for i, (q, a) in enumerate(levels):
        plan.append({'kind': 'q', 'hold': .1, **q})
        plan.append(T(timer if not isinstance(timer, list) else timer[i]))
        plan.append({'kind': 'a', 'hold': .35, **a})
    add(id, 'ladder', theme, {'levels': ['90%', '50%', '1%']}, plan, {'en': end_en}, item)


# ---------- spot the lie ----------
def lie(id, case, hook_en, cards, lie_i, reveal_en, fix_en, fix_media, was, big, sm, true_en, true_media, end_en, item, mode='all'):
    plan = [{'kind': 'hook', 'hold': .1, 'en': hook_en, 'media': cards[0]['img']}]
    for c in cards:
        if mode == 'all':
            plan.append({'gap': .32, 'kind': 's', 's': c['s'], 'img': c['img']})
        else:
            plan.append({'kind': 's', 'hold': .15, 's': c['s'], 'img': c['img'], 'en': c['en'], 'media': c['img']})
    plan.append(T(3 if mode == 'all' else 2))
    plan += [{'kind': 'reveal', 'hold': .15, 'en': reveal_en},
             {'kind': 'fix', 'hold': .35, 'en': fix_en, 'media': fix_media},
             {'kind': 'true', 'hold': .3, 'en': true_en, 'media': true_media}]
    meta = {'case': case, 'hook': 'SPOT<br>THE LIE', 'lie': lie_i, 'was': was, 'big': big, 'sm': sm, 'mode': mode,
            'timerLabel': 'WHICH ONE IS THE LIE? 1, 2 OR 3'}
    add(id, 'lie', 'gold', meta, plan, {'en': end_en}, item)


# ---------- mandela ----------
def mandela(id, hook_a, hook_b, hook_media, rounds, end_en, item):
    plan = [{'kind': 'hook', 'hold': .1, 'a': hook_a, 'b': hook_b, 'en': rounds[0]['hook_en'], 'media': hook_media}]
    for r in rounds:
        plan.append({'kind': 'q', 'hold': .1, 'q': r['q'], 'opts': r['opts'], 'ans': r['ans'], 'note': r['note'], 'en': r['en'], 'media': r['media']})
        plan.append(T(r.get('timer', 3)))
        plan.append({'kind': 'a', 'hold': .35, 'en': r['a']})
    add(id, 'mandela', 'gold', {}, plan, {'en': end_en}, item)


def ts(u, b, e, s, c, v):  # topic scorecard: universal, belief violation, emotion, share, comment, visual
    return {'universal': u, 'belief': b, 'emotion': e, 'share': s, 'comment': c, 'visual': v, 'total': u + b + e + s + c + v}


# ======================= THURSDAY 17 DEC =======================
rapid('w2-01-rf-xmas', 'gold', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'CHRISTMAS EDITION', 'w2_santa_red.jpg',
      'Real or fake? Christmas edition.',
      [dict(img='w2_letters_santa.jpg', claim='Santa has his own postal code in Canada.', q='Santa has his own postal code in Canada.', ans=0, timer=2,
            a='Real. H zero H, zero H zero. Ho ho ho. But the next one fools almost everyone.'),
       dict(img='w2_santa_red.jpg', claim="Coca-Cola invented Santa's red suit.", q="Coca-Cola invented Santa's red suit.", ans=1, vgood=False,
            a="Fake. Santa wore red decades before Coca-Cola's 1931 ads.")],
      'Did the Coca-Cola one get you? Type yes or no.',
      dict(title='Real or Fake: Christmas edition', format='Real/Fake', topic='seasonal', angle='christmas myths',
           slot='2026-12-17T07:00:00+07:00', yt_title="Did Coca-Cola really invent Santa's red suit?",
           caption="Christmas real or fake: does Santa really have his own postal code? And did Coca-Cola invent his red suit?\n\nType YES if the Coca-Cola one got you.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 7, 7, 6, 6), mix='winner'),
      label='COMMENT REAL OR FAKE')

ladder('w2-02-ladder-winter', 'silver',
       {'big': '1%', 'l1': 'GET LEVEL 3', 'l2': 'WINTER SCIENCE', 'en': 'Only one percent get level three.', 'media': 'w2_earth_orbit.jpg'},
       [({'k1': 'EARTH & SUN', 'k2': 'When are we closest?', 'en': 'Level one. When is Earth closest to the Sun?', 'media': 'w2_sun.jpg'},
         {'big': 'JANUARY', 'small': 'IN THE MIDDLE OF NORTHERN WINTER', 'size': 270, 'en': 'January. In the middle of northern winter.', 'media': 'w2_earth_orbit.jpg'}),
        ({'k1': 'SNOW', 'k2': 'What colour is it really?', 'en': 'Level two. What colour is snow, really?', 'media': 'w2_snowflake1.jpg', 'mop': .55},
         {'big': 'CLEAR', 'small': 'ICE CRYSTALS JUST SCATTER LIGHT', 'size': 300, 'en': 'Clear. The ice crystals just scatter the light.', 'media': 'w2_snowflake.jpg', 'mop': .45}),
        ({'k1': 'SUNSET', 'k2': 'Earliest one: on the shortest day?', 'en': 'Level three. Is the earliest sunset on the shortest day?', 'media': 'w2_winter_sunset.jpg'},
         {'big': 'NO', 'small': '1–2 WEEKS EARLIER, IN DECEMBER', 'size': 330, 'en': 'No. In the north, it comes one to two weeks earlier.', 'media': 'w2_winter_sunset.jpg'})],
       'Type the level that got you. Only one percent get level three.',
       dict(title='Winter science: only 1% get level 3', format='1% vs 99%', topic='science', angle='seasonal science',
            slot='2026-12-17T12:00:00+07:00', yt_title='When is Earth actually closest to the Sun?',
            caption="Winter science quiz: when is Earth closest to the Sun? Level three is the one nobody gets.\n\nType 1, 2 or 3: the level that got you.\n\nSTILL BELIEVE?",
            topic_score=ts(10, 10, 6, 7, 6, 6), mix='winner', ab_test='AB2-A ladder hook: number claim ("Only 1%")'))

lie('w2-03-lie-movies-p1', 'MOVIE SECRETS · 1/3', 'Movie secrets, part one. One is a lie. Three seconds.',
    [dict(s='The first Tin Man was hospitalised by his aluminium make-up.', en='One. The first Tin Man was hospitalised by his make-up.', img='w2_tinwoodman.jpg'),
     dict(s="Home Alone's old gangster movie is a real 1930s film.", en="Two. The gangster movie in Home Alone is a real 1930s film.", img='w2_projector.jpg'),
     dict(s='Die Hard is based on a novel.', en='Three. Die Hard is based on a novel.', img='w2_skyscraper_night.jpg')],
    1, 'Number two.', 'It was shot just for Home Alone. That film never existed.', 'w2_projector.jpg',
    '“A REAL 1930s FILM”', 'SHOT IN 1990', 'Angels with Filthy Souls was made for Home Alone.',
    'The make-up and the Die Hard novel? Both real.', 'w2_tinwoodman.jpg',
    "Part two tomorrow morning: the shower scene secret. Follow so you don't miss it.",
    dict(title='Movie secrets: spot the lie, part 1', format='Spot the Lie', topic='pop culture', angle='movie secrets',
         slot='2026-12-17T19:00:00+07:00', yt_title='Is the Home Alone gangster movie real?',
         caption="Christmas movie secrets, part 1: Home Alone, Die Hard and The Wizard of Oz. Two are true, one is a lie.\n\nComment 1, 2 or 3 before the reveal. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
         topic_score=ts(10, 8, 8, 8, 7, 5), mix='winner', series='movie secrets 1/3',
         ab_test='fast lie (all cards at once, reveal < 8 s)'))

# ======================= FRIDAY 18 DEC =======================
lie('w2-04-lie-movies-p2', 'MOVIE SECRETS · 2/3', 'Part two. One is a lie. Three seconds.',
    [dict(s="It's a Wonderful Life flopped in 1946.", img='w2_cinema_1940s.jpg'),
     dict(s="In the Oz book, Dorothy's shoes were silver.", img='w2_oz_cover.jpg'),
     dict(s="The blood in Psycho's shower scene was ketchup.", img='w2_showerhead.jpg')],
    2, 'Number three.', 'It was chocolate syrup. It read better on black and white film.', 'w2_choc_syrup.jpg',
    '“KETCHUP”', 'CHOCOLATE', 'Chocolate syrup, on black-and-white film.',
    'The 1946 flop and the silver shoes? Both true.', 'w2_oz_cover.jpg',
    "Part three tonight. The hardest one. Follow so you don't miss it.",
    dict(title='Movie secrets: spot the lie, part 2', format='Spot the Lie', topic='pop culture', angle='movie secrets',
         slot='2026-12-18T07:00:00+07:00', yt_title="Was Psycho's shower scene blood really ketchup?",
         caption="Movie secrets, part 2: Psycho, The Wizard of Oz and It's a Wonderful Life. One of these is a lie.\n\nComment 1, 2 or 3. Part 3 tonight.\n\nSTILL BELIEVE?",
         topic_score=ts(9, 8, 7, 7, 7, 5), mix='winner', series='movie secrets 2/3', ab_test='fast lie (all cards at once, reveal < 8 s)'))

rapid('w2-05-rf-animals-timer', 'silver', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'ANIMAL EDITION', 'w2_reindeer_face.jpg',
      'Real or fake? Animal edition.',
      [dict(img='w2_reindeer_face.jpg', claim='Reindeer eyes turn blue in winter.', q='Reindeer eyes turn blue in winter.', ans=0, timer=2,
            a='Real. Gold in summer, blue in winter. But the next one fools almost everyone.'),
       dict(img='w2_owl.jpg', claim='Owls can move their eyes.', q='Owls can move their eyes.', ans=1, vgood=False,
            a="Fake. Their eyes are fixed tubes. That's why they turn their heads.")],
      'Did the owl get you? Type yes or no.',
      dict(title='Real or Fake: animal edition', format='Real/Fake', topic='animals', angle='animal facts',
           slot='2026-12-18T12:00:00+07:00', yt_title='Do reindeer eyes really turn blue in winter?',
           caption="Animal real or fake: do reindeer eyes really change colour in winter? Can owls move their eyes?\n\nType YES if the owl got you.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 9, 7, 7, 6, 7), mix='winner', ab_test='AB1-A Real/Fake WITH 3 s timer'),
      label='COMMENT REAL OR FAKE')

lie('w2-06-lie-movies-p3', 'MOVIE SECRETS · 3/3', 'Final part. One is a lie. Three seconds.',
    [dict(s='The lightsaber hum came from an old film projector.', img='w2_projector.jpg'),
     dict(s="Back to the Future's time machine was first a fridge.", img='w2_fridge.jpg'),
     dict(s="Jurassic Park's T. rex roar is a lion.", img='w2_trex.jpg')],
    2, 'Number three.', "It's a baby elephant, mixed with a tiger and an alligator.", 'w2_baby_elephant.jpg',
    '“A LION”', 'BABY ELEPHANT', 'Mixed with a tiger and an alligator.',
    'The projector and the fridge? Both real.', 'w2_projector.jpg',
    'Bonus: which came first, Jaws or Star Wars? Comment your answer.',
    dict(title='Movie secrets: spot the lie, part 3', format='Spot the Lie', topic='pop culture', angle='movie secrets',
         slot='2026-12-18T19:00:00+07:00', yt_title="Is the Jurassic Park T. rex roar really a lion?",
         caption="Movie secrets, final part: Star Wars, Back to the Future and Jurassic Park. One is a lie.\n\nBonus: which came first, Jaws or Star Wars? Comment your answer.\n\nSTILL BELIEVE?",
         topic_score=ts(10, 8, 8, 8, 7, 5), mix='winner', series='movie secrets 3/3',
         ab_test='fast lie (all cards at once, reveal < 8 s)'))

# ======================= SATURDAY 19 DEC =======================
mandela('w2-07-mandela-quotes', 'YOU QUOTED|THESE WRONG', '> BE HONEST.', 'w2_baseball.jpg',
        [dict(hook_en="You've been quoting these wrong.", q='FIELD OF DREAMS: "IF YOU BUILD IT..."', opts=['"...THEY WILL COME"', '"...HE WILL COME"'], ans=1,
              note='!! IT WAS ALWAYS "HE"', en='Field of Dreams. If you build it... they will come, or he will come?', media='w2_baseball.jpg', timer=2,
              a='He will come. Never they.'),
         dict(q='DOES LECTER SAY "HELLO, CLARICE"?', opts=['YES, HE SAYS IT', 'NEVER SAYS IT'], ans=1,
              note='!! NEVER SAID', en='Does Hannibal Lecter ever say, hello, Clarice?', media='w2_moth.jpg',
              a='Never. Not once in the film.')],
        "Which one got you? Type A or B. You've been quoting these wrong.",
        dict(title='Movie quotes you get wrong', format='Mandela Effect', topic='pop culture', angle='misquotes',
             slot='2026-12-19T07:00:00+07:00', yt_title='Does Hannibal Lecter ever say "Hello, Clarice"?',
             caption='Movie quotes everyone gets wrong: Field of Dreams and The Silence of the Lambs. Be honest.\n\nType A or B: which one got you?\n\nSTILL BELIEVE?',
             topic_score=ts(8, 9, 7, 7, 7, 4), mix='winner'))

ladder('w2-08-ladder-tech', 'silver',
       {'big': 'CAN YOU?', 'l1': 'PASS LEVEL 3', 'l2': 'TECH ORIGINS', 'en': 'Can you pass level three?', 'media': 'w2_stanford.jpg'},
       [({'k1': 'GOOGLE', 'k2': 'What was its first name?', 'en': 'Level one. What was Google first called?', 'media': 'w2_stanford.jpg'},
         {'big': 'BACKRUB', 'small': 'A 1996 STANFORD PROJECT', 'size': 260, 'en': 'BackRub. Seriously.', 'media': 'w2_stanford.jpg'}),
        ({'k1': 'BLUETOOTH', 'k2': 'Named after who?', 'en': 'Level two. Bluetooth is named after who?', 'media': 'w2_jelling.jpg'},
         {'big': 'A VIKING KING', 'small': 'HARALD BLUETOOTH · LOGO = HIS RUNES', 'size': 200, 'en': 'A Viking king, Harald Bluetooth. The logo is his initials in runes.', 'media': 'w2_jelling.jpg'}),
        ({'k1': 'FIRST TEXT', 'k2': 'What did it say?', 'en': 'Level three. What did the first text message ever say?', 'media': 'oldphone.jpg'},
         {'big': 'MERRY CHRISTMAS', 'small': '3 DECEMBER 1992', 'size': 170, 'en': 'Merry Christmas. Sent in December 1992.', 'media': 'oldphone.jpg'})],
       'Type the level that got you. Can you pass level three?',
       dict(title='Tech origins: can you pass level 3?', format='1% vs 99%', topic='nostalgia', angle='tech origins',
            slot='2026-12-19T12:00:00+07:00', yt_title='What did the first text message ever say?',
            caption="Tech origins quiz: Google's first name, where Bluetooth got its name, and what the first text message said.\n\nType 1, 2 or 3: the level that got you.\n\nSTILL BELIEVE?",
            topic_score=ts(10, 8, 7, 7, 6, 5), mix='test', ab_test='AB2-B ladder hook: challenge question ("Can you?")'))

rapid('w2-09-tf-xmas-p1', 'gold', 'TRUE OR FALSE?', 'CHRISTMAS<br>MYTHS', 'TRUE OR FALSE? · PART 1/2', 'w2_santa_nast.jpg',
      'Christmas myths. Part one.',
      [dict(img='w2_chirho.jpg', claim='“Xmas” was invented to take Christ out of Christmas.', q='Xmas was invented to take Christ out of Christmas.', ans=1, vgood=False, timer=2,
            a='False. X is the Greek letter chi, for Christ. Xmas is centuries old. But the next one is worse.'),
       dict(img='w2_twelfth.jpg', claim='Christmas was once abolished in England.', q='Christmas was once abolished in England.', ans=0,
            a='True. Parliament abolished it in 1647. It came back in 1660.')],
      "Part two tomorrow morning. Follow so you don't miss it.",
      dict(title='Christmas myths: true or false, part 1', format='True/False', topic='seasonal', angle='christmas myths',
           slot='2026-12-19T19:00:00+07:00', yt_title='Was Xmas invented to take Christ out of Christmas?',
           caption="Christmas myths, part 1: is Xmas a modern way to remove Christ? Was Christmas really banned in England?\n\nType TRUE or FALSE before the reveal. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 9, 8, 7, 7, 5), mix='test', series='christmas myths 1/2'),
      opts=('TRUE', 'FALSE'), label='COMMENT TRUE OR FALSE')

# ======================= SUNDAY 20 DEC =======================
rapid('w2-10-tf-xmas-p2', 'gold', 'TRUE OR FALSE?', 'CHRISTMAS<br>MYTHS', 'TRUE OR FALSE? · PART 2/2', 'w2_poinsettia.jpg',
      'Christmas myths, part two.',
      [dict(img='w2_spruce.jpg', claim='The 12 Days of Christmas end on Christmas Day.', q='The twelve days of Christmas end on Christmas Day.', ans=1, vgood=False, timer=2,
            a='False. They start on Christmas Day and run into January.'),
       dict(img='w2_poinsettia.jpg', claim='Poinsettias are deadly poisonous.', q='Poinsettias are deadly poisonous.', ans=1, vgood=False,
            a='False. At worst, an upset stomach.')],
      'How many did you still believe? Type zero, one or two.',
      dict(title='Christmas myths: true or false, part 2', format='True/False', topic='seasonal', angle='christmas myths',
           slot='2026-12-20T07:00:00+07:00', yt_title='Do the 12 days of Christmas end on Christmas Day?',
           caption="Christmas myths, part 2: when do the twelve days of Christmas really happen? Are poinsettias deadly?\n\nType 0, 1 or 2: how many did you still believe?\n\nSTILL BELIEVE?",
           topic_score=ts(9, 9, 6, 7, 6, 5), mix='test', series='christmas myths 2/2'),
      opts=('TRUE', 'FALSE'), label='COMMENT TRUE OR FALSE')

rapid('w2-11-rf-animals-notimer', 'silver', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'ANIMAL EDITION', 'w2_elephant.jpg',
      'Real or fake? Animal edition. No timer, so be quick.',
      [dict(img='w2_elephant.jpg', claim='Elephants can jump.', q='Elephants can jump.', ans=1, vgood=False, pause=.7,
            a="Fake. Adult elephants can't jump. But the next one fools almost everyone."),
       dict(img='w2_polarbear2.jpg', claim='Polar bears have black skin.', q='Polar bears have black skin.', ans=0, pause=.7,
            a='Real. Black skin, hidden under thick fur.')],
      'Did the polar bear get you? Type yes or no.',
      dict(title='Real or Fake: animal edition 2', format='Real/Fake', topic='animals', angle='animal facts',
           slot='2026-12-20T12:00:00+07:00', yt_title='Can elephants jump? And what colour is polar bear skin?',
           caption="Animal real or fake: can elephants jump? What colour is a polar bear's skin?\n\nType YES if the polar bear got you.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 8, 7, 7, 6, 7), mix='test', ab_test='AB1-B Real/Fake WITHOUT timer (instant reveal)'),
      timer=0)

rapid('w2-12-qf-food-p1', 'gold', 'FOOD SECRETS', 'FOOD<br>LIES', 'PART 1/2', 'w2_purplecarrot.jpg',
      'Food facts nobody told you. Part one.',
      [dict(img='w2_purplecarrot.jpg', claim='Carrots were originally what colour?', q='Carrots were originally what colour?', big='PURPLE', pause=.8,
            a='Purple, or yellow. Orange came much later. And the next one is worse.'),
       dict(img='w2_fortunecookie.jpg', claim='Fortune cookies as we know them come from…?', q='Fortune cookies, as we know them, come from which country?', big='THE USA', pause=.8,
            a='The USA. California, probably via Japanese bakers.')],
      "Part two tomorrow morning: the fruit that's secretly a berry. Follow so you don't miss it.",
      dict(title='Food lies, part 1', format='Quick-fire', topic='food', angle='food origins',
           slot='2026-12-20T19:00:00+07:00', yt_title='What colour were carrots originally?',
           caption="Food lies, part 1: what colour were carrots originally? Where do fortune cookies really come from?\n\nComment your answer before the reveal. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 8, 6, 7, 6, 6), mix='test', series='food lies 1/2'),
      timer=0, opts=None)

# ======================= MONDAY 21 DEC (solstice) =======================
rapid('w2-13-qf-food-p2', 'gold', 'FOOD SECRETS', 'FOOD<br>LIES', 'PART 2/2', 'w2_tomatoes.jpg',
      'Food lies, part two.',
      [dict(img='w2_tomatoes.jpg', claim='In the 1830s, tomato pills were sold as…?', q='In the 1830s, tomato pills were sold as what?', big='MEDICINE', pause=.8,
            a='Medicine. A cure-all. But the next one is the real shock.'),
       dict(img='w2_bananas.jpg', claim='Which is a berry: banana or strawberry?', q='Botanically, which one is a berry? Banana, or strawberry?', big='BANANA', pause=.8,
            a="The banana. The strawberry isn't a berry at all.")],
      'Which one got you? Type one or two.',
      dict(title='Food lies, part 2', format='Quick-fire', topic='food', angle='food origins',
           slot='2026-12-21T07:00:00+07:00', yt_title='Is a banana a berry?',
           caption="Food lies, part 2: what were tomato pills sold as in the 1830s? And which is the real berry, banana or strawberry?\n\nType 1 or 2: which one got you?\n\nSTILL BELIEVE?",
           topic_score=ts(10, 9, 6, 7, 7, 6), mix='test', series='food lies 2/2'),
      timer=0, opts=None)

ladder('w2-14-ladder-body', 'gold',
       {'big': '1%', 'l1': 'PASS LEVEL 3', 'l2': 'YOUR OWN BODY', 'en': 'Only one percent pass level three.', 'media': 'w2_skull_baby.jpg'},
       [({'k1': 'TRY THIS', 'k2': 'Pinch your nose and hum.', 'en': 'Level one. Pinch your nose and hum. What happens?', 'media': 'w2_guitar.jpg'},
         {'big': 'IT STOPS', 'small': 'THE AIR HAS NOWHERE TO GO', 'size': 250, 'en': "It stops. The air can't get out.", 'media': 'w2_guitar.jpg'}),
        ({'k1': 'NEWBORNS', 'k2': 'How many bones?', 'en': 'Level two. How many bones does a newborn have?', 'media': 'w2_skull_baby.jpg'},
         {'big': '~300', 'small': 'ADULTS HAVE 206', 'size': 330, 'en': 'About three hundred. Adults have two hundred and six.', 'media': 'w2_skull_baby.jpg'}),
        ({'k1': 'REGROWTH', 'k2': 'Which organ can regrow?', 'en': 'Level three. Which organ can grow back after surgery?', 'media': 'w2_liver.jpg', 'mop': .4},
         {'big': 'THE LIVER', 'small': 'NEARLY FULL SIZE IN WEEKS', 'size': 240, 'en': 'The liver. Nearly full size again in weeks.', 'media': 'w2_liver.jpg', 'mop': .4})],
       'Did you hum? Type yes or no.',
       dict(title='Your body: only 1% pass level 3', format='1% vs 99%', topic='human body', angle='try-this body facts',
            slot='2026-12-21T12:00:00+07:00', yt_title='Can you hum with your nose pinched?',
            caption="Human body quiz: pinch your nose and hum. Then try level two and three. Only 1% pass all three.\n\nDid you hum? Type YES or NO.\n\nSTILL BELIEVE?",
            topic_score=ts(10, 7, 7, 8, 8, 4), mix='winner', ab_test='AB2-A ladder hook: number claim ("Only 1%")'))

rapid('w2-15-mf-words-p1', 'silver', 'MYTH OR FACT?', 'WORD<br>ORIGINS', 'MYTH OR FACT? · PART 1/2', 'w2_letterpress.jpg',
      'Words you say every day. Myth or fact? Part one.',
      [dict(img='w2_vindication.jpg', claim='“Goodbye” comes from “God be with ye”.', q='Goodbye comes from, God be with ye.', ans=1,
            a='Fact. It got squashed over the centuries.'),
       dict(img='w2_letterpress.jpg', claim='“OK” began as a joke: “oll korrect”.', q='OK began as a joke spelling: oll korrect.', ans=1,
            a='Fact. A Boston newspaper joke from 1839. But the next one fools everyone.'),
       dict(img='w2_letterpress.jpg', claim='The dot over an “i” has no name.', q='The dot over an i has no name.', ans=0, vgood=False,
            a="Myth. It's called a tittle.")],
      "Part two tomorrow morning. Follow so you don't miss it.",
      dict(title='Word origins: myth or fact, part 1', format='Myth/Fact', topic='language', angle='word origins',
           slot='2026-12-21T19:00:00+07:00', yt_title='Does the dot over an i have a name?',
           caption="Word origins, part 1: where does goodbye come from? What does OK really stand for? Does the dot on an i have a name?\n\nType MYTH or FACT. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 7, 6, 7, 7, 3), mix='test', series='word origins 1/2', ab_test='no-timer myth/fact (wild card)'),
      timer=0, opts=('MYTH', 'FACT'))

# ======================= TUESDAY 22 DEC =======================
rapid('w2-16-mf-words-p2', 'silver', 'MYTH OR FACT?', 'WORD<br>ORIGINS', 'MYTH OR FACT? · PART 2/2', 'w2_rur.jpg',
      'Word origins, part two. Myth or fact?',
      [dict(img='titanic.jpg', claim='SOS stands for “Save Our Souls”.', q='S O S stands for, save our souls.', ans=0, vgood=False,
            a="Myth. It stands for nothing. It's just easy to tap in Morse code."),
       dict(img='w2_rur.jpg', claim='“Robot” comes from a Czech word for forced labour.', q='Robot comes from a Czech word for forced labour.', ans=1,
            a='Fact. From a 1920 Czech play.'),
       dict(img='w2_jester.jpg', claim='“Nice” once meant “foolish”.', q='Nice once meant foolish.', ans=1,
            a='Fact. From the Latin for not knowing.')],
      'Type your score out of three. Words you say every day.',
      dict(title='Word origins: myth or fact, part 2', format='Myth/Fact', topic='language', angle='word origins',
           slot='2026-12-22T07:00:00+07:00', yt_title='Does SOS really stand for Save Our Souls?',
           caption="Word origins, part 2: does SOS stand for Save Our Souls? Where does robot come from? What did nice used to mean?\n\nType your score out of 3.\n\nSTILL BELIEVE?",
           topic_score=ts(10, 8, 6, 7, 7, 4), mix='test', series='word origins 2/2'),
      timer=0, opts=('MYTH', 'FACT'))

ladder('w2-17-ladder-xmas', 'gold',
       {'big': 'CAN YOU?', 'l1': 'PASS LEVEL 3', 'l2': 'CHRISTMAS TRIVIA', 'en': 'Can you pass level three?', 'media': 'w2_trafalgar_tree.jpg'},
       [({'k1': "LONDON'S TREE", 'k2': 'Which country sends it?', 'en': 'Level one. Which country sends London a Christmas tree every year?', 'media': 'w2_trafalgar_tree.jpg'},
         {'big': 'NORWAY', 'small': 'EVERY YEAR SINCE 1947', 'size': 280, 'en': 'Norway. Every year since 1947.', 'media': 'w2_spruce.jpg'}),
        ({'k1': 'FAKE TREES', 'k2': 'The first were made of…?', 'en': 'Level two. The first fake Christmas trees were made of what?', 'media': 'w2_featherTree.jpg'},
         {'big': 'FEATHERS', 'small': 'DYED GOOSE FEATHERS', 'size': 260, 'en': 'Goose feathers. Dyed green.', 'media': 'w2_featherTree.jpg'}),
        ({'k1': 'IN ORBIT', 'k2': '1965: which song was played?', 'en': 'Level three. In 1965, astronauts played a song in orbit. Which one?', 'media': 'w2_gemini6.jpg'},
         {'big': 'JINGLE BELLS', 'small': 'HARMONICA + BELLS · GEMINI 6', 'size': 190, 'en': 'Jingle Bells. On a harmonica and bells.', 'media': 'w2_gemini6.jpg'})],
       'Type the level that got you.',
       dict(title='Christmas trivia: can you pass level 3?', format='1% vs 99%', topic='seasonal', angle='christmas history',
            slot='2026-12-22T12:00:00+07:00', yt_title='Which song did astronauts play in space in 1965?',
            caption="Christmas trivia: London's giant tree, the first fake Christmas trees, and the song astronauts played in orbit in 1965.\n\nType 1, 2 or 3: the level that got you.\n\nSTILL BELIEVE?",
            topic_score=ts(9, 8, 7, 7, 6, 6), mix='winner', ab_test='AB2-B ladder hook: challenge question ("Can you?")'))

rapid('w2-18-rf-xmasworld-p1', 'gold', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'CHRISTMAS AROUND THE WORLD · 1/2', 'w2_tokyo_xmas.jpg',
      'Christmas around the world. Real or fake?',
      [dict(img='w2_friedchicken.jpg', claim='Millions in Japan eat KFC for Christmas.', q='Millions in Japan eat KFC for Christmas.', ans=0, timer=2,
            a='Real. Thanks to a 1974 ad campaign. But the next one fools almost everyone.'),
       dict(img='w2_tokyo_xmas.jpg', claim='Christmas Day is a public holiday in Japan.', q='Christmas Day is a public holiday in Japan.', ans=1, vgood=False,
            a="Fake. It's a normal working day.")],
      "Part two tomorrow morning. Follow so you don't miss it.",
      dict(title='Christmas around the world, part 1', format='Real/Fake', topic='seasonal', angle='christmas around the world',
           slot='2026-12-22T19:00:00+07:00', yt_title='Do millions in Japan really eat KFC for Christmas?',
           caption="Christmas around the world, part 1: do millions of families in Japan really eat KFC for Christmas? Is Christmas Day a holiday there?\n\nComment REAL or FAKE. Part 2 tomorrow morning.\n\nSTILL BELIEVE?",
           topic_score=ts(9, 8, 7, 8, 7, 5), mix='winner', series='christmas world 1/2'),
      label='COMMENT REAL OR FAKE')

# ======================= WEDNESDAY 23 DEC =======================
rapid('w2-19-rf-xmasworld-p2', 'gold', 'REAL OR FAKE?', 'REAL<br>OR FAKE?', 'CHRISTMAS AROUND THE WORLD · 2/2', 'w2_reindeer.jpg',
      'Real or fake? Christmas, part two.',
      [dict(img='w2_tinsel.jpg', claim='Tinsel was first made from real silver.', q='Tinsel was first made from real silver.', ans=0, timer=2,
            a='Real. In Germany, over four hundred years ago. But the next one fools almost everyone.'),
       dict(img='w2_reindeer.jpg', claim='Wild male reindeer keep their antlers all winter.', q='Wild male reindeer keep their antlers all winter.', ans=1, vgood=False,
            a='Fake. The males drop theirs by early winter. Females keep theirs until spring.')],
      'Which one got you? Type one or two.',
      dict(title='Christmas around the world, part 2', format='Real/Fake', topic='seasonal', angle='christmas around the world',
           slot='2026-12-23T07:00:00+07:00', yt_title='Do male reindeer keep their antlers at Christmas?',
           caption="Christmas real or fake, part 2: was tinsel really made of silver? Do male reindeer keep their antlers all winter?\n\nType 1 or 2: which one got you?\n\nSTILL BELIEVE?",
           topic_score=ts(9, 9, 6, 7, 6, 6), mix='winner', series='christmas world 2/2'),
      label='COMMENT REAL OR FAKE')

ladder('w2-20-ladder-geo', 'silver',
       {'big': '1%', 'l1': 'PASS LEVEL 3', 'l2': 'GEOGRAPHY', 'en': 'Only one percent pass level three.', 'media': 'w2_meroe.jpg'},
       [({'k1': 'PYRAMIDS', 'k2': 'Which country has the most?', 'en': 'Level one. Which country has the most pyramids?', 'media': 'w2_meroe.jpg'},
         {'big': 'SUDAN', 'small': 'ABOUT TWICE AS MANY AS EGYPT', 'size': 300, 'en': 'Sudan. About twice as many as Egypt.', 'media': 'w2_meroe.jpg'}),
        ({'k1': 'LAKES', 'k2': 'Which country has the most?', 'en': 'Level two. Which country has the most lakes?', 'media': 'w2_lakes_canada.jpg'},
         {'big': 'CANADA', 'small': "OVER 60% OF THE WORLD'S LARGE LAKES", 'size': 290, 'en': "Canada. Over sixty percent of the world's large lakes.", 'media': 'w2_lakes_canada.jpg'}),
        ({'k1': 'FURTHER NORTH', 'k2': 'London or Calgary?', 'en': 'Level three. Which is further north: London, or Calgary?', 'media': 'w2_calgary.jpg'},
         {'big': 'LONDON', 'small': '51.5°N VS 51.0°N', 'size': 290, 'en': 'London. Further north than Calgary.', 'media': 'w2_calgary.jpg'})],
       'Type the level that got you. Only one percent pass level three.',
       dict(title='Geography: only 1% pass level 3', format='1% vs 99%', topic='geography', angle='mental map',
            slot='2026-12-23T12:00:00+07:00', yt_title='Which country has the most pyramids on Earth?',
            caption="Geography quiz: which country has the most pyramids? The most lakes? And is London or Calgary further north?\n\nType 1, 2 or 3: the level that got you.\n\nSTILL BELIEVE?",
            topic_score=ts(9, 9, 7, 7, 7, 6), mix='winner', ab_test='AB2-A ladder hook: number claim ("Only 1%")'))

lie('w2-21-lie-xmas', 'CHRISTMAS', 'One of these Christmas facts is a lie. Three seconds.',
    [dict(s='“Silent Night” was first performed with a guitar.', img='w2_guitar.jpg'),
     dict(s='Boston once fined people for celebrating Christmas.', img='w2_vindication.jpg'),
     dict(s="Rudolph was one of Santa's original reindeer.", img='w2_santa_sleigh.jpg')],
    2, 'Number three.', 'Rudolph was created in 1939, for a department store booklet.', 'w2_santa_sleigh.jpg',
    '“AN ORIGINAL”', '1939', 'Created for a department store booklet.',
    "The guitar and Boston's five shilling fine? Both real.", 'w2_oberndorf.jpg',
    'Bonus: which came first, Christmas trees or Christmas cards? Comment your answer.',
    dict(title='Christmas: spot the lie', format='Spot the Lie', topic='seasonal', angle='christmas history',
         slot='2026-12-23T19:00:00+07:00', yt_title="Was Rudolph one of Santa's original reindeer?",
         caption="Christmas spot the lie: Silent Night, Boston's Christmas ban and Rudolph. Two are true, one is a lie.\n\nBonus: which came first, Christmas trees or Christmas cards? Comment your answer.\n\nSTILL BELIEVE?",
         topic_score=ts(10, 8, 8, 8, 8, 5), mix='winner', ab_test='fast lie (all cards at once, reveal < 8 s)'))

for k, s in SPECS.items():
    json.dump(s, open(f'{OUT}/spec/{k}.json', 'w'), indent=1, ensure_ascii=False)
json.dump(VOL, open(OUT + '/vo_lines.json', 'w'), indent=1, ensure_ascii=False)
json.dump(ITEMS, open(OUT + '/items.json', 'w'), indent=1, ensure_ascii=False)
assert len(ITEMS) == 21 and len({i['slot'] for i in ITEMS}) == 21
print(len(SPECS), 'specs;', sum(len(v) for v in VOL.values()), 'VO lines;', 'min topic score', min(i['topic_score']['total'] for i in ITEMS))
