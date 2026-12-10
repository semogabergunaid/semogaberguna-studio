"""Jadwal + caption minggu 1 Still Believe? (EN + ID, tanpa hashtag)."""
SIGN = "STILL BELIEVE?"
VOICE = "Voice: ElevenLabs"
KOKORO = {"r8-myth-school","r9-wcf-quickfire","r10-real-fake","r11-lie-nostalgia","r12-mandela-quotes","r13-tf-geo","r14-week-exam"}

POSTS = [
 (1, "Jumat 11 Des", "12.00", "Reel", "Fact or Myth - School Lied", "r8-myth-school",
  "School taught you all four of these. All four are wrong. How many did you still believe?\n\nComment your number before the last round.", ""),
 (1, "Jumat 11 Des", "19.00", "Reel", "1 persen vs 99 persen - Animals", "r1-ladder-animals",
  "99% of people fail level three. Level one is easy. Level three is where everyone falls.\n\nPause on the timer and comment your answer before the reveal.", ""),
 (2, "Sabtu 12 Des", "12.00", "Reel", "Which Came First - Quickfire", "r9-wcf-quickfire",
  "Four rounds of which came first. Round three will mess with your sense of history.\n\nComment your score out of 4.", ""),
 (2, "Sabtu 12 Des", "19.00", "Reel", "Which Came First - Pyramid vs Mammoth", "r2-wcf-mammoth",
  "Which came first: the Great Pyramid of Giza, or the extinction of the woolly mammoth? Most people get this backwards.\n\nStay for the bonus question at the end. The answer drops tomorrow.", ""),
 (3, "Minggu 13 Des", "12.00", "Reel", "Real or Fake - Space and Nature", "r10-real-fake",
  "Three of these are real. One is fake. Round four answers yesterday's bonus question.\n\nWhich one fooled you?", ""),
 (3, "Minggu 13 Des", "19.00", "Reel", "Mandela Effect - Memory Test", "r3-mandela",
  "Your memory is lying to you. Three rounds. Be honest about your score.\n\nComment how many you got right.", ""),
 (4, "Senin 14 Des", "12.00", "Reel", "True or False - Geography", "r13-tf-geo",
  "Your mental map is wrong. Round one surprises almost everyone.\n\nComment your score out of 4.", ""),
 (4, "Senin 14 Des", "19.00", "Reel", "Spot the Lie - Movie Secrets", "r4-lie-cinema",
  "Two of these movie secrets are true. One is a lie. The true ones are the weirdest.\n\nComment 1, 2 or 3 before the reveal.", ""),
 (5, "Selasa 15 Des", "12.00", "Reel", "Mandela Effect - Famous Quotes", "r12-mandela-quotes",
  "You've quoted at least one of these wrong. Everyone has.\n\nComment your score out of 3.", ""),
 (5, "Selasa 15 Des", "19.00", "Reel", "Which Came First - Oxford vs Aztec", "r5-wcf-oxford",
  "Oxford University, or the Aztec Empire? One of them is older by more than 200 years.\n\nComment your answer during the timer.", ""),
 (6, "Rabu 16 Des", "12.00", "Reel", "Spot the Lie - Nostalgia", "r11-lie-nostalgia",
  "If you grew up with a Nokia, this one's for you. Two are true. One is a lie.\n\nComment 1, 2 or 3.", ""),
 (6, "Rabu 16 Des", "19.00", "Reel", "1 persen vs 99 persen - Geography", "r6-ladder-geo",
  "Only 1% pass all three. Level two is where the map you grew up with fails you.\n\nWhich level got you?", ""),
 (7, "Kamis 17 Des", "12.00", "Reel", "Spot the Lie - Weird History", "r7-lie-history",
  "One of these history facts is a lie. Most people pick the wrong one, because the lie is the one everyone learned.\n\nComment 1, 2 or 3.", ""),
 (7, "Kamis 17 Des", "19.00", "Reel", "Week 1 Final Exam", "r14-week-exam",
  "Week 1 final exam. Five questions from this week's reels. No googling.\n\nComment your score out of 5. Week 2 starts tomorrow.", ""),
]



import json, re
CRED = json.load(open("/home/claude/sb/films/sb/media/credits.json"))
MEDIA = {
 "r1-ladder-animals": ["fingerprint", "octopus2", "octopus", "polarbear", "koala"],
 "r2-wcf-mammoth": ["pyramid", "mammoth", "wrangel", "mammoth2"],
 "r3-mandela": ["brain", "monocle", "oldbooks"],
 "r4-lie-cinema": ["shark", "tortoise", "helmet", "v_shark"],
 "r5-wcf-oxford": ["oxford", "tenochtitlan"],
 "r6-ladder-geo": ["pacific", "timezones", "moon", "v_shark", "australia"],
 "r7-lie-history": ["ottoman", "zanzibar", "hanafuda", "bicorne"],
 "r8-myth-school": ["greatwall", "brain", "bull", "vikinghelmet"],
 "r9-wcf-quickfire": ["titanic", "civilwar", "shark", "match"],
 "r10-real-fake": ["venus", "wombat", "pluto", "cleopatra"],
 "r11-lie-nostalgia": ["oldphone", "zoo", "email"],
 "r12-mandela-quotes": ["brain", "moon", "filmreel", "apollo13"],
 "r13-tf-geo": ["africa", "reno", "aleutian", "maunakea"],
 "r14-week-exam": ["koala", "timezones", "shark", "mammoth", "bicorne"],
}
def media_for(src):
    if src in MEDIA: return MEDIA[src]
    import carousels
    return sorted({im[:-4] for im in carousels.IMG.get(src, []) if im})
def credit_line(src):
    by = []
    for k in media_for(src):
        c = CRED[k]
        if c["lic"] == "CC BY":
            who = re.sub(r"\s+", " ", c["artist"]).strip() or re.sub(r"^File:|\.\w+$", "", c["title"])
            if len(who) > 34: who = re.split(r"[,(]", who)[0].strip() + " et al."
            by.append(f"{who} ({c['licname']})")
    line = "Images & footage via Wikimedia Commons"
    if by: line += ": " + "; ".join(dict.fromkeys(by)) + ". Others public domain."
    else: line += " (public domain)."
    return line


def caption(p):
    parts = [p[6]]
    parts.append(credit_line(p[5]))
    if p[3] == "Reel" and p[5] not in KOKORO:
        parts.append(VOICE)
    parts.append(SIGN)
    return "\n\n".join(parts) + "\n"
