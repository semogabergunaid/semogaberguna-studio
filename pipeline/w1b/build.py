import json, copy
SRC='/home/claude/sb/sbw1/spec/'; OUT='/home/claude/sb/sbw1b/'
def load(n): return json.load(open(SRC+n+'.json'))
def rounds(plan):
    hook=plan[0]; rs=[]; i=1
    while i < len(plan):
        rs.append(plan[i:i+3]); i+=3
    return hook, rs
def make(new, src, texts, end, pick=None, meta=None, hookpatch=None):
    s=load(src); s=copy.deepcopy(s)
    if pick is not None:
        hook, rs = rounds(s['plan']); plan=[hook]+[x for k in pick for x in rs[k]]
    else: plan=s['plan']
    seg=0; ti=iter(texts)
    for p in plan:
        if 'seg' in p:
            p['seg']=seg; p['en']=next(ti); seg+=1
    if hookpatch: plan[0].update(hookpatch)
    s['plan']=plan; s['end']={**{k:v for k,v in (s.get('end') or {}).items() if k not in('seg','en')}, 'seg':seg, 'en':end}
    s['n_segs']=seg+1; s['prefix']=new; s['vo_dir']=OUT+'vo'; s['speed']=1.0
    if meta: s['meta'].update(meta)
    rest=list(ti); assert not rest, (new, rest)
    json.dump(s, open(OUT+'spec/'+new+'.json','w'), indent=1, ensure_ascii=False)
    return [p['en'] for p in plan if 'seg' in p]+[end]

V={}
V['r2-wcf-mammoth']=make('r2-wcf-mammoth','r2-wcf-mammoth',[
 "This breaks your timeline.",
 "The Great Pyramid, or the last woolly mammoth. Which came first?",
 "Five seconds.",
 "The pyramid.",
 "Finished around 2560 BC.",
 "But the last mammoths lived on Wrangel Island until about 2000 BC.",
 "So mammoths were still alive when the pyramid was brand new."],
 "Bonus: was Cleopatra closer in time to the Moon landing, or to this pyramid? Comment your guess. The answer drops Sunday morning.")
V['r10a-real-fake-p1']=make('r10a-real-fake-p1','r10-real-fake',[
 "Real or fake? Part one.",
 "Wombats poop cubes. Real, or fake?",
 "Real. Their intestines shape it into cubes.",
 "A day on Venus is longer than its year.",
 "Real. One spin takes 243 Earth days. One orbit, just 225."],
 "Part two drops tomorrow morning, and it's harder. Follow so you don't miss it.", pick=[0,1],
 meta={'hookA':'REAL<br>OR FAKE?','hookB':'PART 1/2'})
V['r10b-real-fake-p2']=make('r10b-real-fake-p2','r10-real-fake',[
 "Real or fake, part two. These two are harder.",
 "Russia is bigger than Pluto.",
 "Fake. Pluto's surface is slightly bigger than all of Russia.",
 "Cleopatra lived closer in time to the Moon landing than to the Great Pyramid.",
 "Real. About two thousand years to the Moon landing. Two and a half thousand back to the pyramid."],
 "How many did you get? Comment your score. Real, or fake?", pick=[2,3],
 meta={'hookA':'REAL<br>OR FAKE?','hookB':'PART 2/2','hookImg':'pluto.jpg'}, hookpatch={'media':'pluto.jpg'})
V['r3a-mandela-p1']=make('r3a-mandela-p1','r3-mandela',[
 "Your memory is lying to you. Part one.",
 "Does the Monopoly man wear a monocle?",
 "No. He never has. Millions remember one anyway.",
 "In Snow White, does the queen say mirror, mirror... or magic mirror?",
 "Magic mirror. Go back and watch it."],
 "Part two tomorrow morning. It's the one everyone gets wrong. Follow so you don't miss it.", pick=[0,1],
 hookpatch={'b':'> PART 1/2. BE HONEST.'})
V['r3b-mandela-p2']=make('r3b-mandela-p2','r3-mandela',[
 "Part two. The one everyone gets wrong.",
 "The Berenstain Bears. Spelled E, I, N... or A, I, N?",
 "A, I, N. It has always been Berenstain."],
 "Still believe your memory? Comment E I N, or A I N.", pick=[2],
 hookpatch={'a':'YOUR MEMORY|IS LYING','b':'> PART 2/2. BE HONEST.','media':'oldbooks.jpg'})
V['r13a-tf-geo-p1']=make('r13a-tf-geo-p1','r13-tf-geo',[
 "Your mental map is wrong. Part one.",
 "Reno, Nevada is further west than Los Angeles.",
 "True. California's coast curves east as it heads south.",
 "Alaska is both the westernmost and the easternmost US state.",
 "True. Its Aleutian Islands cross the 180 degree line."],
 "Part two tomorrow morning: the biggest map lie of all. Follow so you don't miss it.", pick=[0,1],
 meta={'hookB':'TRUE OR FALSE? · PART 1/2','hookImg':'reno.jpg'}, hookpatch={'media':'reno.jpg'})
