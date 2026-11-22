Last updated 2026-11-22 10:53 by the M69 prior-art check (Claude Opus 5.5)

# M69 prior-art check: is X38's conic intrinsic? (U13 with I25(a))

Question, as agreed by the orchestrator and the user on 22 Nov (`rounds/R10/IDEAS.md` U13, I25(a)): X38 decided the
plane h0 = 3 of (AX)(i) at stage 11 mod 2147483647 (P1) and 2147483629 (P2) [97c10cc1]; the residual of its certificate
orders degasc and degasc_r7 is the conic F: 48 g0 s0 = (g0 - 24)(g0 + 42), closed by one weighted-F4 run per prime. Is
F intrinsic to (i) or an artefact of the orders? Does the same residual appear on h0 = 1 or 5 at the roots predicted
by the cubic 16 h g s = (g - 8h)(g + 14h) or the quadric 48 g s = (g - 8h)(g + 14h)? Is F in the degenerate-fibre or
branch locus of the stage-9 cover (U8), or in a recorded locus?

## Answer in short

The question is answered by the first test (CLAIM: mod p, sample lines and points, one exporter chain).
- **Artefact of the two orders, but a canonical and predictable one.** The two sections share exactly the homogeneous
  quadric cone Fq = 48 g s - (g - 8h)(g + 14h) in (h, g, s)-space (non-degenerate, so irreducible): measured on two
  lines of h0 = 1, one of h0 = 5, a line with h, g, s all moving and a line with only h moving at P1, and on h0 = 1
  and the moving line at P2. The cubic is excluded (measured; and unlikely a priori: M60's stage-11 core is
  sign-symmetric like CORE10, K55, so a shared factor comes with its mirror, and the cubic's mirror would put a second
  conic -48 g s = (g - 24)(g + 42) into gcd(A, C) on h0 = 3, which X38 did not find). The support and the three
  sections are canonical: relearned on h0 = 1 at both primes they equal X38's.
- **Mechanism.** At every point tested the support columns of cofactor degree <= 5 carry an 8-dimensional space K5 of
  syzygies of the core rows; each order leaves out 8 of these columns, and degasc and degasc_r7 leave out 15 columns
  between them (one in common, row 7 times nr2^4 ni2). On Fq, and only there among the points tested, one syzygy in
  K5 vanishes on all 15, so both sections' columns become dependent and both denominators vanish; degasc_rev leaves
  out other columns and does not vanish. No level of the degree filtration (total or weighted) drops rank on F, the
  full support has generic rank 1000 and is consistent on F (X38 `theorem.md` Sec. 4: then a regular certificate
  of the same support exists there): F is a property of the column choices, not of the support or of (i).
- **Not intrinsic to (i), not in U8's locus, not recorded.** X38 already closed F at stage 11 at both primes, and its
  referee reproduced the conic run (REVIEW v9) and found stage 10 at eight conic points (v12). Stage-9 fibres at 16
  points on F and on Fq are reduced of degree 536 mod 65521, as at 16 points off them. None of the recorded loci
  contains F (X38 `quadric_records.md`; D_ell's boundary g (g - 4h + 4s) = 0 is two planes; the pivots and guards are
  monomials).
- **The question's premise is mis-posed.** "If intrinsic, the plane route becomes plannable for all h0 over F_p(h0)":
  the residual never set the route's cost. Measured here: the denominators of the same sections have degree 1595-1603
  in h alone (h-only line), 1583-1591 on lines in h0 = 1, 3, 5 alike, 1636-1643 on a general line. A certificate over
  F_p(h0) by X38's interpolation would need about 1600 planes' worth of line samples (about 1600 x 100 core-h): I25(c)
  is walled by size whatever the residual. A single further plane costs X38's 100 core-h again; its residual is now
  predictable (one conic F4 per prime, about 15 min), but it decides one more value of h0 mod p and nothing about Z.

