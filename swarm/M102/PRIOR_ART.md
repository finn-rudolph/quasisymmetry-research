Last updated 2026-11-26 13:38 by the M102 prior-art check (Claude Opus 5.5)

# M102 prior art: do (i)'s certificate denominators contain the norm of det S? (R11 I86)

The question, as the orchestrator put it on 26 Nov (`rounds/R11/LANES.md`, M102; `rounds/R11/IDEAS.md` I86, from
`swarm/M96/result.md` Sec. 7 N3): the fixed-support certificates of (AX)(i) on lines and planes (X38, M69) have
denominators of degree about 1600 per parameter direction. Do they contain the norm over the stage-9 cover of det S,
whose zero set is the image pi(H) of the pitchfork surface H = {rank M = 27}? If so, part of their size is a known
factor, and a lift (M93) or a smaller certificate could use M96's Cramer identity off H plus a separate treatment of
H. Questions for a lane: why are (i)'s certificates so large; is the Cramer identity a smaller certificate off H; what
remains on H and on E_T. Evidence words follow `rules/COMMON.md`. Nothing here is refereed.

## 0. The answer in brief

1. **No.** The denominators do not contain the norm N_H of det S. Two independent pieces of evidence (CLAIM: mod
   p, sample lines and points):
   - **Existing data (M69, in git).** On five lines at P1 = 2^31 - 1 and P2 = 2^31 - 19, the denominators of X38's
     three sections (degree 1583-1643) pairwise share only powers of h, s, g, g - 2h, g + 4h and, for one pair, the
     order artefact Fq (M69): 12-28 of about 1600 degrees. Of the cover's loci only the plane g = 2h of the escape
     cone D (M31's drop planes) is among them; the rest of D (degree about 184 on a line) and the branch locus are
     not. M96's rational H points lie off these planes (16 of 20, `prior/h_planes.txt`). So N_H divides no two of
     the three denominators: at most one section could contain it, and nothing would make one section special.
   - **Direct test (run here).** The X38 pipeline (M60's stage-11 core, weighted point-lift support, the three
     orders) rerun at the primes where H points are known, with every square section evaluated at the H point and
     at every other F_p-point of a line through it. A section whose denominator contained N_H would be singular at
     every H point. At the E_T jets (on H) mod 43 and 53, 5 of the 6 sections are regular at the H point, against
     a base rate of singular points of 18-36 % on the same lines. At M96's 18 H points mod 11 and 13, 15 of 54
     sections are regular at the H point; there the base rate is 58-72 %, so only regularity carries information.
     In all, 20 of 60 (section, H point) pairs are regular, at 9 of the 20 H points, and each order is regular at
     some H point at every prime. Sec. 4.
2. **The premise fails for a structural reason.** A certificate's denominator is forced only where the system has
   solutions on the line (its eliminant; K65's calibration at stage L-1) or where the support is too small (V(J_S),
   X38 `theorem.md` Sec. 4). H is neither: (i) holds at H points (layer 2 of 6cde18ab off E_T; stage 10 excludes
   every E_T jet tested). g s det S is the denominator of one particular certificate, the Cramer one, an artefact of
   that certificate exactly as a section's minor is an artefact of its column order.
3. **Why the certificates are large.** The bulk of each denominator (at least 98 %) is the section's own minor: a
   1000 x 1000 matrix whose entries have t-degree up to 28 (K65: the support sets the size). The intrinsic part on a
   line, the triple gcd, is 12-26 linear degrees. What the certificates prove off pi(E_T) is already proved for all
   parameters in characteristic 0 by linear algebra on the cover (dd5bb762, M40 Theorem 2; 2755f7f2). A flat ideal
   membership cannot use that mechanism without eliminating the 536-sheet cover, whose monodromy is S_536 (13abce5a),
   so no intermediate structure is available. Heuristic, not tested: 1583-1643 is about 3 x 536 at stage 11, and
   3376 about 6.3 x 536 at stage 10, as for norms of an order-dependent element of the cover's algebra.
4. **The Cramer identity is no smaller certificate, and none is needed off H.** Off pi(E_T) (i) is proved (dd5bb762,
   2755f7f2, ACCEPTED), so a certificate there adds nothing. Written as a parameter-space certificate, the identity
   would need the cofactors adj(S) L (entries: 26 x 26 minors of C in the full stage-9 jet) pushed through the cover,
   and the norm of det S, whose degree on a line (deg pi(H)) has never been computed (`rounds/R10/container_theorem.md`
   item 5). Nothing suggests that is smaller than 1600.
5. **What remains.** On H off E_T: nothing (layer 2 of 6cde18ab, ACCEPTED). On E_T: (i) itself, three functions on
   a curve (K71; Corollary 4 of 2755f7f2), walled by E_T's size (K63; M70, M79). On h = 0: ET0 (M70; M88's T2). This
   is the open core as K71 and `rounds/R10/STRATEGY_i.md` Sec. 2-4 state it; I86 does not change it.
