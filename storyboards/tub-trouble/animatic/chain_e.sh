# chain_e.sh EP : shots, joining, text layer, warm finish
cd /tmp/claude-0/s/451096066963/scratchpad; export EP=$1 PYTHONPATH=. OMP_NUM_THREADS=1 HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1
until grep -q ALLDONE rs$EP.log 2>/dev/null; do sleep 5; done
N=$(tv/bin/python -c "from plan_s$EP import S; print(*S,'ep','en')"); A=($N); for i in 0 1 2; do L=""; for ((k=i;k<${#A[@]};k+=3)); do L="$L ${A[k]}"; done; tv/bin/python ren_e.py $L > sge$EP$i.log 2>&1 & done; wait
echo "ep $EP segs $(ls segs$EP | wc -l) of ${#A[@]}"; grep -h "Error" sge$EP?.log
tv/bin/python asm_e.py a 0 2880 & tv/bin/python asm_e.py b 2880 5760 & tv/bin/python asm_e.py c 5760 8640 & wait
for q in a b c; do [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 mst$EP/$q.mp4)" = 2880 ] || { echo "part $q of episode $EP incomplete"; exit 1; }; done
tv/bin/python snd_e.py $EP; tv/bin/python film_e.py $EP; (cd hfs$EP && npx hyperframes render --format mov -o ov.mov -f 48 > ../ovs$EP.log 2>&1); ls -la hfs$EP/ov.mov
tv/bin/python fin_e.py $EP; ls -la ship/episode-$EP-hq.mp4
