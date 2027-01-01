cd /tmp/q
for x in "trem2 2027-01-07-trem-dentro-do-predio-v2" "tuba2 2027-01-10-tubarao-brilha-no-escuro-v2" "saara2 2027-01-12-saara-aduba-amazonia-v2" "gosma2 2027-01-14-peixe-gosma-tubarao-v2"; do set -- $x; [ -s ini_$1.jpg ] && continue; bash tudo.sh $1; python3 monta.py $1 $2 0 2>/dev/null; bash folha.sh $2 $1; echo PRONTO $1; done