6. **For M93.** No structural factor to strip: its size estimate (Sec. 4, 7 of `swarm/M93/PRIOR_ART.md`) is unchanged.
   One remark, heuristic: by dd5bb762 a characteristic-0 counterexample to the lifted statement lies over pi(E_T), so
   only boundary strata that are limits of E_T jets can carry one. Using that needs E_T's ends (M94: g -> 0; M97:
   Z_0; M101: s = 0) in the lift's charts; no saving is visible now.
7. **Recommendation: do not launch. I86 is answered (no) and should not be carried over.** The findings go to a
   short referee (can be batched with M100, M101). Sec. 6.

## 1. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| X38 (round 9) | plane h0 = 3 at stage 11 mod P1, P2: support of 1206 columns from one weighted point lift, three column orders (degasc, degasc_r7, degasc_rev), line certificates on about 1420 lines each, interpolation, resultants | plane decided mod two primes (97c10cc1, CLAIM); line denominators of degree about 1590; residual on the conic F | `swarm/X38/result.md`, `theorem.md` Sec. 4 (J_S: a regular certificate of a support exists wherever the support matrix has generic rank and is consistent) |
| M69 (round 10 check) | X38's sections on other lines and planes; pairwise gcds of the denominators; the conic's mechanism | the shared conic is an order artefact (one syzygy of cofactor degree 5); pairwise gcds = coordinate and two special planes plus Fq; denominators of degree about 1600 in every direction | `swarm/M69/PRIOR_ART.md` (tests 1-5), `prior/rebind_*.txt`, `prior/fresh_*.txt`, `prior/D_*.txt` |
| K65 (M53, M54) | one-parameter certificates over Q | "the support, not a rescaling, sets the size"; at stage L-1 the eliminant (degree 248) divided both denominators: the only intrinsic factor is where the system has solutions | `knowledge/methods.md` K65 |
| R10 strategy | Sec. 3: "a mechanism would show as a certificate with a monomial denominator and small support; the measured supports say there is none of small size" | size set by the 536-sheet cover (heuristic) | `rounds/R10/STRATEGY_i.md` Sec. 3, 4 |
| Container theorem's referee | pi(H) "a proper closed set with explicit equations" is overstated: the equations of pi(H) are not computed | no one has computed N_H or deg pi(H) | `rounds/R10/container_theorem.md` item 5 |
| M96 (round 11) | the identity S v = L F; layers rigid / H / E_T; N3 (this question) | 6cde18ab, 2755f7f2, 75e0c575 ACCEPTED; N3 "not done"; its referee: "ideas, not checked" (verdict 14) | `swarm/M96/result.md` Sec. 1-4, 7, 9; `REVIEW.md` |
| M93 (round 11 check) | lifting W11ALL's mod-p UNIT to characteristic 0 | not walled in principle, walled by size (units of order >= 3 with three parameters) | `swarm/M93/PRIOR_ART.md` |

No earlier attempt compared a denominator with H, or with any locus of the cover (M69 compared with the recorded
planes and the stage-9 fibre degree only).

## 2. What is new

