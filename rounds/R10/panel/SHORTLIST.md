Last updated 2026-11-22 23:40 by the panel filter (assessor, Claude Opus 5.5)

# Round-10 panel on (AX)(i): filtered routes and a shortlist of exploration lanes

Inputs: `DOSSIER.md`, `answer_astra.md`, `answer_opus.md`, `answer_fable.md` (PARTIAL), `knowledge/attempts.md`
((AX)(i)), `rounds/R10/IDEAS.md`, `LANES.md`, `JOBS.md`, the fact graph, X41's unrefereed bulletin lines to 23:12.
Aim (the user): understanding the structure of the problem, aimed at (i); not forcing a rigorous statement.
Evidence words of `rules/COMMON.md`. Checks run by this filter: Sec. 2 (`work_filter/`).

Two data gate most routes. (1) **D_T**, the number of points of E_T over a plane: Opus works with 126-500 (126 is
only M70's lower bound, 29d8475f), Fable predicts 1e5-1e6 by a Porteous count (heuristic); M70/ET_PLANES P43 died
OOM at 398 GB (F4 degree 36, `JOBS.md` 21:05), P31 (30083790) still runs. (2) **X41** (unrefereed): full normalized
Gamma11 finite for every g != 0 (`swarm/X41/gamma11_finite.md`), ten real pairs, four elliptic
(`real_gamma_points.md`), one Galois orbit of 1612 points seen at F_37 and not at F_31 (`NOTES.md` 23:12).

## 1. Routes

| route (source) | what it would teach about (i) | overlap, known walls | cheapest decisive first test; kill | verdict |
|---|---|---|---|---|
| R1. One plane section of E_T, Newton lifting along h, norms of core[8] + λ core[5] (Opus 1, 1b) | Whether F1, F2 have a common zero anywhere on E_T over F_p-bar: (i) mod p for all h0 != 0 at once; also D_T and the Galois structure of the section (U20) | M70 (attempts.md, M70 line; I34), K73/I40, M73/I41; round-8 norms were over 536 sheets of one line (`swarm/M60/PRIOR_ART.md`), this is over D_T sheets of E_T. Wall: a complete section; P43 OOM; if Fable's estimate holds, P31 will not answer and the cost (7-30 core-min per point, Opus, measured) is 1e4+ core-h | No local test fixes D_T; P31's answer does. Opus's rehearsal on (1, -2, t) (1 h, 4 cores) tests the machinery only. Kill: no section (P31 and 1b fail); D_T > ~5000 | Shortlist #3, gated on P31 (with R2 and Astra's h = s) |
| R2. Certified real atlas of E_T over D_ell (Astra 1 = Opus 2) | The real arcs of E_T in D_ell, their ends, which rows keep sign: (i) over R at exact level | I29, M65's walk (U14), K21, K46, K66, 45dd7b17, 13aaadad. Walls: completeness needs the complex section (same gate as R1); box widths (U14: Fable expects sign loss above ~1e-9 for natural interval extensions, heuristic). X41 (unrefereed) supplies the s -> 0 end analysis for arcs approaching the symmetric family L | Certify the core[6] zero on M65's arc (h ~ 0.448, 15 x 15 regular zero) and one parametric box from 45dd7b17; 1 h, 2 GB. Kill: certified width < 1e-5 in h or > 1 min per box; no complete section | Merge into #3 (its first test proves nothing without completeness) |
| R3. M40's (R) one stage up as an identity: the odd stage-10 block (Opus 3) | Whether the odd sector is square again at stage 10 (U12, U2) or has a row in (δP, δu11) alone with α v1 + β v2 = monomial x g s, which would give (i) at stage 11 on h g s != 0 without elimination | M40 (R) at stage 9 (K28), M70's odd core (e5f61417, bcdabf6c), re-centring (d23b8cb5), eed8cb38. The odd stage-10 block was never computed: no known wall. X41's "first order first decides at stage 11 near L" fits; if the identity holds, every Gamma11 kernel must be obstructed at higher order (a cross-check) | `swarm/M40/m40_engine.py` Model(p, LTOP=10) + `swarm/M70/oddcore_q.py`'s monomial-pivot staircase on the linearised odd rows, one large prime; 1 h, 3 GB. Kill: every row seeing (Pp, q11) also sees a free, level-9 or core odd column | **Shortlist #1** |
| R4. Elliptic Positivstellensatz with variable multipliers (Astra 2) | A real identity excluding common zeros through g v > 0 | K66 (no real mechanism; certified real triple zeros d3459ac5), K63, K67 (three parameters: no method); if (i) holds over C a Nullstellensatz-size problem is contained in it | Bounded sparse LP, m = 1, 2, <= 2e6 nonzeros, 30-60 min. A Farkas dual kills only the dictionary | Set aside: no evidence of small support (rows of total degree 12-27, `work_astra/core_support.txt`); a negative test decides nothing |
| R5. Integrality lemma: exactness by reduction mod p (Fable 1) | Every clean `[1]` mod p at a rational point with full stage-9 length is exact over Q there; names what censuses cannot see (no clean degree-1 reduction: D, h g s = 0 mod p, inert orbits) | K20, K54; M40 REVIEW v5; X41 already proves with finite-flat Z_(p) models of this kind (`swarm/X41/guard_zero_finite.md`) | Done at (1, 6, 3/5) (`work_fable/disc_exact_1_6_3o5.txt`, CLAIM); left: a referee reads the lemma, Singular std over Q for hypothesis (b) | Set aside as a lane (rigour, a dense set of rational points, never D_ell); one referee hour, with X41's referee |
| R6. Pair-locus curve C12 = π(X9 ∩ {F1 = F2 = 0}) with proved dimension (Fable 2) | Z inside an explicit curve | The proved container E_T (dd5bb762) is already an explicit curve; its dimension <= 1 mod p is what M70/ET_LINES L31 (generic line, running) gives. Wall: line sections of Y1 have ~6000 points (Fable's run: no answer at 266 s, 1.2 GB) | Eliminant of core[0..4] + core[8] on 5-10 lines, cycle types; >= 1 h each, more memory. Kill: Y1 reducible with F2 = 0 on a component | Set aside: superseded by E_T + L31; irreducibility is plane-sized |
| R7. Galois orbits of a triple-zero scheme; Burnside reading of the census (Fable 3, Opus Sec. 5; U5, U19) | Why the census sees nothing; whether triple zeros concentrate on the escape cone D | M67 (09dced9c), M73 (17 triple jets rigid), K54, ca81d136; the orbit count of T (~1e5-1e6 points, heuristic) is not decidable | Run here (Sec. 2): the drop-plane coincidences are accidental. X41's 1612-point orbit (seen at F_37, not F_31) calibrates the census's blindness as Opus's Burnside estimate predicts | Set aside: evidence only; the residual U19 test (tripA hits in non-planar D) is a one-hour check, not a lane |
| R8. Failure searches: E_T ∩ {h = s} (Astra); drop planes of D (Opus); F_(p^2) census at 11, 13 (Fable); parameter infinity near h = k = 0 (Fable) | Where (i) could fail | U10, U19, 322e3b60, 97381efd; M41/M67 censuses; K54 | Drop planes: done here (accidental). h = s: a plane section, same cost as P31. F_(p^2) census: hours, evidence only. Infinity: see #4 | Drop planes set aside; h = s into #3 (as a second section); F_(p^2) census set aside; infinity into #4 |
| R9. Compression of X38's certificate matrix (Astra, side test) | - | X38, K67, M69 | Done by Astra: 15 pivots cancelled, 1042 x 1191 left (`work_astra/support_audit_p*.txt`) | Set aside (Astra's own negative gate) |

