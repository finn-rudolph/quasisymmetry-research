# M38 result: a real search for stage-10 jets with strain at generic points of U (DRAFT, 17 Nov 13:50)

Status: **no real stage-10 jet of the vacuum system E with S(0) != 0 at a point with G(0) != 0, W(0) != 0 was found.**
Nothing is proved about non-existence. What exists: a fast engine at generic points (validated against M36, X12, X13),
a search method that does find the known stage-10 jets with strain on the excluded loci, the explanation of why naive
minimisation drifts (four trivial limits), and a map of near misses. Jets are not fields.
Statements: `theorem.md`. Log: `NOTES.md`. (Numbers below are filled in as the runs finish.)

## 1. Results, with evidence levels

| # | Statement | Level | Where |
|---|---|---|---|
| 1 | Engine at generic points in kernel coordinates (normal form B0 = e_z, u0 = (a,0,1), \|S(0)\| = 1): stage 10 = 84 conditions in 84 parameters; zeros are stage-10 jets | proved (Lemma 1, Prop. 3; Lemma 2 verified numerically for n <= 10) | `gen.py`, `theorem.md` Sec. 1 |
| 2 | Validation: M36's independent equations vanish on the engine's stage-9 jets (1e-10), dimension 28 = dim Z_9 - 5; X12's certified stage-9 centre reproduced (3e-15) with max \|coeff [Laplace(u.grad F)]_6\| = 3.35573259e-6 (X13: 3.3557324e-6); 5 junk directions at stage 10 | numerical cross-checks | `v1_engine_check.py`, `t1_staged.py`, `v2_known_jets.py` |
| 3 | The conditions are affine in the kernel coordinates of levels 6..9; variable projection reduces stage 10 to 39 effective conditions on the 34 parameters of the 5-jet | proved (Lemma 4) | `vp.py` |
| 4 | Trivial limits T1..T5 in which the defect decays without any solution nearby (uniform field; symmetric jets; rank one; G = 0; class (a) with shear witnesses g(psi) e_x) | heuristic + numerical | `theorem.md` Sec. 3, NOTES |
| 5 | Positive control: without walls the search converges to stage-10 zeros with strain on W0 = 0 (2 of 40 starts) | numerical | `runs/ctl00_a.txt` |
| 6 | Main search: see Sec. 2 | numerical | `search.py`, `runs/` |

## 2. The search (to be completed)

## 3. Not done / open
