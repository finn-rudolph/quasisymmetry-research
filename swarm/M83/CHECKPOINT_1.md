Last updated 2026-11-23 20:46 by the checkpoint reviewer of M83 (Claude Opus 5.5)

# M83 checkpoint 1 (the lane stopped at its budget, 20:27)

Reviewer: Claude Opus 5.5, fresh context, 20:28-20:46, cores 12-15, 3 GB per process. Read: `MISSION.md`,
`PRIOR_ART.md` Sec. 4, `result.md`, `theorem.md` (all of it), `NOTES.md`, `cluster/README.md`, the scripts
`work/recon_rows.py`, `recon_gb.py`, `check_gb_point.py`, `jk_family.py`, `chartlib.py`, `n1_line.py`, and the logs
`runs/recon_gb_nr2_k3.txt`, `check_gb_point.txt`, `jk_family_N10*.txt`, `jk_family_checks.txt`, `h0_spot.txt`,
`n1_line.txt`. Own checks: scripts and log in `swarm/M83/checkpoint1/` (`checks.txt`, with commands; my code is
written independently of the lane's verification scripts, reading the same input files `scratch/rows_Q_w23111_K3.json`
(sha256 b97e3c46...) and `scratch/G_Q_nr2_K3.json` (1c15655a...), which match the hashes in `result.md`).
No graph or knowledge changes; nothing committed.

## Verdicts

### 1. Lemma V and the skeleton (Sec. 6): SOUND, with three corrections (one of them changes the plan)

- **Lemma V is correct** (valuations, homogeneity of the pieces, reduction onto the top forms). It holds for every
  boundary point of the chart, in the torus or not.
