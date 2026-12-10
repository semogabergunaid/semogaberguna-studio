cd /home/claude/sb/films
for r in r1-ladder-animals:ladder r2-wcf-mammoth:wcf r3-mandela:mandela r4-lie-cinema:lie r6-ladder-geo:ladder r7-lie-history:lie; do
  n=${r%%:*}; tpl=${r##*:}
  python3 film_render2.py sb/$tpl.html ../sbw1/spec/$n.json ../sbw1/out/$n.mp4 2>&1 | grep -v "agent-proxy\|^- \|^If you\|^Allowed\|^Use the\|Do not look"
done
python3 film_render.py deco/index.html deco/spec.json ../sbw1/out/r5-wcf-oxford.mp4 2>&1 | grep -v "agent-proxy\|^- \|^If you\|^Allowed\|^Use the"
echo ALLDONE
