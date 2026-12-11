cd /home/claude/sb/films
for r in "$@"; do
  n=${r%%:*}; tpl=${r##*:}
  python3 film_render2.py sb/$tpl.html ../sbw1b/spec/$n.json ../sbw1b/out/$n.mp4 2>&1 | grep -E "mp4|Error|rror" | tail -3
done
echo ALLDONE
