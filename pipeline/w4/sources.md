# Week 4 sources (fact-check 29 Dec 2026). Never in captions.

New reels (w4-*). Each claim was checked against the page listed; wording on screen/VO was narrowed to what the source supports.

| Reel | Claim (as said) | Verdict | Source |
|---|---|---|---|
| w4-02 | Samoa skipped a whole calendar day: 29 Dec 2011 → 31 Dec 2011 | Real | https://en.wikipedia.org/wiki/Time_in_Samoa ("skipping the entire calendar day of Friday, 30 December 2011"); https://www.aljazeera.com/news/2011/12/30/pacific-islands-lose-a-day-in-dateline-warp |
| w4-02 | Ethiopia's New Year (Enkutatash) is in September; the Ethiopian year began 2019 in Sept 2026 | Fake (not every country starts on 1 Jan) | https://www.officeholidays.com/holidays/ethiopian-new-year ; https://briefly.co.za/people/252975-somewhere-time-ethiopia-welcomes-year-2019-ancient-tradition/ ; https://www.eeas.europa.eu/delegations/ethiopia/happy-ethiopian-new-year-0_en |
| w4-05 | 2021 and 2027 both start on a Friday and are not leap years → same calendar | True | computed (Python `datetime`, `calendar.isleap`); https://www.timeanddate.com/calendar/repeating.html?year=2021 |
| w4-05 | Blue Monday began as a 2005 Sky Travel press release (Cliff Arnall); not scientific | False (not proven by science) | https://en.wikipedia.org/wiki/Blue_Monday_(date) ; https://amp.cbc.ca/news/trending/blue-monday-bad-science-marketing-gimmick-1.3406125 |
| w4-08 | Tomato pills were sold as medicine in the 1830s ("Tomato Pills, 1838" ad) | Real | https://daily.jstor.org/tomatoes-as-medicine ; https://www.atlasobscura.com/articles/tomato-pill |
| w4-08 | Carrots don't give night vision; the UK Ministry of Information pushed the story in WWII to hide airborne radar | Fake | https://www.smithsonianmag.com/history/a-wwii-propaganda-campaign-popularized-the-myth-that-carrots-help-you-see-in-the-dark-28812484/ |
| w4-11 | Earth is closest to the Sun in early January (perihelion 2 Jan 2027 21:38 EST = 3 Jan 02:38 UTC); 91.4M mi vs 94.5M mi at aphelion ≈ 5 million km | Real | https://timeanddate.com/astronomy/perihelion-aphelion-solstice.html |
| w4-11 | Gravity at ISS altitude ≈ 90% of surface gravity; astronauts float because they are in free fall | Fake (no gravity) | https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-microgravity-grades-5-8/ |
| w4-12 | 1 Timothy 6:10 (KJV): "For the love of money is the root of all evil" | B | https://www.biblegateway.com/verse/en/1%20Timothy%206:10 |
| w4-12 | Earliest form "care killed the cat", Ben Jonson, Every Man in His Humour, 1598; care = worry/sorrow | B | https://www.phrases.org.uk/meanings/curiosity-killed-the-cat.html ; https://merriam-webster.com/wordplay/where-does-curiosity-killed-the-cat-come-from |
| w4-13 | Full proverb "the proof of the pudding is in the eating" (Camden, 1605, earliest print found) | B | https://phrases.org.uk/meanings/proof-of-the-pudding.html ; https://www.merriam-webster.com/wordplay/origin-of-the-proof-is-in-the-pudding-meaning |
| w4-13 | Churchill, 13 May 1940: "I have nothing to offer but blood, toil, tears and sweat." | B | https://en.wikipedia.org/wiki/Blood,_toil,_tears_and_sweat ; https://winstonchurchill.org/publications/finest-hour/finest-hour-128/blood-toil-tears-and-sweat-evolution-of-a-phrase |
| w4-17 | Koala fingerprints: microscope analysis could not reliably tell them from human prints (Henneberg, 1990s) | Real | https://www.pbs.org/wgbh/nova/article/koala-fingerprints ; https://digital.library.adelaide.edu.au/dspace/handle/2440/5433 |
| w4-17 | Cattle are colour-blind to red; the cape's movement triggers the charge (MythBusters 2007) | Fake | https://www.livescience.com/33700-bulls-charge-red.html |
| w4-20 | (rebuilt w3-11) Canberra; Africa ≈ 14× Greenland; Antarctica largest desert | as week 3 | see pipeline/w3/sources.md |

Narrowed / dropped:
- "Ketchup was sold as medicine" → narrowed to "tomato pills were sold as medicine in the 1830s" (JSTOR shows the pills; Bennett promoted tomatoes/catsup recipes, not a ketchup medicine).
- Perihelion date said as "right now / January" (it is 2 Jan in the Americas, 3 Jan in Asia), not a specific day.
- Babylonian origin of New Year's resolutions dropped (secondary sources only).

Reused week-3 reels (never posted; facts checked 22 Dec): see pipeline/w3/sources.md and pipeline/w3/claims.md.