V['r13b-tf-geo-p2']=make('r13b-tf-geo-p2','r13-tf-geo',[
 "Your map is wrong, part two.",
 "Base to peak, Mount Everest is the tallest mountain on Earth.",
 "False. That's Mauna Kea, about ten thousand metres from the ocean floor.",
 "Africa is bigger than the USA, China and India combined.",
 "True. About thirty million square kilometres, against twenty-three."],
 "Comment your score out of four. Still trust your map?", pick=[2,3],
 meta={'hookB':'TRUE OR FALSE? · PART 2/2'})
V['r12a-quotes-p1']=make('r12a-quotes-p1','r12-mandela-quotes',[
 "You've been quoting these wrong your whole life. Part one.",
 "Darth Vader says... Luke, I am your father... or, No, I am your father?",
 "No, I am your father. Luke's name isn't in the line.",
 "Casablanca. Play it again, Sam... or, Play it, Sam?",
 "Play it, Sam. Again is never said."],
 "Part two tomorrow morning. Follow so you don't miss it.", pick=[0,1],
 hookpatch={'b':'> PART 1/2. BE HONEST.'})
V['r12b-quotes-p2']=make('r12b-quotes-p2','r12-mandela-quotes',[
 "Part two. Space's most famous line.",
 "Apollo 13. Houston, we have a problem... or, Houston, we've had a problem?",
 "We've had a problem. The 1995 film changed it."],
 "Did you get it right? Comment below.", pick=[2],
 hookpatch={'a':'YOU QUOTED|THESE WRONG','b':'> PART 2/2. BE HONEST.','media':'apollo13.jpg'})
V['r4-lie-cinema']=make('r4-lie-cinema','r4-lie-cinema',[
 "Two of these movie secrets are true. One is a lie.",
 "One. Jurassic Park's raptor calls came from tortoises mating.",
 "Two. The shark in Jaws was nicknamed Steven, after the director.",
 "Three. Viggo Mortensen broke his toes on set, and that scream is in the film.",
 "Which one is the lie?",
 "Number two.",
 "The shark was nicknamed Bruce, after Spielberg's lawyer.",
 "The tortoises and the broken toes? Both real."],
 "Did you catch it? Comment one, two, or three.")
V['r11-lie-nostalgia']=make('r11-lie-nostalgia','r11-lie-nostalgia',[
 "If you grew up with a Nokia, one of these is a lie.",
 "One. The first YouTube video was filmed at a zoo.",
 "Two. Snake first appeared on the Nokia 3310.",
 "Three. The at sign in email was chosen in 1971.",
 "Which one is the lie?",
 "Number two.",
 "Snake debuted on the Nokia 6110, years before the 3310.",
 "The zoo video and the 1971 at sign? Both real."],
 "Did you catch it? Comment one, two, or three.")
V['r7-lie-history']=make('r7-lie-history','r7-lie-history',[
 "One of these history facts is a lie. Most people pick wrong.",
 "One. The shortest war in history lasted under an hour.",
 "Two. Nintendo was founded while the Ottoman Empire still existed.",
 "Three. Napoleon was unusually short for his time.",
 "Which one is the lie?",
 "Number three.",
 "Napoleon was about one metre sixty-nine. Average, or even tall, for his era.",
 "The war lasted thirty-eight minutes. Nintendo started in 1889."],
 "Did you pick wrong? Comment below.")
V['r6-ladder-geo']=make('r6-ladder-geo','r6-ladder-geo',[
 "Only one percent pass all three.",
 "Level one. The largest ocean on Earth?",
 "The Pacific. Bigger than all land combined.",
 "Level two. Which country has the most time zones?",
 "France. Twelve. Russia has eleven.",
 "Level three. Which is wider: Australia, or the Moon?",
 "Australia. About four thousand kilometres. The Moon, about three and a half thousand."],
 "Which level got you? Comment below.")
V['r14a-exam-p1']=make('r14a-exam-p1','r14-week-exam',[
 "Week one final exam. Part one. No googling.",
 "One. Which animal has fingerprints almost identical to ours?",
 "The koala.",
 "Two. Which country has the most time zones?",
 "France, with twelve.",
 "Three. What was the mechanical shark in Jaws nicknamed?",
 "Bruce."],
 "Part two tonight. Follow so you don't miss it.", pick=[0,1,2],
 meta={'hookB':'PART 1/2 · NO GOOGLING'})
V['r14b-exam-p2']=make('r14b-exam-p2','r14-week-exam',[
 "Week one final exam. Part two.",
 "Four. Were mammoths still alive when the Great Pyramid was built?",
 "Yes. The last ones died about four thousand years ago.",
 "Five. About how tall was Napoleon?",
 "About one metre sixty-nine. Average for his time."],
 "Comment your score out of five. Week two starts tomorrow.", pick=[3,4],
 meta={'hookB':'PART 2/2 · NO GOOGLING','hookImg':'mammoth.jpg'}, hookpatch={'media':'mammoth.jpg'})
json.dump(V, open(OUT+'vo_lines.json','w'), indent=1, ensure_ascii=False)
print(len(V), 'specs')
