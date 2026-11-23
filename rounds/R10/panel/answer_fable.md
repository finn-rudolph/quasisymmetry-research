Written 2026-11-22 23:03 by the Fable panelist (Claude Fable)

**PARTIAL.** Written at the orchestrator's stop request (usage limit). Sections 0-6 are what I have; Sec. 7 lists
what I still meant to do. One check was stopped before it answered (Sec. 2, first test).

# Panel answer (Fable), round 10: routes to (AX)(i)

Evidence words as in `rules/COMMON.md`. "[checked]" = measured for this answer; scripts and logs are in
`rounds/R10/panel/work_fable/` (each run under 2 GB on cores 0-3, mod p unless said). Nothing here is refereed. I did
not read the other panelists' answers. I read the dossier, `rounds/R10/IDEAS.md`, the (AX)(i) section of
`knowledge/attempts.md`, K42/K65/K67/K70/K72/K73, the guide Sec. 4-6, M40 `theorem.md`, M63, M60, X40 and M70
`result.md` (M70 in part), and M65/M67/M73 logs. Not read: X41 `NOTES.md`, M64 and M68 in full, X39.

## 0. Diagnosis: what a proof of (i) has to be

- **(i) is a zero-dimensional emptiness in three parameters** (heuristic, from [f306189d] and M64's count: five
  functions on a 3-fold, margin 2). If Z (the failing set) is not empty it is expected to be finitely many algebraic
  points. A statement on a line, a plane or any surface says nothing about an isolated point off it, and Theorem 1
  cannot tolerate one isolated real failing jet at the crossing (note of fact [313adedb]). So no finite list of
  statements with at most two parameters, censuses and local theorems proves (i) on D_ell: a proof is one
  three-parameter elimination or an identity. I found no route around this; the three routes below deliver
  unconditional statements strictly stronger than generic validity, and say exactly what is left.
- Moving off the crossing does not help (heuristic): along l (jets with a != 0) or along the axis (non-invariant
  jets) a solution gives a curve of jets, so only "no curve" is needed there (M66 Prop. Z), but those families have 4
  and 5 parameters, and a closure argument brings a no-curve statement back to a three-parameter boundary statement.
- **Size of the direct elimination** [checked: `moncount.py`, `moncount.txt`, `m60_log_digest.txt`]. Number of
  monomials of weighted degree <= D for M60's stage-11 weights (2, 1, 3, 2, 5) with m further variables of weight 1:
  m = 2 (line + guard) 17 674 at D = 17; m = 3 (plane + guard) 62 066 at 17, 116 450 at 19, 274 348 at 22, 462 761 at
  24; m = 4 (three parameters + guard) 199 883 at 17, 558 513 at 20, 1 041 200 at 22. M60's logs: the h-line closes at
  degree 17 with a widest matrix of 13 586 columns; the plane h0 = 3 reached 47 666 columns at 17 and 70 008 at 19
  (20 % dense) when the 3 GB cap hit, not closed. Reading (heuristic): a plane up to degree about 24 is a problem of
  a few 1e5 columns that fits a 128-380 GB node, and this measurement was never made (M60 Sec. 5 recommends it, K63
  forbids it); three parameters pass 5e5 columns at 20 % density near degree 20, beyond 380 GB, while the plane had
  not closed at 19. I would run the plane once (it prices every two-parameter statement below) and not try three.
- **(h0, g0, s0) is the cheapest coordinate base of the cover** [checked: `basechange.py`, `basechange_2par.txt`; one
  random point per base, mod 65521]: degree 536 over (h0, g0, s0); with one parameter exchanged for an unknown:
  nr2 815 / 871 / 1152 (unknown parameter s0 / g0 / h0), s1v and ni2 1742 / 1814 / 2173, nr3 2083 / 2461 / 2898,
  s2v 3088 / 3511 / 4075; bases with at most one parameter: no answer in 150 s at 1.1 GB (two tried). So no change of
  coordinate base lowers the 536. (These are also the numbers of times a coordinate takes a value over a line.)
