Last updated 2026-11-26 22:22 by the prior-art checker of X45 (Claude Opus 5.5)

# X45: the g0-edge of (AX)(i) at one prime, by valuations (R11 I98, with I83)

You are lane X45 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`.

- Model: Astra (Codex), effort xhigh (proposed; the user chooses).
- Kind: **exploration lane** (proposed by the round-11 strategy assessor X44; the user chooses).
- Cores 0-3 (`swarm/.state/X45.cores`), 3 GB per process. `SW_MEM_GB` up to 6 for one run at a time, when `free -g`
  allows. At most two heavy processes at once: the workstation has 15 GB and is shared.
- No time limit. The stop criterion is below.

Read `PRIOR_ART.md` first. Its Sec. 1 already contains the argument for the bounded stratum, and its test A (exact)
already settles the rank question that earlier write-ups thought needed a chart. Do not redo them; build on them
(`prior/`, `prior/README.txt`).

## Working style

- Think as long as the problem needs. Create `NOTES.md` at once, with a status line at its top.
  - Write results (file, evidence word) and dead ends into it as they come.
  - A successor must be able to continue from `MISSION.md` and `NOTES.md` alone.
- After each notable result: `swarm/sw sync X45 <TAG> "<one line>"`.
- Every computation goes through `swarm/sw run X45 ...`:
  - msolve through `qslib.msolve.run_msolve`, Singular through `qslib.singular.run`;
  - large inputs, logs and answers go to `scratch/` (git-ignored);
  - commit generators, commands, sha256 and small result files (`.txt`, under 2 MB).
- Read other lanes' files and import their scripts by path. Never write into their directories. Useful scripts:
  - `swarm/M94/sbchain.py` and the referee's `swarm/M94/review/ref_kg.py` (the chain);
  - `swarm/M97/u35.py`, `u35b.py` (the identities);
  - `swarm/M97/prior/z0_build.py`, `z0lib.py`, `swarm/M97/gen_z0.py`, `swarm/M97/z0_h0.py` (Z_0 and h = 0 inputs);
  - `swarm/M70/evencore_q.py` (EC9; its pickle is `swarm/M79/scratch/tmp/evencore_q.pkl`);
  - M40's engine `swarm/M40/m40_engine.py`; M56's Q-model `swarm/M56/runs/qmodel.pkl`;
  - the definition engines `swarm/M63/review/ref_engine.py` and `swarm/M103/review/ref_g0_cge2.py`;
  - `swarm/M104/prof104.py` (guard weights, K70).
- The deliverables below are a map, not an order. If a better formulation appears, follow it and say why in
  `NOTES.md`.

## The question

**What is the task?** Lift M88's W11ALL to characteristic 0 at one prime, p = 65521.
- W11ALL is (AX)(i) at stage 11, `[1]` mod 65521 and mod 65519 on the whole parameter torus.
- To lift it, every algebraic counterexample must be excluded at a place v above p where its reduction is bad
  (M93 `PRIOR_ART.md` Sec. 1).

**Where it is stuck.** One bad place is the **g0-edge**, v(g0) > 0.
- M93's K84 unit for it was unfinished at 380 GB, and at 128 GB with the guard weight.

**The new route.** The question is whether the g0-edge can be excluded instead by a pointwise valuation argument in
M40's model.
- It reads the shear chain of 68342c39 and 13108f34 with v-adic valuations.
- Its inputs are Z_0 mod p (98b7cf3a) and the U35 identities mod p (13108f34), at the same prime.
- `PRIOR_ART.md` Sec. 1 does this for the **bounded stratum**:
  - v(g) > 0; levels 3-5 integral; h, s, kappa_6 units;
  - and either v(g e7_1) >= 0, or P5 a unit.

**Your questions:**
1. Is Sec. 1 right, completely?
2. What is left of {v(g0) > 0}, stratum by stratum, and can each piece be closed the same way at 65521?
3. Does the method transfer to M93's other edges?

## What is known (pointers; details in `PRIOR_ART.md`)

- **The chain and the escape.**
  - The chain is exact (68342c39). M94's Fact 3 (the rank) had been checked only at points; test A below makes it
    an identity, with its exceptional set.
  - The real escape structure is proved in outline under (N) (0d44ccda).
  - The two classes of ends are numerical (b5b9aa4b).
  - 319e2825 is the real-curve version, accepted in outline as an implication, with open strata (a)-(g)
    (`swarm/M97/REVIEW.md` verdict 8).
- **Test A** (`prior/rank_a0_65521.txt`, exact over Q, one engine): twelve unit pivots, and a Schur complement of
  c kappa_6 on one row. So on h s != 0, rank A_0 = 13 iff kappa_6 != 0, and rank A_0 = 12 on kappa_6 = 0.
  - At h = 0 (`prior/rank_a0_h0_65521.txt`) e7_5 joins k0 in the kernel, so rank A_0 <= 12 there.
- **The identities.**
  - U35's g^0 part holds over Q (M103 REVIEW verdict 2).
  - Its g^1 part holds mod 65521 and 65519 (13108f34, `swarm/M97/runs/u35_65521.txt`).
  - F5's normalisation: 2240 h s F5 = 2240 h s l5o - Omega R3 (f306189d; M63 `result.md` l. 151-152).
- **Inputs mod 65521.**
  - Z_0: `[1]` (98b7cf3a, CLAIM; its core covers every (AX0) jet with h s kappa_6 != 0).
  - h = 0: no (AX0) jet with s kappa_6 != 0 (c4630cbc, CLAIM).
  - (AX0_2) at stage 10: exact over Q in X29's model (946b76e8), not in M40's.
- **Test B** (X44's probe, `prior/chart_fibre*.txt`, `prior/chain_chart*.txt`).
  - The cover over (h, s) = (3, 7) has degree 536, both in EC9's core and in I83's chart (9 equations in EC9's core,
    e5_3, E5, E6, E7).
  - Every form of the special fibre at g = 0 was unfinished at the local limits (`PRIOR_ART.md` Sec. 4).

## What is wanted

**D1. The bounded-stratum lemma as a theorem** (`theorem.md`), with every input checked.
- (I1) Integrality at 65521 of the stage-10 rows over Q and of Omega. Read the denominators in a Q engine (M63's
  or M103's definition engine, or M40's engine at two more primes plus CRT, which is a CLAIM).
- (I4) The g^0 part of kappa_6 dF_i . k(g) as polynomial identities over Q in M40's coordinates, i = 1..5.
- (I5) The g^1 part in the exact form Sec. 1 uses:
  - G_11 = G_21 = 0, G_31 = 1200 P3', G_41 = -4800 (h + 2s) P3', and G_51 = 2240 . 3600 h s P5 - 400 Omega P3'
    for 2240 h s F5, all mod 65521;
  - P3' + E_5(0,1,0)/4 in (g), over Q.
- Test A with a second engine, at g = 0 (coordinate-free, M103's).
- (Orchestrator, 22:23) The expansion F_i(y_lo, b + t k) = F_i(y_lo, b) + t dF_i . k that both cases use needs F1..F5 affine
  in the levels-6-8 coordinates (expected from the weight grading: a product of two of them has weight >= 12). Prove
  it, or bound the t^2 terms' valuations; say also whether dF_i . k depends on b.
- The reduction step of case (a): Z_0's core covers the reduced point (y_lo-bar, b-bar), with e7_4 = 0, e7_1 = 0 and
  the other free coordinates 0. Check that z0lib's elimination has no pivot outside h, s, kappa_6.
- The Setting's chain of implications, from an algebraic counterexample of W11ALL's statement to a K-point of M40's
  model with F1..F5 = 0 over the same (h, g, s).
- A referee will read this line by line. Say what is proved, and what rests on which CLAIM at which prime.

**D2. The residual strata of {v(g0) > 0} at 65521**, each either closed by the same method or reduced to a named
finite mod-p statement with its test. Strata:
- (R1) **kappa_6 in m.** Test A gives rank 12 and kernel span(k0, k1) at kappa_6 = 0. Work out the two-link
  decomposition and the identities it needs. The mild case reduces to an (AX0) jet with kappa_6 = 0 mod p. Either
  prove the needed statement mod 65521 in M40's model (a `[1]`; cheap), or match it to 946b76e8's model.
- (R2) **v(g e7_1) < 0 with P5 in m.** The reduced point lies on S0 cap {P5 = 0}, with C = (g^2 e7_1)-bar.
  Formulate the special-fibre system:
  - the 14 limit conditions;
  - b-bar from the rank-13 solve;
  - F1..F4 reduced (with their C terms);
  - F5's next order.
  It needs the g^2 coefficients of 13108f34 mod p. Test it mod 65521 like Z_0.
- (R3) **A level-3-5 coordinate with a pole.**
  - First measure its size: test B's special fibre on the cluster, at two or three random (h, s). That gives the
    number of the 536 branches whose low jet stays bounded, and how many escape through e5_1 alone (class 3).
  - Then decide: I83's chart (E5 = g e5_1) for class 3; for other escapes, which coordinates and at which orders.
  - If this stratum is as large as M93's x-infinity charts, say so with numbers and stop on it.
- (R4) **h in m.** Test A at h = 0 shows a second kernel direction, e7_5 (the free family grows, K45), so this
  corner has a two-parameter chain (g, h).
  - c4630cbc (no (AX0) jet on h = 0, mod p) closes its no-escape part.
  - Work out how far the method goes with escapes along k0 and e7_5. This is shared with M93's h0-edge (X44's I99).
- (R5) **s in m, and h or s with a pole.** Name these corners and say what they need. They are probably other edges
  (the s0-edge; parameter infinity), not to be solved here.

**D3. Reuse.** Say, with one concrete check, whether the pointwise method could replace K84's (T2) at another of
M93's edges. Candidates:
- the h0-edge (X44's I99 is the no-escape case of the same idea, with d8c90967);
- the s0-edge (M101: no rank drop at s = 0 in the e7_0 chart).
A short assessment with one computation is enough. No campaign.

## Stop criterion

Stop when D1 is written and D2 lists every stratum (R1-R5) with a status. A status is one of: closed; reduced to a named
statement with its test run or requested; or out of reach, with the reason and a price. D3 can be a page.

Stop earlier, and say so with its scope, in either of two cases:
- D1 fails: an input is wrong over Z_(p), or the reduction misses a case. Then write the corrected statement.
- R3 shows that the g0-edge is dominated by x-infinity, so that the edge can only close with M93's x-infinity
  units. Then give the numbers.

## What we learn

- **If it works:**
  - the g0-edge of the lift becomes a finite list of mod-p statements at 65521, without Groebner bases over Q;
  - M93's lift gets one edge cheaply;
  - and, if D3 transfers, a method that may reprice the lift, which now stands at about 5 %.
- **If it fails:**
  - we learn which part of the g0-edge is genuinely three-parameter K84 work, and how large it is;
  - the bounded-stratum lemma stays as an exact restriction on counterexamples, and 319e2825 loses (N).

## Standards

- Every `[1]` mod p is a CLAIM at one prime. Name the engine and the input's sha256.
  - Use `-l 44` only for runs whose expected answer is `[1]`; bases and counts use exact `-l 2`.
  - Kummer substitutions are allowed as in K70 and 7ec0b7a5. Lint every input not written by
    `qslib.msolve.write_input`.
- The valuation lemmas are proofs: write them completely in `theorem.md`. State every input with its evidence level,
  and the prime at which it is used. A statement at 65519 does not cover a stratum at 65521.
- A decisive identity needs a second engine or an exact derivation (`rules/COMMON.md`, Standards). Checks you run on
  your own work are "internally checked".
- A run stopped at a local limit is unfinished, never a result.
- Keep the scope explicit: which stratum, which coordinates (M40's reduced model, free coordinates 0), which prime.

## Cluster requests

`rules/LANE.md`, Cluster requests. Request freely and size generously.
- **First request: test B's special fibre.** The saturation by g, as msolve master `-e 1 --elim-drl 2` (exact) on
  C + (z g - 1), then vdim at g = 0.
  - Inputs: `prior/chart_fibre_ms.py` (EC9's core, MODE core and lo) and I83's chart from `prior/chain_chart.py`;
    the latter needs a `-e 1` variant, which you write.
  - Points: (3, 7) and two random (h, s).
  - Resources: 16 cores, 32-64 GB, 1-2 h each.
  - The two answers are the number of bounded branches (out of 536) and whether the chart is flat at g = 0.
- Later: mod-p `[1]` tests for R1 and R2, like Z0W (`swarm/M97/cluster/README.md`): 32 cores, 128 GB, x2 Kummer
  weights and the guard weight as twins.

## Not in scope

- M93's K84 units, W11ALL's own checks, X43's (ii-a) plane, I92 (Z_0 over Q), M107 ((AX0)(i) over Q by a lift).
  Read them freely; do not work on them. If your method applies there, say so under "Next steps".
- Anything over R: this is the arithmetic lift. 319e2825's real version is refereed already.

## Required reading

`PRIOR_ART.md` (all) and its Sec. 6 list. In particular:
- facts 319e2825, 0d44ccda, 68342c39, 13108f34, 98b7cf3a, c4630cbc, f306189d, 53994033;
- K91, K45, K84;
- `swarm/M94/theorem.md`;
- `swarm/M97/REVIEW.md` verdicts 1, 4, 5, 8;
- `swarm/M93/PRIOR_ART.md` Sec. 1.
