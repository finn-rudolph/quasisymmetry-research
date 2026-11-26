Last updated 2026-11-26 15:07 by lane M104 (Claude Opus 5.5)

# M104 notes

**Status (11-26 15:07):** P1, P2 written (`cluster/README.md`) and asked; local lines next ((ii-a) chart AN l1, ET0's
generic line), then the calibration tool.

## Done

- Prior-art check (before the lane): `PRIOR_ART.md`, `runs/results104.jsonl`.
- P1 inputs ((i)'s plane h0 = 3, x1 g4, x2, x2 g2, x2 g4, both primes) made with `prof104.py --rekummer` from M88's
  plane inputs, linted (M60's duplicate rows only), hashes in `cluster/p1_gen.sh`; the generator tested end to end at
  65521 (rc 0, all hashes OK; `scratch/p1test/gen.txt`).
- P2 input (Z_0 plane x2 g2, 366b7bb9...) rebuilt by `cluster/p2_gen.sh` from M97's source: rc 0, hashes OK.
- (ii-a) chart AN inputs regenerated with M61's `cluster/gen.sh 65521 scratch/iia a2v=2,a3v=4,nr3=2`: the l1 line at
  x1 = (2,4,1,1,2) is byte-identical to M61's (2f975d23...); plane AN at x1: d2b7b554....

## Dead ends

## Next steps

1. Lines (local, `run104.py`): (ii-a) chart AN l1: lambda* at x1; x1, x2 (M61: 616 s / 285 s at -m 300, 0.11.0),
   then guard zt weight at x2. ET0's generic line (5 + 3t, 2 + 7t) at WL and x2 with guard 1, 2.
2. Calibration tool `cal104.py`; test on the five systems.
3. `result.md` with the K70 rewrite after P1/P2.
