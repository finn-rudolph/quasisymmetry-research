Last updated 2026-11-26 14:09 by M97 (Claude Opus 5.5)

# M97 result: Z_0, F1..F4 on (AX0)'s stage-9 jets, mod 65521 and 65519

Status: **deliverable met (CLAIM, two primes).** F1..F4 have no common zero on (AX0)'s stage-9 jets of M40's model
with h s kappa_6 != 0. That holds over the closure of F_p for p = 65521 and p = 65519. The plane h = 0 holds too, with
nothing to check: it has no such jets. The brief's soundness items are done:
- U35 is now an exact identity mod two primes.
- kappa_6 is computed at the class-3 end and the small-sigma ends.

Still pending: the census Z0CEN (15 cluster jobs, running). The second route Z0C F1 was not done: it ran out of memory.

## 0. The answer

**Z_0 mod p.** The input is the 6-equation core of `prior/z0lib.py` (variables e3_1, e3_2, e3_3, e4_2, e4_4, h, s)
plus F1 and F2. It has Rabinowitsch guards for h s and kappa_6. The five unknowns are replaced by their squares
(Kummer x2, K70). msolve master ran `-g 1 -l 44 -m 2000` with 32 threads (`cluster/README.md` Z0W; `rounds/R11/JOBS.md`
OUT rows 13:42 and 13:58; logs in `rounds/R11/cluster_out/M97_Z0W/`). The answer is `[1]` at both primes:

| p | input (sha256, = `cluster/z0_inputs.sha256`) | build | time | max RSS | answer |
|---|---|---|---|---|---|
| 65521 | F1F2_w2, 4bfa8567... | master-v3 | 6881 s | 127.7 GiB | `[1]` |
| 65521 | Z0_w2 (core + F1..F4), 2644417c... | master-spr | 6932 s | 122.5 GiB | `[1]` |
| 65519 | F1F2_w2, bbf778fc... | master-spr | 7548 s | 127.7 GiB | `[1]` |

I checked the three logs myself:
- the input hash printed by the driver equals the committed one;
- the command line is `-g 1 -l 44 -m 2000`;
- the answer is `[1]:`.

A `[1]` under `-l 44` at a prime in (2^15, 2^16) is sound. The Kummer substitution keeps a `[1]`, because a zero of
the original system pulls back to a zero of the substituted one, guards included. So F1 = F2 = 0 already has no
solution on the curve, and Z_0 follows.

**Scope.** The statement holds off the guard loci h s kappa_6 = 0. The pieces of that locus:
- s = 0 is outside Z_0 by definition.
- h = 0 has no jet with s kappa_6 != 0 at all (Sec. 2).
- kappa_6 = 0 is excluded. There the fibres at g = 0 are positive-dimensional, and such ends exist (Sec. 4).

The statement is for M40's model (M34's (AX0) normal form at g = 0). One engine produced the `[1]`. Sec. 1 gives the
second-engine checks on slices.

**Consequence (PRIOR_ART.md, "What is new"; the argument, not a new computation).** At g = 0, F1..F4 do not depend
on the fibre coordinates (e7_1, i.e. k0, included) or on the level-9 coordinates. This is exact mod p, as polynomials
(`prior/z0_build.py`). So the stage-9 truncation of any (AX0) stage-10 jet has F1 = .. = F4 = 0. Hence Z_0 empty mod
p implies **(AX0)(i) at stage 10 mod 65521 and 65519 on h s g_1 != 0 in M40's model**. This is the chart that M48's
C10SYM left undecided (ea4faafd: chart AN, no answer at 84000 s, 46 GB). The converse fails: stage 10 also has F5, so
Z_0 is the stronger statement. The two models agree on the curve (Sec. 1). The decision itself is in M40's model;
model J's own C10SYM chart AN was not rerun.

**Price (for the K-entry).** Weighting decided the plane where DRL could not:
- **Plain DRL forms:** Z0 65521, F1F2 65521, Z0 65519 and F1F2 65519 were all killed at 128G in weighted degree 18,
  with matrices up to 2.6M x 3.5M (17 min to 1 h 40).
- **Weighted x2 forms:** they finished at about 125 GiB in 1 h 55 to 2 h 06, with matrices of 0.5-1.0M rows at
  degrees 20-22 and at most 2.85M x 3.0M at degree 25.