**Recommendation: do not launch.** U13 is explained (pending the orchestrator's record) and I25(a) is done; no
cluster campaign is justified by it. Details below; the brief (`MISSION.md`) says the same and lists what to record.

## Closest earlier attempts

- **X38** (round 9): plane h0 = 3 at stage 11 by three fixed-support line certificates interpolated to bivariate
  ones (orders degasc, degasc_rev, degasc_r7 of the wp(2,1,3,2,5,1) support, 1206 columns), resultants, residual
  2317 points on F plus (-48, 0), F closed by weighted F4 (`swarm/X38/result.md`; [97c10cc1], CLAIM). Its records
  check (`quadric_records.md`) compared F with M31's drop planes, M46's boundary curves, X39's planes and M64's
  dictionary: no match; it named the cubic and the quadric extensions and could not choose between them.
- **X38's referee** (`swarm/X38/REVIEW.md` v7, v13, v14): F divides A and C and not B, so the three certificates fail
  together at 2317 points of F, not along F; at the P1 hole the full support expresses 1 (the hole belongs to the
  sections, not to the support); "whether F is intrinsic is open (U13)"; smallest next step: this test.
- **X38 `theorem.md` Sec. 4**: every certificate denominator of a support lies in its ideal J_S; at a point where the
  support matrix has generic rank and is consistent a regular certificate exists, so the point is off V(J_S). Since
  B lies in J_S and does not vanish on F, F was never a component of V(J_S); only the sharing by A and C was open.
- **K64** (pitfalls: "a factor shared by two orders' denominators can be an order artefact (decide it by an
  elimination)"); **K65, K67** (X38's route and costs); **K55** (CORE10's sign symmetry); **M46** (`theorem.md`
  Sec. 3), **M64** (`result.md` Sec. 5): no scaling symmetry of the cores, so nothing forces an extension of F to be
  homogeneous.
- **U8** (M63, M67): a third of the stage-9 fibres at small primes degenerate; the censuses never looked at F.
- **M68** (running now, `swarm/M68/prior/`): the stage-9 escape and non-reduced loci and whether they are cones. Not
  needed here: F is not in them (test 6 below). Its scaling checks and Fq being a cone may interest it.

## What is new

The test on another plane (I25(a)) was the only new element of the question, and it was the first test. Nothing is
left for a lane: the extension (quadric, not cubic), the mechanism (a syzygy of cofactor degree 5 avoiding the
columns both orders omit), U8 and the recorded loci are settled to the level of evidence below. One regularity stays
unexplained and is a candidate ledger entry, not a lane: the shared locus is a homogeneous quadric cone (and the
stripped factors g - 2h, g + 4h are homogeneous too) although the core has no scaling symmetry (M46 `theorem.md`
Sec. 3, M64 `result.md` Sec. 5); a reading through jointly homogeneous top parts of the rows (M46's B-tops,
`theorem.md` Sec. 3) is a guess, untested.

## Expected failure mode (of the lane as posed)

A lane "explaining the conic" would end by explaining a property of a column selection of one certificate method: the
syzygy space K5 and its Plücker coordinates on 15 chosen columns. That is understanding of the tool, not of Z or of
(i). A lane "planning the route for all h0" would stop at the h-degree of the certificates (about 1600), measured here.

## First test (run; cores 8-11, ulimit -v 3 GB, one thread, 10:31-10:50, about 38 CPU-min, peak 1.4 GB)

Scripts and outputs in `swarm/M69/prior/`. Engine: X38's pipeline (`swarm/X38/probe.py`, M53's `cert_line.py`) on
M60's stage-11 core as X38 built it (`swarm/X38/work/core11.pkl`, `core11_p2.pkl`; regenerable by
`swarm/X38/reproduce.sh`); every certificate on a new line passed X38's full-identity check (all 902 rows; the
checker is fault-tested in X38 REVIEW v1). Denominators: `D_<mode>_<line>_<order>.txt`. Each gcd factor is tested
against the candidate loci by exact divisibility of their restriction to the line (`m69util.py`).

1. **Control** (`ctl_gcd_comparison_line.txt`, `rebind_ctl_h3.txt`): on X38's comparison line (3, -7 + 2t, 2 + 11t)
   the rebound sections reproduce X38's denominator (same sha256), and gcd(degasc, degasc_r7) = s^9 g^5 (g - 2h)^2
   (g + 4h) times the two roots of F; degasc_rev shares only the lines.