- **E_T is large for a plain reason** (heuristic, answers ledger U20): for a 6 x 5 matrix of functions of "type d"
  (d = zeros on a line / 536; d is about 11 for a stage-10 row: 6024 / 536) on the 536-sheeted cover of a plane,
  Porteous gives about 15 d^2 x 536 points with rank <= 4. With d between 4 and 11 (M70 Sec. 1.2: jet degrees 3-9)
  this is 1e5 to 1e6 points of E_T over a general plane. Prediction: M70/ET_PLANES (all E_T points of a plane) does
  not finish; ET_H0, which expects the unit ideal, can. E_T stays a pointwise filter.

## 1. Route 1: exactness by reduction mod p (an integrality lemma); the census becomes a theorem on residue discs

- **Idea.** Lemma (hand proof below, unrefereed). Let p not divide 210, O = Z_(p) or the valuation ring of a finite
  extension of Q_p with residue field k, P = (h, g, s) in O^3 with h g s a unit, and f_j = core[j] at P. Assume
  (a) dim_k k[x] / (f_0..f_4 mod p) = n is finite; (b) the stage-9 fibre at P in characteristic 0 is finite of the same
  length n. Then A = O[x] / (f_0..f_4) is a free O-module of rank n, every characteristic-0 zero of f_0..f_4 at P is
  integral and reduces to a zero mod p. So if (c) core[0..18] at P mod p is the unit ideal, there is no invariant
  stage-10 jet over P in characteristic 0 (relative to CORE10).
  Proof sketch: at a point of the special fibre the local ring is a regular local ring of dimension 6 modulo 5
  elements with an artinian fibre, so it has dimension 1, is Cohen-Macaulay and flat over O (Matsumura 23.1): A has no
  p-torsion. A torsion-free O-module of finite rank n with dim A / pi A = n is free (lift a basis of A / pi A to
  M; an element a outside M with pi^m a in M, m minimal, gives an element of M \ pi M that vanishes in A / pi A). A
  zero x* gives a ring map from A with finitely generated image, so x* is integral. (b) cannot be dropped: a
  positive-dimensional characteristic-0 component can be invisible mod p. M40's referee already asked for "equal
  point counts" for ranks (M40 REVIEW v5); I did not find the lemma applied to unit ideals anywhere.
- **Why it could work / what it gives.** (1) Every `[1]` mod p at a rational slice with equal stage-9 lengths becomes
  exact over Q at that slice (the 150 + 34 slices, once (b) is recorded). (2) Every clean census point with stage-9
  vdim 536 proves (i) at every rational (h, g, s) of its residue disc with a finite Q-fibre: an infinite, Zariski-dense
  set of exact points, against one exact point today, (1, -2, 3/2), which lies on v = 0, outside D_ell. (3) It says
  exactly what the censuses of [09dced9c] and M41 cannot see: failing points all of whose reductions at the census
  primes have residue degree > 1, lie in D mod p, on h g s = 0 or at infinity.
- **Difference from Sec. 4.** Censuses and slices were graded CLAIM because the exceptional primes are unknown (K20,
  K54, guide Sec. 6.3); the lemma names the exceptional primes of a given point (those where the stage-9 length
  drops). It replaces no certificate for a family: on a line or plane the points reducing into D mod p stay open.
- **First test: done** [checked: `disc_exact.py`, `disc_exact_1_6_3o5.txt`]. At P = (1, 6, 3/5), in D_ell (g v = 132/5):
  stage-9 vdim 536 mod 65521, 65519 and 2147483629; core[0..18] is the unit ideal at all three; msolve in
  characteristic 0: dimension 0, degree 536 (94 s). By the lemma (i) at stage 10 holds at (1, 6, 3/5): CLAIM until a
  referee has read the lemma and (b) is confirmed exactly (msolve's characteristic-0 answer is multi-modular; a
  Singular `std` over Q settles it).
- **Kill.** A gap in the lemma (delicate: flatness at the special fibre; hypothesis (b)), or (b) failing at clean
  points. Limit, stated plainly: crossing data are real numbers, so this proves (i) on a dense set of rational points,
  not on D_ell.

## 2. Route 2: an explicit curve that contains Z, with proved dimension (the pair locus)