## 2. Checks run by this filter (cores 4-7, 3 GB, a few seconds each)

- **Hensel lifts of census triple hits** (`work_filter/hensel_triple.py`, logs `hensel_p<p>_<h>_<g>_<s>_<triple>.txt`;
  exact mod p^24, CLAIM: one prime per point). At all ten hits tested (6 tripA, 4 tripB, p = 37-113) the 8 x 8
  Jacobian of the square triple system in (x, h, g, s) has rank 8: each hit is a simple zero and lifts to a Z_p-point.
  The hits on drop planes lift **off** the plane (valuation exactly 1): tripB (21, 47, 25) and (11, 17, 15) on
  2h + s = 0 mod 67, 37; tripB (25, 19, 25) on h = s mod 67 (also (12, 2, 2) on g = s mod 43). So Opus's reading
  "small orbits on rational drop planes" is refuted, and U19's evidence shrinks to the five tripA hits in the
  non-planar part of D (not testable this way: D's equation is unknown). The double point at (45, 52, 8) mod 107
  (M73's referee) is a mod-p accident: the stage-9 x-Jacobian determinant of the lift has valuation 1.
- **Tops at joint infinity** (`tops_at_infinity.py`, `tops_at_infinity_run1.txt`, `param_tops.py`,
  `param_tops.txt`): for uniform weights and for M68's grading (3, 1, 4, 2, 3; 5, 5, 5) the tops of every CORE10 row
  are x-free parameter forms carrying the pivot monomials h^a s^b: inconclusive (fraction-free inflation). Finiteness
  of V(f0..f4, F1..F4) by a top test would need a fan of weights (M42's toric analysis, archived K41).

## 3. Ranked shortlist

**#1. The odd stage-10 block (R3).** Learn whether the odd sector is square again at stage 10 (then H and E_T have
stage-10 analogues with a dimension count) or isolates (δP, δu11) by a jet-independent row (then (i) at stage 11 on
h g s != 0 by an identity, like rank C <= 26). Kind: prior-art check (1 h), then a short structural lane if the shape
is right. Model: Opus max for the check, Fable for the lane. Cost: local, 3 GB, hours; no cluster. Depends on: nothing.

**#2. Close the s0 -> 0 face (X41 re-aimed; no new lane).** Referee X41's LEMMAs first (`gamma11_finite.md`,
`real_gamma_points.md`, `stage10_generic_audit.md`). Then: do the four elliptic real Gamma11 pairs lie in the
1612-point Galois orbit (so that the F_37 quadratic rigidity transfers, `rational_rur.md`) or in another component;
at each, is the first-order kernel obstructed at second order with a8 and (h0, g0) moving? Outcome: either Z_11 meets
the face s = 0 of D_ell only through jets that escape, or an explicit real curve of non-symmetric stage-11 jets
ending on L inside the closure of D_ell, the first concrete candidate failure (then stage 12 along it). Kind: X41
(Astra) continuation plus a referee (Opus xhigh). Cost: local; X41's cluster jobs run. Depends on: X41's RUR jobs;
M61/IIA10W at 65519 (sheets reaching the 338 (ii-a) jets at s0 = 0 are the (ii-a) first target's).

**#3. E_T's size and its plane section (R1 with R2, U20).** If P31 returns: split the section into Frobenius orbits,
lift along h, decide F1, F2 along all of E_T mod p, add a second section (g = 1, or h = s) for components inside a
plane; the real points seed R2's atlas. Kind: pipeline, Opus max; 30-250 core-h at D_T = 126-500 (Opus), more on the
cluster. If P31 fails like P43: a measurement, numerical monodromy from M65's certified E_T jet to bound D_T (Fable
1e5-1e6 against >= 126); it prices every E_T route; local, about a day, Opus max. Kill: D_T > ~5000. Depends on:
P31 (30083790, limit about 13:48 on 24 Nov), L31 (E_T's dimension).

**#4. Edges of Z in D_ell: parameter infinity, v -> 0, g -> 0.** Learn where the failure set (or E_T(R)) can reach
the boundary of D_ell, given s -> 0 from #2 and h = 0 from ET0. If only at explicit finite sets, Z ∩ D_ell is
relatively compact up to jet escape at D, and what is left is a compact real question (R2, I29); otherwise explicit
ends where near-failures accumulate. Fable's invariant family chi = z, u = (r y, t x, 1) (h = k = 0, W = 0) says
infinity toward h0 / |(g0, s0)| -> 0 is degenerate. First test (1 h): the leading-order system of stage 9 + F1..F4
along two rays (h0, g/ε, s/ε) in D_ell, a Kummer-weighted line in ε (K70); this filter's single-weight top test is
inconclusive (Sec. 2). Kind: exploration, Fable. Cost: local. Depends on: M70/ET_H0 (30083791-3), X41.