The line calibration predicted the direction but not the size:
- on the h = 3 line the weighted form was 1.8x faster;
- weights x3, x4 and M61's wsearch vectors did no better on that line (`runs/calib_line_h3.txt`).

## 1. Cross-checks on slices (second engines, second methods)

- **The curve in two models.** M48's model J (X29's exporter; cache `core9_sym_p65521.out`) and M40's model were
  compared on the h-lines h = 3 and h = 7 mod 65521. Each has 2311 points (guards s g_1, resp. s kappa_6), and the
  eliminants in s (degree 2311) are identical (`modelJ_line.py`, `runs/modelJ_lines.txt`; CLAIM mod p, two engines).
  With the prior check's 14 points mod 101 (one jet per model-J point), the curve is checked in two engines.
- **The functions in two engines.** I certified 14 real (AX0) jets by Krawczyk (13 new, from `swarm/M94/ax0cert.py`
  on the class-1 ends, `runs/ax0/`; 4 ends failed Krawczyk, among them 45067-, Sec. 4). At each of them, M40's
  F1..F4 over Q at g = 0 equal M94's definition-based jetF to at most 3.7e-9 relative; jetF prints 9 digits
  (`z0_qcheck2.py`, `runs/ax0_qcheck.txt`; numerical). kappa_6 = 30 g'(x0) to 10 digits at all 14 (68342c39's
  numerical identity at 14 more jets).
- **The claim on slices by a second method.** On the h = 3 line at both primes, msolve solve mode plus `eval_s1.py`
  checked all 2311 points with a gcd against the eliminant. F1..F4, kappa_6 and e3_3 vanish at none of them. The same
  holds on h = 7 at 65521. On the same lines F4 gives `[1]` for F1F2 and Z0 (`runs/calib_line_h3.txt`,
  `runs/posctl_p101_h11.txt`).
- **Positive controls.**
  - On the plane: L (the curve on a random line) is finite, vdim 3605 (cluster, exact).
  - The [1] formulation does see a zero. On the census line h = 11 mod 101, F3 has one F_p-rational zero; core + F3
    is non-unit there (vdim 1 in DRL, 32 = 2^5 in the x2 form), while F3F4 and F1F3 are `[1]` in both forms
    (`runs/posctl_p101_h11.txt`).
  - The census driver `z0_census.py` reproduces the prior's orbit-based census at p = 101 (`runs/census_test_p101.txt`).
- **Not done:** an ideal-level second method. Z0C F1 (S1 = C n {F1 = 0} in solve mode, then F2..F4 on it) was killed
  at 128G after 2 h 21 in degree 18 (matrix 2.07M x 2.90M), the same wall as the DRL planes (JOBS 14:04). A weighted
  solve-mode form is sound (zeros pull back) but multiplies the point count by up to 32, so FGLM would be much larger.
  I did not request a rerun.

## 2. The plane h = 0 (brief item 3)

`z0_h0.py`, `runs/h0.txt`; CLAIM mod 65521 and 65519. The core of `z0lib` divides by powers of h, so h = 0 was rebuilt
from the 19 constant-pivot equations with h := 0.
- **The 14-equation form was too large.** Unit pivots s^k leave 14 equations in 12 unknowns and s. In this form e7_4
  and e7_5 become free, and F4 = a + b e7_5. With s symbolic it exceeded 5 GB.
- **Promoting e3_3 made it small** (pivots s^k x polynomials in e3_3, K58): 5 equations in e3_1, e3_2, e3_3, s. The
  guard loci are e3_3 in {0, 1/8, 1/24, 1/32}; 0 and 1/8 are kappa_6 = 0 (kappa_6 = 2880 e3_3 (8 e3_3 - 1) there).
- **No jets.** The jets alone (exact -l 2) are `[1]` on the main chart and on e3_3 = 1/24 and 1/32, at both primes.
- **Controls.** Without the guards s kappa_6 the main chart and e3_3 = 1/32 are positive-dimensional. All 100 fibres
  (0, s0) mod 101 are empty in the unpromoted form (`runs/h0_census_p101.txt`).

So M40's model has **no (AX0) stage-9 jet with h = 0 and s kappa_6 != 0**, and Z_0 (and stage 10) hold there
vacuously.

The guard h s cannot be dropped from the main inputs. The divided core has positive-dimensional spurious components on
h = 0 and on s = 0 even with kappa_6 != 0 (`guard_test.py`, `runs/guard_test.txt`).