- **Idea.** Z lies in C12 := pi(X9 ∩ {F1 = F2 = 0}), because both rows must vanish (F1 = c core[8], F2 = c core[5],
  the two smallest rows: 4285 and 8349 terms). Every component of X9 ∩ {F1 = F2 = 0} has dimension >= 1; it is a curve
  as soon as Y1 := X9 ∩ {F1 = 0} is irreducible, since F2 is not identically 0 on Y1 (any clean slice). Y1's section
  over a line is a finite scheme of about 6000 points (6024 for core[5] on (1, -2, t), dossier Sec. 4); Frobenius cycle
  types of such sections at a few F_p-lines decide transitivity, as M68 did for S_536 [13abce5a].
- **Why it could work.** X9 is irreducible [13abce5a]; in M67's census pairs vanish on about p/2 points per prime in
  the half, as one curve would (CLAIM). Only the proof of the dimension is missing.
- **What it gives.** (i) off an explicit curve: generic validity [fc3ae9bc] leaves a non-explicit Z of dimension <= 2;
  this gives Z inside pi(E_T) ∩ C12, with C12 of proved dimension 1. Theorem 1 then holds for every crossing datum not
  on C12, in particular for all data of transcendence degree >= 2 over Q.
- **Difference from Sec. 4.** Generic validity: Z not explicit. E_T: explicit, but its dimension is a census CLAIM and
  its components have unknown, large degree (Sec. 0). M73: values at two points. Here the container is cut out by
  the two cheapest stage-10 rows and its dimension needs only one-parameter computations.
- **First test (about 1 h).** vdim and eliminant of core[0..4] + core[8] with t as a variable on 5-10 lines mod p;
  factor the eliminants; a common sub-sum of all cycle types is the only way Y1 can be reducible. Script:
  `single_on_line.py`. **Not finished**: the first run (line (1, -2, t), DRL, 4 threads, 2 GB cap) had not answered
  after about 6 minutes when I stopped it. M60 reports that the weighted order cannot do such a non-empty control, so
  use DRL with more memory, or Singular `std` + FGLM.
- **Kill.** Y1 reducible with a component on which F2 vanishes (then there is a surface of pair zeros, and that is
  where to look for a failure of (i)); or the line sections too heavy for F4 + FGLM.
- **Where it stops.** "Z finite" needs F3, F4, F5 not identically 0 on every component of the pair curve, i.e. its
  irreducibility, a plane-sized computation (about N1 N2 / 536 = 7e4 points over a plane, heuristic).

## 3. Route 3: (i) from the Galois orbits of one triple-zero scheme (the last rung)

- **Idea.** Let T = X9 ∩ {F_a = F_b = F_c = 0} for a triple with finite zero set (17 isolated census hits; two
  certified real points [d3459ac5]). T is defined over Q, and every F_d is too. On one Galois orbit of T a function
  F_d vanishes at every point or at none. So **(i) holds iff every Galois orbit of T contains a point where some
  other F_d is non-zero**: one evaluation per orbit instead of an elimination. If T is Q-irreducible, one point
  decides (i) on the whole chart, over C.
- **Why it could work.** It is the only reading I know under which the census is more than sampling: each triple is
  hit at 7 of 21 primes (0.33 and 0.48 hits per prime in the half, against 0.5 expected for one orbit closed under
  the sign symmetry K55, heuristic), and at all 17 hits the quadruple is the unit ideal. With Hensel (if the 8 x 8
  Jacobian in (x, h, g, s) is a unit mod p: not checked) each hit is a point of an orbit on which the fourth function
  is non-zero. What is left is exactly: orbits with no F_p-point at the 21 primes.
- **Difference from Sec. 4.** The census (M67) was read as evidence against a generic orbit of quadruple zeros; here
  the triple orbits are the objects and the census certifies them one by one. Norms over the cover (Opus 4, round 8)
  eliminate; this evaluates.
- **First test.** (1) The 8 x 8 Jacobian at the 17 hits (seconds each, CORE10 mod p). (2) The orbit count: hits per
  prime of each triple over more primes, Poisson with mean k/2 for k orbits; ledger U19 already contradicts k = 1
  for the triple (8, 5, 6) (Sec. 4).
- **Kill / limit.** The number of orbits of T is not decidable by the existing methods: T has about
  N1 N2 N3 / 536^2 = 1e5 to 1e6 points (heuristic), so its eliminant is out of reach, and Hilbert irreducibility does
  not apply at the special value 0. This route explains U5 and bounds what is unproved; it does not close (i).

