cd /home/claude/sb/films
for r in r8-myth-school:rapid r9-wcf-quickfire:rapid r10-real-fake:rapid r11-lie-nostalgia:lie r12-mandela-quotes:mandela r13-tf-geo:rapid r14-week-exam:rapid; do
  n=${r%%:*}; tpl=${r##*:}
  python3 film_render2.py sb/$tpl.html ../sbw1/spec/$n.json ../sbw1/out/$n.mp4 2>&1 | grep -E "mp4|Error"
done
echo ALLDONE