## 3. U35 as an identity (brief item 4a)

`u35.py`, `u35b.py`; `runs/u35_65521.txt`, `runs/u35_65519.txt`, `runs/u35b_*.txt`. These are exact polynomial
identities mod 65521 and 65519 in all coordinates and (h, g, s), with the same small integer coefficients at both
primes. Over Q they are a CLAIM (no third prime, no reconstruction).

M40's raw stage-10 rows (Model(p, 10), h, g, s symbolic) are affine in the coordinates of levels 6-8 and involve no
level-9 coordinate. With M94's chain vector

    kappa_6 k(g) = kappa_6 k0 - 30 g k1 + 3 h g kappa_6 e8_3     (68342c39, as in swarm/M94/review/ref_kg.py)

the chain's effect on each row read by l1..l5 is:

| row | kappa_6 d_k(g) row |
|---|---|
| x z^5, x y z^4, x y^2 z^3, x^3 y z^2, x y^3 z^2, x y^4 z | O(g^2) identically |
| x^3 z^3 (R3) | 400 g P3 + O(g^2) |
| x^3 y^2 z | 3600 g P5 + O(g^2) |
| x^5 z (SB's row, read by no l_i) | (7/5) kappa_6^2 + O(g) |

with

    P3 = -(1/4) E_5(0,1,0)|_{g=0},   E_5(0,1,0) = -4 P3 + 4 g (e3_1 h + 5 e3_2 h - 18 e3_0 s - e3_3 - g s),
    P5 = (h - s) L^2 + 2 (3 e3_0 - e3_2) L - h L - e4_0 + e4_1,   L = 2 e3_3 + h^2.

So on the stage-9 variety P3 = g (e3_1 h + 5 e3_2 h - 18 e3_0 s - e3_3 - g s) = O(g) for a bounded low jet, and

    kappa_6 dF_i . k(g) = c_i g P3 + O(g^2) = O(g^2),   c = (0, 0, 1200, -4800 (h + 2s)),  i = 1..4

(F1, F2 identically; F3, F4 through R3). This is U35. Along y_n = y_b + t_n k(g_n), F_i changes by t_n O(g_n^2) /
kappa_6. On class 1 (t ~ c'/g) that is O(g) -> 0, so F_i -> F_i(y0): the continuity step of M94's reduction. On
class 2 (t ~ C/g^2) it stays finite.

Caveats:
- The identity needs kappa_6 bounded away from 0 (k(g) has 1/kappa_6).
- It covers the escape along k(g) only. If the second-order part of a class-2 escape points in another direction w,
  that direction needs dF_i . w = O(g) (M94's Lemma L says the escape is along the chain; not re-checked here).

**For U36 / M99 (fact d6cc5cff):**
- The first-order footprint of the chain on the read rows is exactly the row x^3 y^2 z. Rows x^3 z^3 also get one,
  but it is a stage-5 condition and vanishes on the variety.
- This gives a closed form: **rho = 3600 P5 / kappa_6 at g = 0.**
- Check: rho = 15.039 at the certified jet of 52560-, against M99's 15.019 at the last arc point. The difference is
  the h-drift of K91, the orchestrator's note.
- P5 is non-zero at all 2311 points of the curve over h = 3 (mod 65521) and at all 14 certified real jets
  (rho from -262 to 1618). So {rho = 0} meets the (AX0) curve in finitely many points (P5 is not identically zero
  on it).

## 4. kappa_6 at the class-3 and small-sigma ends (brief item 4b)

`kap6_ends.py` (M94's classify2 machinery, float64), `runs/kap6_ends.txt`. Values are read as trends along each arc
(kappa_6/g and the slope), not at the last arc point, which drifts in h (K91). Numerical.

| half-arc (M94 class) | wall point (h, s) | kappa_6 along the approach | reading |
|---|---|---|---|
| 36387- (3) | (0.838, -0.338) | 37.60 -> 37.64, relative size 0.16 | **kappa_6 -> 37.6: not a kappa_6 -> 0 end** |
| 45067- (1, stalled) | (0.7065, 0.4711) | kappa_6 / g = 25.52 to 4 digits on \|g\| in [1.86, 2.0]e-3 | kappa_6 -> 0 (\|kappa_6(0)\| < 1e-4) |
| 42487- (1, stalled) | the same point, other side | kappa_6 / g = 25.52 | kappa_6 -> 0 |
| 46991+ (escapes) | (0.573, 1.23) | kappa_6 / g = -222 .. -244 | kappa_6 -> 0, about linearly |
| 24883-, 79466- (escapes) | s drifting | kappa_6 ~ g^0.6, s moves by 0.15-0.26 | inconclusive |
| 36907- (unresolved) | (0.197, 1.2) | changes sign near \|g\| = 5e-4, relative size <= 5e-4 | near a kappa_6 = 0 point |
| 35028+, 70716+ (escapes) | | no trend (tracker stalls) | inconclusive |

- **The brief's hypothesis fails at the class-3 end.** It said the class-3 end 36387- is a kappa_6 -> 0 end. In fact
  kappa_6 -> 37.6 there, and e5_1 ~ 1/g (6e4 at \|g\| = 2.4e-4). Its small sigma_13/sigma_1 (4.5e-5) comes from the
  large e5_1 entries in sigma_1, not from kappa_6.
- **The kappa_6 -> 0 ends do exist.** The two stalled class-1 half-arcs (45067-, 42487-: one crossing of the wall, two
  sides) end at kappa_6 = 0. They are (AX0_2) ends, outside Z_0's hypothesis. The tracker stalls there, and Krawczyk
  fails at 45067-, as at a singular point would be expected. Together with 46991+ (and probably 36907-), they make the
  kappa_6 -> 0 gap concrete: it has real ends.

## 5. What Z_0 gives for the edge, and what it does not

With Z_0 (mod p), h = 0 and U35 as above, M94's reduction runs as follows. A near-failure of (i) that concentrates at
the wall g -> 0 has bounded levels 3-5 and h s -> h* s* != 0. If it also has kappa_6 bounded away from 0, it ends at a
class-1 (AX0) jet: this uses F5's pole on class 2 (U36, numerical, d6cc5cff), where rho != 0. There F1..F4 are
continuous (U35, exact), so they vanish at that jet, which Z_0 excludes mod p.

Still open (graded):
1. **kappa_6 -> 0 ends** (Sec. 4: real ones exist; the fibres are positive-dimensional at g = 0). They need their own
   statement on kappa_6 = 0 (the (AX0_2) stratum).
2. **The class-2 surface D2** (U36 is numerical; {rho = 0} is the exceptional set). rho = 3600 P5/kappa_6 is now
   explicit (Sec. 3), so the set where rho = 0 can be computed on the 14-of-15 set S0. That is a follow-up and needs
   I83's chart.
3. **Unbounded low jets** (the 28 stretches): not covered.
4. **Over Q:** two primes only (CLAIM). A Q-statement needs a certificate or the usual multi-prime reading.

## 6. What failed, unfinished runs, pending cluster jobs

- DRL planes: 4 jobs killed at 128G (degree 18). The 380G rerun of Z0 65521 was cancelled as redundant.
- Z0C F1 (second route): killed at 128G (degree 18). Not resubmitted.
- The other Z0C controls (L and F1 at 65519, V at both primes) were never submitted, and I do not request them now.
  V would only matter if Z_0 were non-empty.
- h = 0 in the 14-equation form: unfinished locally (5 GB); replaced by the promoted form.
- **Pending: Z0CEN**, the full h-line census at the 15 primes 101-173 (jobs 30608614-23, 30608630-34; 2-5 h each,
  submitted 12:25). After the `[1]` at two primes it is only extra evidence (K54); a non-zero "all four" line would
  contradict the `[1]` and must be read.
- The prior's z0_vpoints.py (V's points) was not rerun: with Z_0 empty mod p, M96's N1 question is moot for Z_0.

## 7. Next steps

1. Read Z0CEN when it ends (minutes): tally lines; expected "all four: 0" at all 15 primes, with single zeros as the
   control.
2. **kappa_6 = 0 (the (AX0_2) stratum)** is the next statement for the edge. It is a separate system: kappa_6 = 0
   is a guard locus with positive-dimensional fibres at g = 0, so it needs its own chart. One way: promote kappa_6
   (or eliminate e3_0 by kappa_6 = 0) and redo z0lib's reduction without the kappa pivots. Plan the weighted form from
   the start. Size: like this lane, a day with cluster runs of about 128 GB.
3. **{rho = 0} on S0 (class 2)**, with rho = 3600 P5/kappa_6. Needs I83's chain chart for S0. A sample first: P5 at
   class-2 ends from M99's data.
4. A Q-level statement for Z_0 (a lift certificate, K67-style) is beyond current tools for a two-parameter plane. A
   third prime at 128 GB x 2 h is cheap if wanted.
5. Use the weighted x2 form by default for (AX0)-type planes. M48's C10SYM chart AN in model J could be retried in a
   weighted order (it timed out in DRL); it would then be a second model for the stage-10 consequence.

## 8. What this says about the structure (graded)

- **(Exact mod p.)** The wall g = 0 is benign for F1..F4. The chain k(g) moves the rows they read only at order g^2,
  except for one term that is a stage-5 condition. Rows read by F5 carry the single first-order term 3600 g P5. So
  "F5 is the only functional that sees the escape" has an algebraic reason: the triangular structure leaves exactly
  one z^1 row (x^3 y^2 z) with a first-order footprint.
- **(CLAIM mod 2 primes.)** On (AX0)'s stage-9 curve (degree 3605 on a generic line, 2311 sheets over h), F1 and F2
  have no common zero. The four stage-10 functionals restricted to the curve are as independent as random functions
  would be. Single zeros occur at about one per F_p-rational line, and pairs never.
- **(Numerical.)** kappa_6 -> 0 is a real boundary mechanism at the wall, distinct from class 3: class 3 (e5_1 ~ 1/g)
  happens with kappa_6 far from 0.
- **(Heuristic.)** The plane cost is the coupling of the two parameters through the dense (h, s)-coefficients. h-lines
  cost 1-4 GB, a generic line 74 GB, the plane about 125 GB weighted. With Kummer weights on the unknowns the matrices
  stayed at 0.5-1.0M rows at degrees 20-22 (2.85M at 25), where DRL had 2.6M rows at degree 18.

## 9. New ideas and unexplained observations

- **I-a (idea).** The weighted x2 form decided the plane that DRL could not, at the same 128G. Re-try earlier DRL
  "no answer" planes (C10SYM chart AN) weighted before reformulating.
- **I-b (idea).** rho = 3600 P5/kappa_6 is explicit. "F5 finite on class 2" is then the polynomial condition P5 = 0
  on S0: a finite computation once S0 has a chart.
- **U-a (unexplained).** rho(40863-) = 41.3638 and rho(73837-) = 41.3619 at different (h, s) = (0.801, -0.417) and
  (0.470, -0.306): they agree to 5e-5. Coincidence or a hidden relation (both lie in s < 0, both have rho > 0)?
- **U-b (unexplained; data for M103).** q + 4hs is very small at some certified (AX0) jets: -1.0e-5 at 50437-,
  2.8e-5 at 73837-, 0.0076 at 50437+/53478+, 0.0117 at 52560-, 0.017 at 29225+. It is 0.07-0.34 at others
  (`runs/ax0_qcheck.txt`). M103 is asking why q + 4hs is small there.
- **U-c (unexplained).** On the main chart of h = 0, the jet set's special values e3_3 = 1/24, 1/32 coincide with
  M88's ET0 split charts (e3_3 = 1/24, 1/32 on h0 = 0 of E_T). The same pivots appear in two different systems at h = 0.

## 10. Files (all in `swarm/M97/`)

- **Generators and checkers:**
  - `gen_z0.py`: inputs; `cluster/z0_inputs.sha256`; `--h0` for lines, `--kummer` for weights.
  - `eval_s1.py`: functions on a parametrised finite set.
  - `z0_census.py`: census.
  - `z0_h0.py`: h = 0.
  - `u35.py`, `u35b.py`: U35.
  - `kap6_ends.py`: kappa_6 at the ends.
  - `modelJ_line.py`: model J against M40 on lines.
  - `z0_qcheck2.py`: F_i against jetF.
  - `guard_test.py`, `core_struct.py`.
- **Logs:** `runs/` (calib_line_h3, h0, h0_census_p101, u35_*, u35b_*, kap6_ends, kap6_ends_list, modelJ_lines,
  ax0/ and ax0_qcheck, posctl_p101_h11, census_test_p101, guard_test).
- **Cluster:** `cluster/README.md` (Z0GEN, Z0P, Z0W, Z0C, Z0CEN, scheduling); answers in `rounds/R11/JOBS.md` and
  `rounds/R11/cluster_out/M97_*`.
- `prior/`: the prior-art check's scripts (core, build, census mod 101).