- **The case split of Sec. 6 is complete.** Any failing point over Qbar, any place above p: P integral or not (c1);
  if integral, guards units or not (c2, c3); if units, x integral or not (a); if integral, nr2 a unit (u) or not
  (n). Strata (b), (b') of `PRIOR_ART.md` are correctly folded into (n) and (a) in ratio coordinates. Passing from C
  to Qbar is correct (the failing set is constructible over Q).
- Correction (i), scope. B' inverts the guards, so the skeleton proves part 80ed3538 (h0 g0 (8h0 + g0) != 0) of
  f55883cb. The parts on h0 = 0 and 8h0 + g0 = 0 (dc3541db, c4655d1a) are other facts. (c2) and (c3) are about
  guards that are non-units at the place, not about guards equal to 0. `theorem.md` Sec. 6 should say this.
- Correction (ii), (H0) and stratum (u). The UNIT was computed for charts B and AN, not for chart N's rows f_j.
  So "the f_j mod p are the rows for which the UNIT was computed" (Sec. 0) is not literally true. The deduction is
  easy, but it must be written. The generator builds B, AN and N from the same steps 1-3; it splits on L, and
  s1v is eliminated through L with a unit coefficient. With the Nullstellensatz over F_p[h0, g0], UNIT(B) and
  UNIT(AN) give (rows of N, zt nr2 h0 g0 (8h0 + g0) - 1) = (1) mod p. Lemma U needs exactly that.
- Correction (iii), **no fan is needed** (Sec. 6 (a) item 1, and blocker (1) in `result.md` Sec. 0, overstate it).
  Lemma V for ONE weight vector w sends every non-integral zero to a boundary point of one of the five charts of the
  w-closure. Corollary T needs only (T1) and (T2) at that point, whether or not it lies in the torus and whether or
  not the w-top forms are its initial forms. The lane's own check 6 already closes all of chart nr2, non-torus
  points included. That is why its statement is the full cone "nr2 of maximal rate" and not a ray. On the line,
  stratum (a) is therefore exactly **the five charts of w = (2, 3, 1, 1, 1)**: a2v (mu_2-cover), a3v (mu_3-cover),
  s1v, nr2 and nr3.
  - The real reason to use adapted charts is the order k. Probe (`checkpoint1/checks.txt` item 5; one point
    t0 = 47731 mod 65521; the generator's line rows):
    - At t0 the line rows have no affine zero at all, so (T1) holds in every chart for some k.
    - The first k with tau^k in J_{k+1}(t0): **a2v 3, a3v 4, nr2 3**.
    - In **s1v and nr3**, k = 3 at the boundary points with y_nr2 != 0 and **k = 8 at the points with
      y_nr2 = 0**. Those are the zeros with nr2 small against s1v or nr3: raw-finite zeros with nr2 -> 0,
      `PRIOR_ART.md` strata (a2) and (b').
  - So the cost of stratum (a) on the line sits on {y_nr2 = 0} of charts s1v and nr3. There a better-adapted chart
    (raw coordinates near L with Corollary R, or a weight with smaller w_nr2) may lower k. A tropical fan is a
    possible tool for this, not a precondition.
- Special loci (Sec. 6 (a) item 3): the analysis is fair, and the model example is right. One caveat: Lemma G' is
  sufficient, not necessary. A leading-ideal jump can come with a flat family; for instance a component that leaves
  the chart (C_a at g0 = 9h0) does not by itself break flatness (compare Z_(p)[t]_(t)[y]/(ty - 1)). The special values
  may be cheaper than `result.md` fears. On the plane, the points where special curves cross each other or the guard
  lines (codimension 2) are the likely hard part.

### 2. Lemma N, Corollary T (and E, R), Lemmas F, F', G, G': SOUND, and they say what the lane uses them for

- I checked the proofs line by line: Lemma N (Nakayama on C_q/I_q; the last clause needs phi^{-1}(m_V) ⊂ q, which
  holds with q = phi^{-1}(m_V)), Corollaries T, E and R, Lemma F (graded pieces finite free over a DVR), Lemma F'
  (semicontinuity along P -> Pbar), Lemma G (S = (G)S ⊕ Std, Jsat = J + m Jsat), Lemma G' (the same with (G'1)-(G'3)).
  Both counterexamples are right: (tau^2 - p), and (x(px - 1), p(px - 1)). Lemma I is correct as far as I read it
  (miracle flatness; EGA IV 18.5.11); the skeleton does not use it.
- The use in Sec. 7 matches the hypotheses. Corollary T is applied in arc form with theta = tau, k = 3,
  C = J_3(P) = I(P) + tau^3 (an identity: Phi_j - Phi_j^{<k} lies in tau^k S).
  - (T1) comes from J_4(t0) = J_3(t0) mod p. Remark 6 is correct (J_4 ⊂ J_3, and equal leading ideals give
    equality).
  - (T2) comes from Lemma G' over Lambda = Z_(p)[t] localised at (p, m_t0), followed by a local base change to the
    arc's O (flatness and J S_n = (G) S_n survive it). The point is an O'-point of the chart with tau != 0, and O' is
    a domain.
  - (G'3) follows from "G mod p lies in J_3 mod p" (msolve's basis at 65521, validated) together with (G'2) over
    Lambda. The lane says this, and it is right.
  - The use of Gianni-Kalkbrener in `jk_family.py` is correct: it collects the leading coefficients of ALL basis
    elements, and no element lies in t alone.

### 3. The central computation (check 6 and the (T1) half of check 4): SOUND, rerun, CLAIM as graded

Rerun with my own code (`checkpoint1/verify.py`, `quad.py`; `checks.txt` items 1-3):
- (G'1), (G'2) over Q(t), Singular: std(G) has the 14 leading monomials of G, in both directions. All 24
  generators of J_3 (23 rows and tau^3) reduce to 0 mod std(G). Mod 65521 the leading coefficients of G vanish only at
  t = 0, 1, 2/3, -3/4 (every factor mod p is linear), and no denominator is divisible by 65521. **1.1 s** of Singular.
  A full std over Q(t) of J_3 itself, which I tried first, did not finish in 5 min (stopped), consistent with the
  lane's 23-min failure. Lemma G' does not need it.
- G(t0) against Singular's own std over Q of J_3(t0) at two new rational points, t0 = 11/13 and -17/5: the same
  ideal, 14 elements, the same leading ideal, dim 2, mult 5. **0.4 s each.**
- From the generator's rows mod 65521 (not the reconstruction), at a random t0 = 47731 and at a quadratic point
  t0 = a, a^2 = 17 (a non-residue): tau^3 lies in J_4(t0); J_3(t0) = (G(t0) mod p); the leading ideals agree.
  **0.1-0.3 s.** So (T1) and (G'3) hold there with a second engine (Singular), including one point of residue
  degree 2.
- Total for item 3: about 10 minutes including writing the scripts; the computations themselves take seconds.
  The grade stays CLAIM, for the lane's reasons: the rows over Q are reconstructed, (T1) for all t0 rests on one
  engine's family run at two primes, and the lemmas are unrefereed.

### 4. (H0): rows over Q well defined on the line: SOUND as evidence, not exact; the plane is not addressed

- The generator normalises rows to be monic, and its choices (labels, w-degrees, dropped and eliminated unknowns)
  agree at every prime tried. The reconstruction from 8 primes of 31 bits (248 bits) has coefficients of at most
  36 bits; the denominators contain only 2, 3, 5, 7, 13, 17, 19, 29, 61, 113 and 397. It was validated at the 4
  hold-out primes 65521, 65519, 32003, 1000003.
- **Two fresh primes** (1000033 and 2^31 - 1; generator 5.8 s each; `checkpoint1/rows_fresh.py`): all 23 rows agree
  in their three top pieces, 14848 terms each, 0 mismatches.
- The exact spot check (`runs/h0_spot.txt`: 4 rows equal to rational multiples of M52's core over Q, with p-unit
  factors) is real.
- So the rows over Q on the line are well defined and reduce mod 65521 to the rows used, beyond reasonable doubt. The
  formal step (the generator over Q, line only) is cheap.
- The necessity half of (H0) (a characteristic-0 jet gives a zero of the rows) holds for fraction-free eliminations
  and stripped unit factors whatever the prime.
- Open: the same for the plane rows, which stratum (u) and every plane statement use.

### The gate (h0 = 31962): SOUND (CLAIM)

31962 is not a root of any leading coefficient, either of the J_3/J_4 families mod p or of G over Q(t). My new points
show the same generic structure (dim 2, mult 5). The gate's conclusion stands: the place is not an obstruction, the
reduced-boundary Lemma E never applies in this direction, and the thick form does.

## Do the Next steps rest on anything doubtful?

- Step 1 (referee `theorem.md` Sec. 1-5): no; I found no error, and a referee can be short.
- Step 2 ((H0) over Q): no; it is cheap. Add the written deduction UNIT(B, AN) => UNIT(N).
- Step 3 (the plane version of check 6, chart nr2 only, with the cluster): premature. It covers one chart of five,
  and the plane J_3 family already exceeds 3 GB.
- **Step 4 rests on the overstated fan requirement.** Replace it with the four remaining charts of the same
  w = (2, 3, 1, 1, 1) on the line. Cheap: a2v (k = 3), a3v (k = 4), s1v and nr3 with y_nr2 inverted (k = 3). Hard:
  {y_nr2 = 0} in s1v and nr3 (k = 8 at t0 = 47731). Measure k there in an adapted chart before pricing J_8.
- Step 5 (t = 1, t = 2/3): sound. Note that flatness can survive a jump (verdict 1).
- Step 6: fine, after the line.

## Recommendation

**Continue the same session** for a bounded extension (about 2 h). The changes are a re-scoping, not a change of
foundations, and the lane holds the tools (`work/`). Start a fresh lane with the same brief only if the session
cannot be resumed. What changed, for the brief:

1. No fan. Goal: close stratum (a) on the line g0 = 6 completely at 65521, off a finite explicit list of t. Do the four
   remaining charts of w = (2, 3, 1, 1, 1): (T1) from the families J_{k+1} = J_k mod p, and (T2) from Lemma G' over
   Q(t) (reconstruct k top pieces of the rows; recon_gb as is). Order: a2v, a3v, then s1v and nr3 with y_nr2 inverted.
2. The region y_nr2 = 0 of charts s1v and nr3 (raw-finite zeros with nr2 -> 0): find a chart with small k (raw
   coordinates near L with Corollary R, or a smaller w_nr2) before any J_8 computation.
3. t = 1 and t = 2/3 (Next step 5).
4. (H0) on the line exactly, and the written UNIT(B, AN) => UNIT(N).

Not in the extension: plane runs, cluster requests, the tropical fan, stage 11. The orchestrator decides on the plane
from the number and kind of special values found on the whole line.

## Estimate: can this route prove the (ii-a) first target on the whole plane?

No wall has been found, and the generic part is cheap and mechanical. A complete proof at the single prime 65521
needs:
- (u) The plane UNIT at 65521, cross-checked by a second engine. Chart AN at 65521 is one unrefereed run (M61), and
  65519 cannot stand in, because the strata must close at one prime.
- (n) N1PLANE (cluster).
- (a) Five charts on the plane: families mod p and reconstruction over Q(h0, g0) from tens of primes. The plane J_3
  family already exceeds 3 GB, and J_8 or an adapted chart is needed near y_nr2 = 0. Then every special curve of
  every chart, with its crossing points (codimension 2, mixed characteristic), each a local problem of the M46-M49
  kind.
- (c1) Parameter infinity: a joint closure of parameters and jets, of the size of (a).
- (c2) v(g0) > 0 near the excluded line g0 = 0, where M52's core divides by g0. If jets exist over g0 = 0 mod p, then
  (T1) fails along a whole line and a deformation or rigidity argument is needed.
- (c3) The guard lines.

My estimate: about 3-6 weeks of lane time plus 1-3 weeks of cluster time, and roughly 15 % for a complete proof by
this route (judgment). The likely walls are special-curve crossings, (c2) and (c1). The line g0 = 6 fully closed
(stratum (a) off finitely many t, plus (n) and the line's special values) is a 1-2 session milestone with perhaps a
60 % chance. It is the right test before any cluster time is spent on the plane.