Only the comparison with H, which the existing gcds already decide and Sec. 4 confirms directly. Nothing else in
the proposal is new: the "smaller certificate off H" is the content of dd5bb762 and 2755f7f2, which need no
certificate.

## 3. Expected failure mode (of a lane on I86 as posed)

It would compute N_H on a line: the product of det S (with a Galois-equivariant normalisation of the left kernel of
C) over all 536 jets at deg pi(H) + 1 or more parameter values, each a full fibre (about 40 s with M96's engine at
65521), then interpolate; deg pi(H) is unknown, probably hundreds to thousands, so this is a cluster array of
hundreds of core-hours. Then it would compare with denominators whose pairwise gcds are already known to be linear
forms, and find "no". The degree of pi(H) would be a by-product that no decision needs.

## 4. Cheapest decisive first test (run; 12:53-13:36, cores 16-19, at most two processes at a time)

Scripts and logs in `swarm/M102/prior/`. Engine: X38's `probe.py` and M53's `cert_line.py` (unchanged), M60's
`core60.py` on X38's `raw11.json` (sha256 5ea8f2d2...).

**(a) Existing data, re-read.** Triple gcds of the three sections' denominators from M69's logs (P1 unless said):

| Line | deg D (degasc, r7, rev) | triple gcd (pairwise extra) |
|---|---|---|
| (3, -7 + 2t, 2 + 11t), X38's | 1583, 1589, 1591 | s^9 g^5 (g - 2h)^2 (g + 4h), degree 17 (+ Fq for degasc, r7; + g for r7, rev) |
| (1, -7 + 2t, 2 + 11t), (5, ...) | 1583, 1589, 1591 | the same |
| (1, 5 + 3t, -4 + 7t), fresh, P1 and P2 | 1583, 1589, 1591 | the same |
| (3 + 5t, -7 + 2t, 2 + 11t), P1 and P2 | 1636, 1641, 1643 | h^9 s^9 g^5 (g - 2h)^2 (g + 4h), degree 26 |
| (3 + t, 1234, 567) | 1595, 1602, 1603 | h^9 (g - 2h)^2 (g + 4h), degree 12 |

H's image is a surface (codimension 1 in the irreducible cover, 13abce5a) and meets every line. If N_H divided two
of the denominators, pi(H) would lie in {h s g (g - 2h)(g + 4h) Fq = 0}. M96's rational H points: 16 of 20 lie
off h s g (g - 2h)(g + 4h) = 0, 13 of 20 also off Fq (`prior/h_planes.py`, `.txt`; the others are on one of these
loci by chance, about 1/p each). So N_H divides at most one of the three. (Reduction from characteristic 0 to 11 and 13: heuristic, for a
surface defined over Q with good reduction there.)