2. **Other planes, X38's own sections** (rebind: same pivot unknowns and rows; `rebind_h1.txt`, `rebind_h5.txt`):
   lines (1, -7 + 2t, 2 + 11t) and (5, -7 + 2t, 2 + 11t), P1. Degrees 1583 / 1589 / 1591 as on h0 = 3. gcd(degasc,
   degasc_r7) = the same lines times one irreducible quadratic factor, which divides Fq's restriction; not Fc
   (cubic), not F3 (F as a cylinder). degasc_rev shares only the lines (g - 2h, g + 4h replace X38's g - 6, g + 12).
3. **Relearned support** (`fresh_h1.txt`, `fresh_h1_p2.txt`, `support_compare.txt`): on (1, 5 + 3t, -4 + 7t) the
   weighted lift gives X38's support exactly and each order selects X38's pivot columns, at P1 and P2; the shared
   factor is again Fq's restriction at both primes.
4. **Which surface** (`rebind_3d.txt`, `fresh_3d_p2.txt`, `rebind_hline.txt`): on (3 + 5t, -7 + 2t, 2 + 11t) the
   shared factor beyond h^9 s^9 g^5 (g - 2h)^2 (g + 4h) has degree 2 at P1 and P2 and divides Fq's restriction: the
   shared surface has degree 2 (a cubic would give 3 roots). On the h-only line (3 + t, 1234, 567): two roots, both on
   Fq. With X38's conic at h0 = 3 this fixes the quadric as Fq at P1: a quadric containing F is Fq + (h - 3) l with l
   linear; vanishing at Fq's two points on each of the two h0 = 1 lines (tests 2, 3) makes l vanish on the plane
   h = 1, and the h0 = 5 line then forces l = 0.
5. **Mechanism** (`section_rank_p1.txt`, `block_rank_p1.txt`, `excluded_cols.txt`, `level5_syzygy.txt`; P1): at 13
   points (the P1 hole, 4 on F, 4 on Fq at h0 = 1, 5, 4 off F) the full support has rank 1000 and is consistent. The
   1000 columns of degasc, and of degasc_r7, have rank 999 against all rows at the 9 points on F / Fq and 1000 off;
   degasc_rev's have 1000 except at the hole (where B = 0 by construction): a genuine syzygy among the selected
   columns, not a row-selection effect. Rank profiles of the degree filtrations (total degree <= d, weighted level
   <= D) are identical on and off F, on and off Fq. The level-5 syzygy space K5 has dimension 8 at every point
   tested; restricted to the 15 columns left out by degasc or degasc_r7 its rank is 7 on F and Fq and 8 off; on
   degasc_rev's left-out columns 8 at every point tested.
6. **Stage-9 cover** (`s9_fibre_p65521.txt`; CORE10's core[0..4], Singular std, squarefree characteristic polynomial
   of a random T on the quotient as in M63's `e6_census.py`): 8 points on F, 8 on Fq (h0 = 1, 5, random), 8 off F on
   h0 = 3, 8 random, mod 65521: all 32 fibres reduced of degree 536. If F were in the branch or degenerate-fibre locus,
   every point of F would fail.
7. **Sign symmetry** (`sign_symmetry.txt`): every row of M60's stage-11 core (as in `core11.pkl`) is homogeneous for
   the parity (s1v, ni2, ni3 odd; nr2, nr3 even; h, g, s odd); so a section's denominator satisfies D(-p) = +-D(p).

Evidence: CLAIM throughout (mod p; samples; one exporter chain qexp -> core60). Scope: X38's support and its three
orders only; another support or order has its own shared factors, if any. Not done: the second prime for tests 2, 5;
X38's pruned plane structures were not rebound (the unpruned sections share F on h0 = 3 as the plane curves do, test 1).

## Required reading (if anything is built on this)

`swarm/X38/result.md` (structure section), `quadric_records.md`, `theorem.md` Sec. 4, `REVIEW.md` v1, v7, v9, v12-14;
facts [97c10cc1], [72c2e645], [91e6b7a5], [fc3ae9bc], [6394de0d]; K55, K64, K65, K67; `knowledge/attempts.md`, section
(AX)(i), X38's line; `rounds/R10/IDEAS.md` U8, U13, I25.

## Recommendation

**Do not launch.** What changed against the question:
- U13 is answered (artefact of the sections; the canonical extension is the quadric cone Fq, not the cubic; mechanism
  named; not in U8's locus nor in a recorded locus). Suggested records for the orchestrator: U13 -> explained, with
  this file; I25 (a) done, (c) walled by the h-degree about 1600 (measured), (b), (d) unchanged; a line in K64 or K67:
  "X38's sections share the quadric cone 48 g s = (g - 8h)(g + 14h) on every plane (a syzygy of cofactor degree 5
  avoiding the columns both orders omit), so a further plane's residual is predictable"; a ledger candidate for the
  homogeneity regularity above.
- No cluster campaign follows from it: a second plane (h0 = 1 or 5) would cost about 100 core-h, decide one more h0 mod
  p, and test only what is now predicted. If the user wants it anyway, the closure is planned in `MISSION.md`.
- Nothing here needs 6 GB.
