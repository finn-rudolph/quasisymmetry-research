#!/bin/bash
# Last updated 2026-11-22 14:13 by M71 (Claude Opus 5.5)
# M71: every check cited in result.md / theorem.md, from the repository root. Total about 2 minutes on one core,
# < 3 GB. Each command must end with "ALL OK"; the hashes printed must be those in result.md.
#   regen/t13_stage6_m71.py  -> swarm/M71/runs/stage6_real.pkl (sha256 d49b230d...2828, = swarm/M25/runs/stage6_real.pkl)
#   dump_L13.py              -> swarm/M71/runs/L13_polys.txt (sha256 d01b2f37...afa87), round trip
#   symb_L13.py              -> (L13), Lemma 3, pivots: 41 checks (default input: the .txt; also --pkl <M25's pkl>)
#   symb_L13.py --bad-dict   -> negative control: must print FAILED (a-dependent identities fail)
#   series_dict.py 14 1,2,3 13 -> Sec. 2.2 formulas, (1.1), qexp's recipe symbolic to x^9: 18 checks
#   factE_calls.py           -> the seven qexp calls: dumps identical, pending [], pivots rational x unit
#   factE_symbol.py 15       -> principal symbol (stages 5-7, symbolic) and rank (stages 5-15): 21 checks
#   props45.py               -> M25 Props. 4 (a), 4 (b), 5 (a)-(c) on the certified (L13): 18 checks
set -e
R=swarm/sw
$R run M71 swarm/M71/regen/t13_stage6_m71.py | tail -3
$R run M71 swarm/M71/dump_L13.py | tail -2
$R run M71 swarm/M71/symb_L13.py | tail -1
$R run M71 swarm/M71/symb_L13.py --pkl swarm/M25/runs/stage6_real.pkl | tail -1
$R run M71 swarm/M71/symb_L13.py --bad-dict | tail -1
$R run M71 swarm/M71/series_dict.py 14 1,2,3 13 | tail -1
$R run M71 swarm/M71/factE_calls.py | tail -1
$R run M71 swarm/M71/factE_symbol.py 15 | tail -1
$R run M71 swarm/M71/props45.py | tail -1
