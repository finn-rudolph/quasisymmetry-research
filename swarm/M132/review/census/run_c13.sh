# Referee of M132: rerun of the p = 13 census, twisted chart then k = 1 chart, 4 slices each (lane/census_slice.py as committed)
cd /home/d92/Code/mhd
R=swarm/M132/review
SW_CORES=12-15 SW_MEM_GB=3 SW_TIMEOUT=1800 swarm/sw run M132 swarm/M132/lane/census_slice.py --p 13 --K 12 --prepare --cache $R/scratch/polys_p13_K12.pkl || exit 2
for T in t k; do
  for i in 0 1 2 3; do
    SW_CORES=12-15 SW_MEM_GB=3 SW_TIMEOUT=3600 swarm/sw run M132 swarm/M132/lane/census_slice.py --p 13 --K 12 --full 3 --hurwitz 30 \
      $([ $T = t ] && echo --twist) --chunk 4096 --slice $i --nslices 4 --cache $R/scratch/polys_p13_K12.pkl --out $R/census/c13${T}_slice_$i.json > $R/census/c13${T}_slice_$i.log 2>&1 || echo "slice $T $i failed"
  done
done
echo DONE