**(b) Direct test at H points.** X38's own sections cannot be evaluated at the known H points: they exist only mod
11, 13 (M96's scans) and mod 43, 53 (the E_T jets), and at these primes `core60.py`'s greedy elimination gives
another core (51-54 polynomials, other order; `prior/core11_p*.txt`), so X38's labels do not transport. So the X38
pipeline was rerun at each prime (M69's "fresh" mode): `prior/h_fresh_lines.py` takes a line through the H point in
a random direction, learns the support at a point of the line off the guard planes, chooses the square section with
each of the three orders, and evaluates at every T in F_p: rank and consistency of the full support, and whether
each square section is singular (D(T) = 0). T = 0 is the H point; the other T are the control.

| Prime, H point | support columns | section regular at the H point | singular points among the controls |
|---|---|---|---|
| 43, (23, 26, 11), E_T | 1923 | r7, rev (degasc singular) | 7, 14, 13 of 39 |
| 53, (1, 3, 39), E_T | 1987 | all three | 13, 14, 12 of 49 |
| 11, 11 H points (10 off E_T; (6, 3, 1) on E_T) | 912-1987 | 5 of 33: (3, 3, 4) all three, (3, 5, 9) r7, (8, 2, 10) degasc | 52, 57, 54 of 79 |
| 13, 7 H points off E_T | 915-1856 | 10 of 21: (9, 2, 3) and (11, 8, 8) all three, (1, 1, 1) degasc and r7, (7, 7, 8) r7 and rev | 39, 38, 41 of 65 |

Per prime, the share of singular sections at the H points (85 %, 52 %, 1 of 6 at 43 and 53) is that of the
controls (69 %, 61 %, 29 % and 27 %) within sampling noise (the three orders on one line are correlated). The full support
was consistent at every H point but one, (8, 3, 6) mod 13, which lies on g = 2h; so do all five inconsistent controls
mod 13 and four of five mod 11. g - 2h is one of the factors all sections share on M69's lines (Sec. 4 (a)), and a
drop plane of the stage-9 cover (M31): the support's intrinsic locus V(J_S) showing up again, not H.

At these small primes the sections are singular at a large share of all points (a pitfall for any root test of
denominators at p <= 53: only "regular at an H point" carries information). Each regular section at an H point
refutes "this section's denominator contains N_H"; the E_T points lie on H (S v = 0 implies det S = 0), so they
count as H points.

Evidence: CLAIM (mod p, one engine chain qexp -> core60 -> X38's pipeline; samples). Not done: a second engine; X38's
own sections at H points (no H point is known mod P1 or P2: finding one needs the norm, i.e. Sec. 3's cost).
Reproduction: `raw11.json` is not in git (53 MB); `swarm/M60/exp60.py 11 sym sym sym <out>` rebuilds it in 91 s
(X38's `reproduce.sh`, first step; sha256 5ea8f2d269ec90353d9b3726877c761a57c23e9af439735e82b4bd7e69771f31). The cores
mod 11, 13, 43, 53 (`swarm/M102/scratch/`, git-ignored) come from `core60.py raw11.json p t u v <out> --order lin`
(80 s each); then `h_fresh_lines.py p <core> 1 <workdir> h,g,s ...` with the points of the table.

## 5. Required reading (if anything is built on this)

`swarm/M69/PRIOR_ART.md` (tests 1-5); `swarm/X38/theorem.md` Sec. 4; K63, K65, K67, K71 (`knowledge/`); facts
6cde18ab, 2755f7f2, dd5bb762, 13abce5a (`swarm/sw facts show <id>`); `swarm/M96/result.md` Sec. 3-4, 7;
`rounds/R10/container_theorem.md` item 5; this file.

## 6. Recommendation

**Do not launch; I86 is answered and should not be carried over.** What changed against the question:
- "Do the denominators contain the norm of det S": no (Sec. 4). No lane is needed for it.
- "Why are the certificates so large": answered as far as anything here can be. Their bulk is section-specific (the
  support sets it, K65); they re-prove by ideal membership a region that M40 Theorem 2 already settles; the cover's
  S_536 monodromy leaves no structure for a flat certificate to use. The "about 3 x 536" reading is heuristic and not
  worth a lane: no decision depends on it.
- "Is the Cramer identity a smaller certificate off H": not needed (dd5bb762, 2755f7f2), and no reason to expect it
  smaller. M96's next step 5 (the polynomial identity on M70's cores as a checkable certificate) would only re-check
  an ACCEPTED fact.
- "What remains on H, on E_T": on H nothing, on E_T everything (K71). That is (i)'s open core, unchanged.
- Kind and model: the orchestrator proposed an exploration lane; I do not agree, since the first test settles the
  question and the follow-ups are answered by existing facts. If the user wants a lane anyway, `MISSION.md` names the
  only one with a measurable output (deg pi(H) on a line; Opus, cluster) and says why I would not run it.
- Candidate records for the referee and the orchestrator: I86 closed (answered no; this file); a line in K65 or K67:
  "certificate denominators carry no locus of the stage-9 cover: X38's three sections share only linear factors, and
  are regular at H points; a denominator is intrinsic only at the eliminant or V(J_S)"; a pitfall line: "at p <= 53
  the X38 pipeline's sections are singular at 18-72 % of a line's F_p-points, and core60's greedy elimination is
  prime-dependent there (51-54 polynomials), so P1 labels do not transport".