## 4. (a) The most informative ledger observation: U19 (with U5)

- A Galois orbit of triple zeros lies entirely over D or entirely off it, because D is defined over Q. So "5 of 6
  hits of (8, 5, 6) over D" has only two readings. Either it is chance (0.0016), or that triple has at least two
  orbits, one of them over D. In the second case the three functions have a common zero on the surface X9|D, which
  the count forbids (three functions on a surface): a dependency of the stage-10 functions over the escape cone, the
  only place where the data contradict the count model on which the belief in (i) rests. And the orbit off D would
  then have 1 hit in 19 primes against about 9 expected (heuristic), which is odd too.
- U5 says that (i) is very probably true and has no rational structure; U19 says where the margin could be eaten.
  Tests: more primes for this triple only; at each hit over D, whether the lifted point stays on D p-adically.
- Two ledger entries I would downgrade. U14: the "relative size" is |f| / sum |terms|
  (`swarm/M65/review/ref_iv_transport.py`, last lines), a cancellation ratio: CORE10's rows lose 5-11 digits on the
  real cover; it does not measure closeness to a failure. U20: explained by the Porteous count of Sec. 0 (heuristic).

## 5. (b) Where (i) might fail, and how to look

- **Points the census cannot see** (heuristic): isolated algebraic points with no good degree-1 reduction at 29..113,
  for instance points over a quadratic field in which all census primes are inert. Test: a census over F_(p^2) at
  p = 11, 13 (1.8e6 and 4.8e6 points; one more variable w with w^2 a non-residue), which sees every quadratic point.
- **Over the escape cone D** (Sec. 4), and on the seven special planes through the origin (the six of D, and h0 = 0).
- **At parameter infinity near h = k = 0** (exact, hand check, unrefereed): chi = z, u = (r y, t x, 1) solves the system
  (div u = 0, [u, grad chi] = -d_z u = 0, u.grad chi = 1), is invariant under the half-turn, has u(0) parallel to B(0)
  and strain (r + t)/2. It has k = h = 0 and W = 0, so it is outside (AX), but it lies on the common line at
  infinity of all planes h0 = c in the projective parameter space (h : k : r : t). So (i) is false on that boundary
  stratum, no compactness or closure argument can be uniform there, and large (g0, s0) at bounded h0 is the regime
  that degenerates to it. Statements on the chart are not affected. Test: stage 10 at real points (h0, L g, L s) of
  D_ell for L up to 1e4: do the rows decay against their gradients?
- **Over R:** only along E_T(R); M65's walk covers h in [0.405, 1.807] of one arc and stops at a turning point.

## 6. (c) What I would not do

- Three symbolic parameters by weighted F4 on 380 GB (Sec. 0); another base of the cover (Sec. 0); E_T on planes
  (Sec. 0); a pencil of planes by certificates (about 1600 planes, M69), unless the plane measurement of Sec. 0 shows
  a plane costs a node-hour.
- Certified boxes on CORE10 (I29): with a cancellation ratio near 1e-8 a natural interval extension loses the sign on
  boxes wider than about 1e-9 (heuristic); and D_ell has three open ends (g -> 0, where the (AX0) family with its own
  parameter takes over; s -> 0; infinity, see Sec. 5) that no box reaches.
- The ray chart (parameters scaled along rays through the origin): [checked: `grading.py`, `grading.txt`] with
  parameter weight 1 and unknown weights (2, 3, 2, 3, 2) the spread of weighted degrees is 6-14 for core[0..4] and
  10-18 for the informative rows, against parameter degrees 12-27; this is M60's chart s0 = 1, which did not move a
  plane.

## 7. What I still meant to do

- Finish the first test of Route 2 (zeros of core[8] on a line, cycle types on several lines).
- Have the lemma of Route 1 checked at more points and with Singular over Q; find out whether X9 is known to be
  quasi-finite over the whole chart h g s != 0 (it would remove hypothesis (b)).
- The 8 x 8 Jacobian at the 17 triple hits, and the rigidity test at M67's 723 pair hits (is any pair jet on H?).
- Read X41 `NOTES.md`, M64 and M68 in full, and check the Porteous estimate against any measured count on H.
