Last updated 2026-11-26 23:18 by the prior-art check of M107 (Claude Opus 5.5)

# M107 prior art: (AX0)(i) at stage 10 over Q (R11 I101), the first test of a lift

The question (orchestrator, 26 Nov): can (AX0)(i) at stage 10 (ea4faafd), Theorem A0's only open input, be proved
over Q? Rank the routes with odds and prices; say what a lane would deliver. Check run 26 Nov 22:09-23:18 on cores
4-7, every computation through `swarm/sw run M107`, at most 2.5 GB per run. Evidence words: `rules/COMMON.md`.
**Nothing here is refereed.** Scripts, commands and logs: `prior/` (`prior/README.txt`; `prior/rerun.sh` reruns the
cheap part in about 8 minutes).

## 0. The answer in brief

1. **This system is much easier to lift than M93's, in the ways that matter, but not everywhere.**
   - **The exact rows exist and are small.** M48's model-J core builds over Q with the same code path in 24 s
     (M93's stage-11 core over Q was never built). Its 17 rows have numerators of at most 36 bits and denominators
     of at most 47 bits, built only from the primes 2, 3, 5, 7, 13, 37, 151. Reduced mod 65521 they are exactly the
     rows of the CLAIM ec049f39 / 43c16443.
   - **Jet infinity over the whole parameter torus is one unit, and it closed.** In the weighting (5, 1, 4) of
     (k3v1, k3v3, k4v4), two of the three charts are empty over the whole torus h s g1 != 0. The third is one unit of
     order 5 with D = 1, its mod-p basis has 64 elements (1.5 s). Its basis over Q reconstructs from 4 primes
     (778 coefficients of at most 72 bits). All four hypotheses of Lemma G'' (2e47fe33) were checked exactly in
     Singular in 18 s. By M85's Proposition P this closes the stratum "parameters p-adic units, a core coordinate
     with a pole" at p = 65521. (Exact check run here; not refereed.) M93's corresponding stratum has five charts of
     orders 1-8 and no rows over Q.
   - **One parameter edge has a small basis over Q too.** At s -> 0 (h, g1 units, both symbolic) the unit has order
     4 with D = 1. Its mod-p basis has 62 elements (7 s), and its basis over Q reconstructs from 18 primes (46610
     coefficients, at most 455 bits; stable at 19). Its exact check in Singular over Q did not finish in 23 min
     locally (T8): unfinished, not yet closed.
   - **What stays hard is where the core coordinates degenerate.** The pivots are h, s, s g1 and h s g1, so on the
     guard faces the core loses equations: every row vanishes identically on h = s = 0. The h-edge (order 6), the
     g1-edge (order 2, but not uniform: D != 1) and the corners (h, s), (h, g1), (s, g1) exceed 2 GB mod p with the
     remaining parameters symbolic. This is the analogue of M93's g0-edge, which ran out of 380 GB, but here the
     whole volume needs only 4 GB mod p.
2. **The question left out one piece: the plane h = 0.** (AX0)(i)'s domain is s g1 != 0, which contains h = 0, where
   the core is not valid. Over Q this plane is a separate statement: M48's native h = 0 core, 57 rows in 11 unknowns
   over (s, g1), `[1]` mod both primes (d5c9a75c). With g1 kept as an unknown under a guard it is a one-parameter
   statement in s, the kind K65's line certificates are made for (its size is not measured). A lane must prove it
   too.
3. **Routes, ranked** (Sec. 6):
   - one-prime lift in model J's core: 30-40 % for piece (A) (h s g1 != 0), 60-75 % for the plane h = 0, about
     25-30 % for all of (AX0)(i) over Q;
   - K67 over the (h, s)-plane with g1 as an unknown: 15-25 %, unpriced;
   - I92 (Z_0 over Q through V and P, M40's model): 10-25 %;
   - direct Groebner over Q: under 3 % (one line over Q did not finish in 560 s; mod p it takes 4 s);
   - the census of 20 primes: not worth running.
4. **Recommendation: launch a target lane** on the one-prime lift at p = 65521 plus the h = 0 plane (`MISSION.md`).
   - Astra (Codex) xhigh, cores 4-7 (the user's choice of 26 Nov).
   - Structure first: the open strata are degenerate corners, where blow-ups, initial forms and valuation arguments
     are the tools.
   - The cluster only with a stated reason why no such argument settles the stratum. The cluster is at its 4 TB
     per-user limit.

## 1. The framing, checked

- **What a counterexample over Q is.** A complex counterexample exists iff an algebraic one does. Take a jet over a
  number field with s g1 != 0 and a place v above p.
  - If h s g1 != 0, its core coordinates (k3v1, k3v3, k4v4) satisfy the 17 core rows exactly. The rows lie in the raw
    ideal localised at h s g1, and the pivots are rational constants times monomials in h, s, g1, so this holds
    over Q (Sec. 4, T1).
  - If h = 0, the core does not apply: the native h = 0 core does (item 2 of Sec. 0).
- **The strata at v** (M83 `theorem.md` Sec. 6, with Lemma S): the core with h s g1 inverted is `[1]` mod p. This is
  ec049f39 (Q != 0) and 43c16443 (Q = 0) together, by Lemma S; Q is a guard of the computation, not of the statement.
  So a counterexample is excluded at v if all six coordinates are integral and h s g1 is a unit. Otherwise it lies in
  one of these strata:
  - (X) a core coordinate has a pole, the parameters are units;
  - (E) some of h, s, g1 lie in the maximal ideal, the core coordinates are integral (faces and corners);
  - (P) some parameter has a pole;
  - and the mixed strata of (X) with (E) and (P).
  Every stratum must close at the one prime of the UNIT (M93 Sec. 1 (b)).
- **Mod-p data alone cannot do it.** (T2) needs characteristic-0 data: M83 Sec. 2 Remark 2. A census of primes is
  evidence, not a proof (Sec. 6, route 5).

## 2. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| M83, M85, M86 (K84) | lemmas for lifting a mod-p UNIT at one prime: Lemma V/V', Corollary T, family form (Lemma G'', Proposition P), Theorem L; (ii-a) on the line g0 = 6 | lemmas proved (cec55bc5, 2e47fe33, 0ccb5a02, 0a191581); stratum (a) of one line closed at one class (CLAIM); 3 lanes for one line | `swarm/M83/theorem.md` Sec. 2-6, `swarm/M85/theorem.md` Sec. 1, `swarm/M86/theorem.md` Sec. 1-2 |
| M93 prior art + gate | the same lift for (AX)(i) at stage 11 (W11ALL): no core over Q; fibre boundary a curve with 5-6 components, five charts of orders 1, 3, 3, 3, 8; edges h0, g0, s0 of orders 4, 3, 8; every order >= 3 unit with three parameters over 3.5 GB; on the cluster the g0-edge unit ran out of 380 GB; about 5 % | walled by size at the g0-edge (STRATEGY Sec. 2 route 2) | `swarm/M93/PRIOR_ART.md`, `rounds/R11/JOBS.md` (M93/GATE) |
| M106 + referee | (AX0)(i) mod 65521 and 65519 on all s g1 != 0 in model J (charts AN weighted (3,2,4)/zg^16, B, h = 0) | CLAIM two primes; I101 opened | `swarm/M106/PRIOR_ART.md`, `REVIEW.md` |
| M48 | model J's core (17 rows in k3v1, k3v3, k4v4; g1 a parameter); native h = 0 core (57 rows, 11 unknowns) | ACCEPTED as constructions; the units mod p | `swarm/M48/j48.py`, `REVIEW.md` |
| M57, M59 (K67) | two-parameter statements over Q by bivariate certificates; (AX0_2)(i) on its whole (h, s)-plane in about 6 core-h | exact, ACCEPTED; "three parameters: no method over Q" | `knowledge/methods.md` K67 |
| M53, M54, M55 (K65) | one-parameter statements over Q by fixed-support line certificates | exact; tool `swarm/M53/cert_line.py` | K65 |
| M97, M103 (I92) | (AX0)(i) in M40's model through Z_0; Z_0 lies in V cup P (53994033, exact) | Z_0 CLAIM mod two primes; V, P over Q not started | `swarm/M103/PRIOR_ART.md` Sec. 6, IDEAS I92 |
| X42 (I97) | (i) in characteristic 0 through E_T | walled by degree | `swarm/X42/PRIOR_ART.md` |

No earlier attempt built (AX0)(i)'s rows over Q, measured its boundary, or reconstructed a three-parameter unit over
Q. `knowledge/attempts.md` (AX0)(i) lists only the mod-p decisions.

## 3. What is new

1. The model-J core over Q (T1): small, exact, and the same as the mod-p core at 65521.
2. The first boundary inventory of (AX0)(i) mod p (T2-T6), with the orders of (T1f) and the first measurement of the
   characteristic-0 half for a three-parameter system (T7, T8).
3. The first unit of any (i)-type lift closed exactly over Q with all three parameters as ring variables (T7, x-inf
   over the torus; unrefereed). M93 named this measurement as the missing one ("one (T2f) over Q with three
   parameters for the order-1 unit") and never made it.
4. The plane h = 0 as a separate piece of the statement over Q (Sec. 1).

## 4. The first test (measured; mod 65521 unless said; logs in `prior/runs/`)

Inputs: `prior/core107.py` (M48's core as M106 builds it, content sha256 4f1bafca..., identical from a rebuild and
from M48's cache), `prior/coreq107.py` (the same over Q).

**T1. The core over Q** (`runs/coreQ.txt`). j48's elimination with X29's exporter in characteristic 0 (fmpq):
- 24 s and 115 MB;
- 18 pivots, each a rational constant times one of s, h, s g1, h s g1;
- 17 rows, numerators at most 36 bits, denominators at most 47 bits, lcm of the denominators 72 bits, built only
  from the primes 2, 3, 5, 7, 13, 37, 151;
- reduced mod 65521 the rows are M48's mod-p rows (17 = 17, equal as sets of normalised polynomials).
So M83's hypothesis (H0) holds for this core at every p outside those primes and the pivot constants' primes.

**T2. Boundary of the fibre at jet infinity, one random point** (`runs/fibre_boundary.txt`; M93's `wscan.py`,
`binf.py`). Over the 439 primitive weights in {1..8}^3 the boundary in P(w) is never empty: a point for 14 vectors, a
curve (a common factor of the top forms) for 425. The points are vertices of P(w), with large orders:

| w | where | order k | length of J + tau | length of J + tau^k |
|---|---|---|---|---|
| (5, 1, 4) | the k3v3-vertex; charts k3v1, k4v4 empty | 5 | 4 | 13 |
| (4, 1, 2) | the k4v4-vertex | 6 | 13 | 46 |
| (4, 1, 1) | the k4v4-vertex | 10 | 13 | 70 |
| (8, 2, 1) | the k4v4-vertex | 24 | 13 | 162 |

The weight matters as much as for M93; the best vector here gives the lowest order and the shortest boundary.

**T3. Jet infinity over the whole torus** (h, s, g1 ring variables, guard zg^g h s g1 - 1; `prior/unit107.py --xinf`;
`runs/units_3par.txt`).
- w = (5, 1, 4): charts k3v1 = 1 and k4v4 = 1 have J + tau = (1) over the torus (empty: they cost nothing). Chart
  k3v3 = 1: tau^5 lies in Jbar + tau^6 over the whole torus ((T1f) with D = 1). Its DRL basis has 64 elements
  (20715 characters), 1.5 s, 0.11 GB (Kummer (3, 1) on the two chart unknowns, guard weight 4).
- w = (4, 1, 2), for comparison: the k3v3 chart is non-empty over the plane h + s = 0 (the boundary jumps there),
  and the order-6 and order-12 units exceed 2 GB unweighted.

**T4. Parameter edges at finite core coordinates, one point each** (a line in one parameter through a random point;
`prior/edge107.py`; `runs/edges_point.txt`). Orders stable at 3-4 points per edge.

| edge | order k | boundary over a point of the face |
|---|---|---|
| h -> 0 | 6 | two planes k3v3 = c_i(s, g1) (k3v1, k4v4 free) |
| s -> 0 | 4 | a surface k3v1 = P(k3v3, k4v4) and two lines |
| g1 -> 0 | 2 | a line k3v3 = 0, k4v4 = c(h, s) (k3v1 free) |
| h, s or g1 -> infinity alone | - | nothing: the line ideal is (1) |

**T5. Faces and corners at finite core coordinates** (the face's parameters set to 0, the rest symbolic;
`prior/face107.py`; `runs/faces.txt`). Dimensions of V(core mod p):
- h = 0: 4;
- s = 0: 4;
- g1 = 0: 3;
- h = s = 0: 4, the whole (k, g1)-space: every row vanishes identically there;
- h = g1 = 0: 3;
- s = g1 = 0: 3.
The faces carry 1- or 2-dimensional families over each point. The corners are fat.

**T6. Edge and corner units with the other parameters symbolic** (`unit107.py --edge`, Kummer (3, 2, 4), guard
weight 4, cap 2 GB).

| unit | (T1f) over the torus | mod-p basis | run |
|---|---|---|---|
| s-edge, k = 4 | D = 1 | 62 elements, 1.3 MB | 7 s, 0.25 GB |
| g1-edge, k = 2 | fails: g1^2 is not in Jbar + g1^3 (the order jumps somewhere, D != 1) | 646 elements, 26 MB | 44 s, 1.43 GB |
| h-edge, k = 6 | ? | unfinished at 2 GB | 2-3 min |
| corners (h,s) k <= 8, (h,g1) k <= 8, (s,g1) k <= 6 | ? | unfinished at 2 GB | about 1 min each |
| any of these unweighted | | unfinished at 2 GB | |

Unfinished runs are not results; they need the cluster (Sec. 7).

**T7. The jet-infinity unit over Q, exactly** (`prior/recon107.py`, `prior/verify107.py`; `runs/xinf_unit_overQ.txt`).
- The basis of T3's chart-k3v3 unit at 31-bit primes: the same 64 leading monomials at every prime and at 65521.
- Rational reconstruction is stable from 4 primes: 778 coefficients of at most 72 bits.
- Singular over Q (exact arithmetic), 18 s:
  - (G'0): G monic, no denominator divisible by 65521;
  - (G'1): std(G) has the leading ideal of G;
  - (G'2): every generator of J (the 17 exact rows in chart form, the guard, tau^6) reduces to 0 mod G;
  - (G'3): std(J mod 65521) has the leading ideal <LM(G)>.
- The order used is 6, not 5. The ideal verified over Q is J = I + tau^6, the same ideal whose mod-p basis
  certified (T1f) (unit107 adds theta^(k+1)). Since tau^5 lies in Ibar_q, so does tau^6. Corollary T then applies
  with k = 6: (T1) holds, and (T2) is Lemma G'' for I + tau^6.
- The Kummer substitution (Y1^3, Y2^2, zg^4) makes the ring free over the plain chart ring, so p-torsion-freeness
  descends to it.
- Proposition P (M85) then gives tau^6 in I_q at every point q of the chart's boundary over every p-adic unit
  (h, s, g1).
- **Reading:** at p = 65521, no algebraic (AX0) stage-10 jet with h, s, g1 p-adic units has a core coordinate with
  a pole.
  - Lemma V reduces every such jet into P(1; 5, 1, 4)'s boundary.
  - The two empty charts take nothing; the third is this unit. On the Kummer cover the statement is the same
    (a free extension, as in K70).
- **Level:** exact, one prime, unrefereed.
  - (T1f) was checked by two engines: msolve's basis with Singular's `reduce`, and Singular's own std of J mod 65521
    (`runs/xinf_unit_overQ.txt`).
  - (G'0)-(G'2) were checked by one engine, Singular over Q. The basis came only from residues, and J was rebuilt
    from the exact rows.
  - It rests on the UNIT mod 65521 only through Lemma U for the integral points, which this unit does not use.

**T8. The s-edge unit over Q** (`runs/s_edge_overQ.txt`). The ideal is I + s^5 with (h, g1) inverted (k = 5 by the
same argument as in T7).
- Same leading monomials at 19 31-bit primes and at 65521.
- Stable reconstruction at 18-19 primes: 46610 coefficients, at most 455 bits, 3.5 min.
- The exact check (`verify107.py`): (G'0) holds (monic, no denominator divisible by 65521). The Singular run over
  Q for (G'1)-(G'3) was **unfinished** at its 1400 s timeout (1.33 GB). So the s-edge is not yet closed. Its basis
  is small but its checks are not, which matches K84's 2-6 h Singular verifications for (ii-a)'s units. A lane can
  run it on the cluster (one core, hours), or check (G'1) by S-pair reductions it writes itself.

**T9. A direct computation over Q** (route 2; `prior/lineq107.py`, `runs/line_overQ.txt`).
- One weighted line (h, s, g1) = (3 + 2t, 5 - t, 7 + 3t) of the exact core, guard zg^4 h s g1 - 1:
  - Singular std mod 65521: `[1]` in 3.8 s;
  - Singular std over Q (exact arithmetic, no modular method): unfinished at the 560 s timeout, 1.7 GB.
- msolve's characteristic-0 mode and Singular's modStd are multi-modular: for a unit ideal their final checks are
  trivially satisfied, so neither proves `[1]` over Q.

## 5. Expected failure mode

- **Where the lift will stop, if it stops:** at the guard faces and corners in core coordinates.
  - The core was eliminated with pivots h, s, s g1, h s g1. On h = s = 0 it vanishes identically (T5), so the
    corners are thick, fat units: order >= 6 for theta = h s.
  - The h-edge has order 6 with two-dimensional fibres, and the g1-edge's order is not uniform (D != 1). That
    leaves a curve of exceptional (h, s) residues, not finitely many classes as on M83's line.
  - These units exceed 2 GB mod p with the other parameters symbolic. Their bases over Q are unmeasured.
- **Fallbacks, in order:**
  - a weighted blow-up of each corner (M83's Lemma V'), which lowers the order and leaves monomial charts;
  - Theorem L at the associated primes (0ccb5a02): bases over the function field of the face for the dominating
    components, plus a mod-p ideal quotient for the vertical ones;
  - a chart adapted to the face, i.e. an elimination whose pivots are units there. Examples: M48's native h = 0
    core near h = 0; the exact (AX0_2) system near g1 = 0, which is proved over Q (946b76e8) but is not yet tested
    mod 65521.
- **Not yet measured:**
  - jet infinity over the faces (the T7 unit with one parameter no longer a unit);
  - parameter infinity together with jet infinity, and two parameters at infinity together;
  - the mixed strata of parameter infinity with the faces.
  Single parameters at infinity are empty at finite coordinates (T4).
- **Two inputs to keep in mind:**
  - The UNIT at 65521 has one solver at volume size (msolve). It is cross-checked at the statement level by M40's
    model through Z_0. A Singular run of the weighted charts mod 65521 on the cluster would give the lift's input a
    second solver.
  - p = 65521 could be a bad prime of some larger basis (G'0 fails). Then switch that unit to Theorem L, or run the
    whole lift at 65519.

## 6. The routes, ranked (odds are planning judgements)

| # | Route | What it needs | Odds | Price |
|---|---|---|---|---|
| 1 | **One-prime lift (I67, K84) in model J's core, at 65521**, plus the plane h = 0 | inventory of the strata (X), (E), (P) and their corners; (T1f) per unit; (T2f) by Lemma G'' (reconstruct, verify) or Theorem L; the cover proof as in M83 Sec. 6; h = 0 by K65 with g1 an unknown (one parameter s), or its own lift | **30-40 %** for piece (A), **60-75 %** for the plane h = 0, **about 25-30 %** for all of (AX0)(i) over Q (exact relative to the mod-p UNIT at 65521 and X29's exporter); about 75 % that a lane closes (X) and the s-edge exactly and returns a priced residual list | 2-5 lane-days; cluster: about 5-10 mod-p unit runs (16 cores, 64-128G, minutes to hours), reconstructions on 31-bit primes (local, or a small array), Singular verifications (minutes locally to hours on the cluster); the h = 0 plane about a lane-day |
| 2 | **K67 over the (h, s)-plane with g1 an unknown** (bivariate certificates over Q, three column orders, exact local intersection bounds at the shared points, a resultant gcd) | a line certificate first (K65's `cert_line.py`, about an hour) to price the support and deg D | 15-25 % (unpriced; the closure of shared curves took M57 and M59 a lane each on smaller systems) | 2-4 lane-days; tens of core-h |
| 3 | **I92: Z_0 over Q through V and P** (53994033), in M40's model, plus c4630cbc over Q | deg V (a cluster hour); an odd core of M40's model at g = 0 (none exists) for P | 10-25 % (STRATEGY Sec. 2 route 4) | several lane-days; weeks if V has thousands of points |
| 4 | **Direct Groebner over Q** (Singular std over Q; a certificate 1 = sum c_i f_i) | exact arithmetic on the volume, or a trivariate certificate | under 3 %: one line over Q did not finish in 560 s (T9); K23 and K67 have no three-parameter method | cluster weeks with no verification tool at that size |
| 5 | **A census of about 20 primes** | 20 weighted volumes, 3.5 min and 4 GB each | evidence only (no p-torsion seen), and none that a decision needs | 70 min at 4 GB on a shared 15 GB workstation, or minutes as a cluster array |

On route 5: a characteristic-0 counterexample makes the system non-unit at every prime except those dividing a fixed
integer, so two random primes in (2^15, 2^16) are already strong heuristic evidence. Twenty more change no decision.
A one-prime proof needs every stratum closed at 65521, not more primes. **Do not run it.**

Route 1 and route 2 share nothing but the exact core of T1. Route 2 is the fallback if the corners resist route 1;
its first test (one K65 line certificate) is cheap. Route 3 lives in another model and gives Z_0 as a by-product (which 319e2825 and I98 need). It is
worth more for (AX)(i)'s g0-edge than for A0.

## 7. Cluster jobs the lane may need (specified, not submitted; only after the structural leads of `MISSION.md`)

The cluster is at its 4 TB per-user memory limit. By the brief's rule, each of these goes out only after the lane
has tried the structural leads for that stratum (initial forms and weighted blow-ups at the corners, the h-adic
Newton polygon at the h-edge, the (AX0_2) chart at g1 = 0), and only with the reason why they do not settle it.
The units that did not fit 2 GB (T6). Inputs from a rebuild of the core: `python swarm/M107/prior/core107.py --prime
65521 --out $OUT/core_65521.pkl`, then `python swarm/M107/prior/unit107.py $OUT/core_65521.pkl --edge E --k K --wk
3,2,4 --gw 4 --write-only 1 --out $OUT`. Hashes (identical from M48's cache and from a rebuild):

| input | sha256 |
|---|---|
| edge_h_k6_w324_g4.ms | 9da4505e44f529b7701c0e533e93935fa4e600a75e7a796b51d068bd8810c019 |
| edge_hxs_k8_w324_g4.ms | c39d2bf94a0ac3bbf7475a8005b254b63621b9ae43211d124ab737b5c221b128 |
| edge_hxg1_k8_w324_g4.ms | 91e86c57f09a2d23db03cbd4bc7a16bdfd15a949c2c44ab4c9622140ea2bf875 |
| edge_sxg1_k6_w324_g4.ms | f619469a8c2734d798388c124fb791bb472039b06fe1837d88f26a2226a87967 |
| edge_g1_k4_w324_g4.ms | cab998c167d037e4d2ceee8a9637313203f797617b9ee68c583f8bea44329d85 |

- **How to run them:** `gen_solve.sh -G g2`, exact linear algebra. These need the basis, not a unit, so no `-l 44`.
  Use 16 cores, 64G, 2 h on `mit_preemptable`; retry at 128G if killed for memory.
- **Weights** (`rules/CLUSTER.md`, Weights):
  - unknowns Kummer (3, 2, 4) (M106's covering vector);
  - guard weight g = 4 (the default);
  - the line check is not required below 128G;
  - the parameters (and theta) are not substituted, so the basis is the weighted ideal's, which is what Lemma G''
    needs (a free extension).
- **What each answer means:**
  - Read whether theta^k reduces to 0 modulo the basis (Singular `reduce`, as `unit107.py` does). Yes means (T1f)
    with D = 1, and the basis size prices the reconstruction.
  - NO ANSWER at 128G: that corner needs a blow-up or Theorem L.
- **Optional:** a second solver for the UNIT at 65521. Singular `std` mod 65521 on M106's weighted AN3 and B3 inputs
  (937967b9..., 9c787f3e...), 4 cores, 32G, 12 h.

## 8. Required reading (for the lane)

- K84 in full, K65, K67, K70, K59, K23 (`knowledge/methods.md`); K63 and K18 (index lines).
- Facts cec55bc5, 2e47fe33, 0ccb5a02, 0a191581 (the lemmas); ea4faafd, ec049f39, 43c16443, d5c9a75c, 67940337,
  881d8f5d, 946b76e8, 7ec0b7a5 (`swarm/sw facts show <id>`).
- `swarm/M83/theorem.md` Sec. 1-6 (Lemma U, Lemma N and Corollary T, Lemma G', Lemma V, the proof skeleton);
  `swarm/M85/theorem.md` Sec. 1 (Proposition F, Lemma C', Lemma G'', Proposition P); `swarm/M86/theorem.md` Sec. 1-2
  (Theorem L and how its hypotheses are checked).
- `swarm/M93/PRIOR_ART.md` (the analogous inventory and its prices) and `rounds/R11/JOBS.md` (M93/GATE outcomes).
- `swarm/M48/j48.py`, `swarm/M48/REVIEW.md` (verdicts 1-2, 6), `swarm/M106/PRIOR_ART.md` Sec. 4-5, `REVIEW.md`
  verdicts 1-7.
- This file and `prior/` (README.txt).

## 9. Recommendation

**Launch a target lane** (`MISSION.md`).
- **Kind:** target.
- **Deliverable:** (AX0)(i) at stage 10 over Q, by the one-prime lift at 65521 in model J's core, plus the plane
  h = 0. Otherwise, the closed strata and a residual list.
- **Model:** Astra (Codex) xhigh, cores 4-7, an X ID at launch (the user's choice of 26 Nov; the files keep
  M107's name).
- **Why it fits:** the open risk is structural (corner charts, weighted blow-ups, valuation arguments at the faces,
  and the cover proof, as in M83-M86). The pipeline part is tooled (`prior/unit107.py`, `recon107.py`,
  `verify107.py`).
- **Structure before the cluster:** the brief makes the rule explicit (`MISSION.md`, "How to work"). This matches
  the instruction given to X45.

**What changed against the question.**
- The first test went past the boundary census: it built the rows over Q, closed the jet-infinity stratum exactly
  (unrefereed), and reconstructed one edge unit over Q. The second measurement is the one M93 lacked.
- The h = 0 plane is added to the deliverable; the question's "three-parameter unit" leaves it out.
- Route 2b (K67 with g1 as an unknown) is added as a fallback.
- The census (I101's first test) is declined.
- The comparison with M93 is split. This system is easier in the exact rows, in jet infinity and in the size of
  the characteristic-0 data. It is not easier at its degenerate corners. There, only the measurements of Sec. 7
  will say.
