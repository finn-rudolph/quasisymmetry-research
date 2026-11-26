Last updated 2026-11-26 15:21 by lane M104 (Claude Opus 5.5)

# M104 notes

**Status (15:21):** P1 (30622232/33), P2 (gen 30622234 done, plane 30622240) and ETL (30622611, the tool on ET0's
generic line) submitted. Local: the tool `cal104.py` written; running it on (ii-a) chart AN l1, then the tool tests on
the other systems' lines.

## Done

- Prior-art check (before the lane): `PRIOR_ART.md`, `runs/results104.jsonl`.
- P1 inputs ((i)'s plane h0 = 3, x1 g4, x2, x2 g2, x2 g4, both primes) made with `prof104.py --rekummer` from M88's
  plane inputs, linted (M60's duplicate rows only), hashes in `cluster/p1_gen.sh`; the generator tested end to end at
  65521 (rc 0, all hashes OK; `scratch/p1test/gen.txt`).
- P2 input (Z_0 plane x2 g2, 366b7bb9...) rebuilt by `cluster/p2_gen.sh` from M97's source: rc 0, hashes OK.
- (ii-a) chart AN inputs regenerated with M61's `cluster/gen.sh 65521 scratch/iia a2v=2,a3v=4,nr3=2`: the l1 line at
  x1 = (2,4,1,1,2) is byte-identical to M61's (2f975d23...); plane AN at x1: d2b7b554....

- **(ii-a) chart AN, l1 = (1234 + 567t, 891 + 2345t), 65521, master, 4 threads, -g 1 -l 44 -m 300** (`cal104.py`,
  `scratch/cal/iia_l1/`): lambda* = 2 at x1 = (2,4,1,1,2) (one row, eq. 4; the others 1.25-1.33); the plane AN input
  has the same row profile (lambda* = 2). x1 `[1]` 271 s / 872 CPU s / 5.36 GB (deg 23, 32.9k zero red., the same F4
  as M61's 0.11.0 run); x2 `[1]` 124 s / 390 CPU s / 2.46 GB (deg 31, 18.9k): lambda* predicts x2, 2.2x in CPU and
  memory. CLAIM `[1]` (one prime), costs measured once each.
- Tool `cal104.py` (deliverable 3): lambda*, guard rows, plane -> line restriction, Kummer variants (scale k x guard g),
  two-stage runs (or `--grid`), table, pick, `--write` of the plane, `--noguard` diagnostic (guard rows dropped).
  Checked: its variants of M61's l1 input reproduce M61's x1, x2 inputs byte for byte (2f975d23, da614562).

## Dead ends

## Next steps

1. Lines (local, `run104.py`): (ii-a) chart AN l1: lambda* at x1; x1, x2 (M61: 616 s / 285 s at -m 300, 0.11.0),
   then guard zt weight at x2. ET0's generic line (5 + 3t, 2 + 7t) at WL and x2 with guard 1, 2.
2. Calibration tool `cal104.py`; test on the five systems.
3. `result.md` with the K70 rewrite after P1/P2.
