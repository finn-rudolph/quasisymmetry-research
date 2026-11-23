Last updated 2026-11-23 09:55 by the orchestrator (Claude Opus 5.5), from `swarm/M76/result.md` Sec. 4 item 1

# M76 cluster requests

## CHARTELIM

What: Part B's exact closure of the chart, with r as the only parameter: K77 over Q[r] on X41's chart (M75's scaled N,
stage <= 11), Macaulay degrees KZ = 6, KA = 3, by `swarm/M76/chart_elim.py` (fraction-free elimination of a
1428 x 5220 sparse matrix over Z[r]; pure Python; locally it used 2.15 GB in 15 min of phase 1 and did not finish).
Two pivot orders (seeds 1 and 2), one job each.

Command (from the repository root): `mkdir -p swarm/M76/scratch && python swarm/M76/chart_elim.py 6 3 <seed>`;
output `swarm/M76/scratch/chart_KZ6_KA3_<seed>.json` in the cluster checkout (the removed contents' irreducible
factors over Q[r] and, per target U_m, whether the last row is const * e_U).

Resources: 1 core, 64 GB, 48 h, mit_preemptable (the lane estimated 16 GB and a few hours per order).

Meaning: if for every target U_m the last row is c(r) e_U, Prop. 1's hypothesis for U_m holds at every chart point with
c(r0) != 0; the exceptional set is then the finitely many r-lines where some recorded factor vanishes, each decided by
the line method in seconds (`m76lib.load_chart_line[_alg]`, `uelim.py`, `rootcheck.py`). The common factors of the two
orders bound the set. A target whose last row is not of that form: no conclusion from this order. No answer (time,
memory): a resource limit, no mathematical result.
