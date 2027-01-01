cd /tmp/q; n=$1; N=$(python3 -c "import json;print(int(json.load(open('$n.json'))['duracao']*30)+1)")
for i in 0 1 2 3; do python3 anima.py $n v $((N*i/4)) $((N*(i+1)/4)) p_${n}_$i.mp4 & done; wait; echo ok $n
