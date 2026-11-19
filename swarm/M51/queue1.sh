#!/usr/bin/env bash
# M51 queue 1 (sequential, one heavy run at a time): lines, second prime, second engine, Singular leg, controls.
# usage (repository root): bash swarm/M51/queue1.sh > swarm/M51/runs/queue1.txt 2>&1
cd "$(dirname "$0")/../.." || exit 1
R() { SW_TIMEOUT=$(( $2 + 120 )) swarm/sw run M51 swarm/M51/ms51.py --tag "$1" --timeout "$2" "${@:3}" 2>&1 | grep -E '^RES' | python3 -c "
import json,sys
for l in sys.stdin:
    d=json.loads(l[4:]); print({k:d[k] for k in ('tag','src','p','at','chart','polys','answer','seconds','rss_mb','f4','vdim','nbasis','planted') if k in d}, flush=True)"; }
SL="h0=1,g0=-2,s0=t"
R rl_Bsub 300 --at "h0=3+5*t,g0=-7+2*t,s0=2+11*t" --chart Bsub
R sl_core_m300 600 --at "$SL" --chart core --pairs 300
R sl_core_m300_p19 600 --p 65519 --at "$SL" --chart core --pairs 300
R sl_core_m300_m50 600 --src m50 --at "$SL" --chart core --pairs 300
R sl_B_sing 600 --at "$SL" --chart B --singular 1
R sl_B_plant1 300 --at "$SL" --chart B --plant 1 --linalg 0
for p in 65521 65519; do
  R gl_B_$p 120 --p $p --at "h0=3,g0=t,s0=2" --chart B
  R hl_B_$p 120 --p $p --at "h0=t,g0=-7,s0=2" --chart B
  R gl_B50_$p 120 --p $p --src m50 --at "h0=3,g0=t,s0=2" --chart B
  R hl_B50_$p 120 --p $p --src m50 --at "h0=t,g0=-7,s0=2" --chart B
done
echo QUEUE1 DONE
