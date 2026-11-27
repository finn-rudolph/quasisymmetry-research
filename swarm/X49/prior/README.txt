Last updated 2026-11-27 12:06 by the prior-art check of X49 (Claude Opus 5.5)

X49 prior-art check (R11 I107): scripts and logs. Run from the repository root; every command through swarm/sw run.
Inputs: X47's exact core swarm/X47/scratch/coreq.pkl (sha256 a8059a6b...) and mod-p core corep.pkl (content 4f1bafca...);
rebuild with swarm/M107/prior/core107.py and coreq107.py if absent (X47 NOTES.md).

1. g1-edge T1 at order 3 over the whole (h, s)-torus (M107's unit107.py, unchanged):
   SW_MEM_GB=5 SW_TIMEOUT=2400 swarm/sw run X49 swarm/M107/prior/unit107.py swarm/X47/scratch/corep.pkl --edge g1 --k 3 \
       --wk 3,2,4 --gw 4 --out swarm/X49/scratch/unit --mem 4.6 --timeout 2200
   -> runs/g1edge_k3.txt (input sha256 36a5fc03...; 646 elements, 59 s, 1.68 GB; Singular: g1^3 reduces to 0, least k 3).
2. Structure of the 17 exact core rows (homogeneity weights, orders in the face ideals, (h, s, g1) supports):
   swarm/sw run X49 swarm/X49/prior/struct49.py swarm/X47/scratch/coreq.pkl          -> runs/struct.txt (seconds)
3. The RAW model-J system (j48.build_raw, before the parameter-pivot elimination) on the guard faces:
   swarm/sw run X49 swarm/X49/prior/rawcorner49.py --h 0 --s 0 --g1 sym   (and --h 0 --s sym --g1 0; --h 0 --s 0 --g1 0)
   -> runs/rawcorner.txt (the three reduced bases; msolve -l 44, so read them as probabilistic; seconds).
   With h symbolic and s = 0 or g1 = 0 the run exceeded 2.5 GB (unfinished, not a result).
4. Jacobian of the raw rows along the (h, s)-corner sheet L at random points:
   swarm/sw run X49 swarm/X49/prior/rawjac49.py 4                                       -> runs/rawjac.txt (10 s)
5. The g1 = 0 face K0 near X47's sheet (Singular, colon by (z, w - h^3 s), eliminants):
   SW_TIMEOUT=960 swarm/sw run X49 swarm/X49/prior/gface49.py swarm/X47/scratch/corep.pkl 900 -> runs/gface.txt
Everything here is mod 65521 (CLAIM level, one prime) except struct49.py (exact over Q). Nothing is refereed.
