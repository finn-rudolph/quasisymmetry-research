#!/bin/bash
# Heuristic: elapsed seconds (M273 uniform measurement, else max record) of modules whose home is 21, 25 or 28,
# grouped by name pattern. Name-to-mathematics mapping is a guess; times overlap with shared imports.
f=swarm/M273/modules.tsv
for pat in 'PlaceSpin|ParticularPlaceSpin|PlaceMixtureSpin' 'ClockDivergent|ClockSpin|ClockCurveBranch|ClockFullEnd|Sinusoid|ClockRegular|ClockException' 'ClockMixed' 'ClockOrdinaryPole' 'ClockProfile' 'IndependentClock'; do
  awk -F'\t' -v p="$pat" 'NR>2 && ($4 ~ /(^|\+)(21|25|28) /) && $1 ~ p {n++; e=($15==""?$10:$15); s+=e; if($15=="")u++} END{printf "%-90s modules %4d  seconds %9.0f  (unmeasured, record used: %d)\n", p, n, s, u}' $f
done
