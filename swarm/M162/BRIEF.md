# M162: the meaning of g = omega_F - 4 and k, and how the profile enters N = 0 (S3-7)

Round 18's aim (`rounds/R18/aim.md`): a more conceptual proof of (N) [2f15dd88] with less casework. N = 0 [866bc8b6]
(X89, `swarm/X89/proof.md`) is the threefold half of (T). Its universal step at the collision point q splits by
g = omega_F - 4 and k = 2 l_FG + omega_F omega_G, and nobody knows why the thirteen profile constants collapse to these
two there. The same g recurs as X88's G = g/(16tcd), M148's Y and kappa, M146's kappa and the R16 survivor
(`rounds/R17/RESULTS.md` Sec. 3 item 2). This lane turns the readings found by the brief writer's first test into a
checked text for X89-a, then attacks the open part: why q sees only (g, k).

Notation. The profile is h(F,G), w(F,G) = w0 e^L with relation (D) of `swarm/M145/hierarchy.md` §1. Its Taylor
coefficients at the axis (1,0) are h_F, ..., omega_F, omega_G, l_.., m_... "g" always means omega_F - 4. M145's
curvature derivative g = Dk (file variable `g0`) is written |g|, ga or `g0` here. Velocity grading as in X88 §3:
a, u, v have degree 1 and eta degree 2. In raw variables that is `g0`: 1, `Qj`: j, everything else 0, once
K gb - Kb g = delta is imposed.

## What is known (brief writer's first test, exact, internally checked; `brief/meaning.txt`, `brief/raw_top2.txt`)

1. **g and k are pure-G coefficients of h.** From (D), recursion (3) of M145: h_G = 0, h_GG = omega_F = 4 + g, and
   h_GGG = 2 l_FG + omega_F omega_G = k. So h(1,G) = (2 + g/2) G^2 + (k/6) G^3 + O(G^4). Then g and k are the first
   two coefficients of h(1,G) - 2G^2, the profile on the axis level |B| = B0 measured from 2G^2.
2. **The model h = 2G^2/F.** With (D) and h(F,0) = 0, h = 2G^2/F is equivalent to (F d_F + 2G d_G) L = 4, i.e.
   w = F^4 psi(G/F^2) with psi free. This class has g = k = 0 and h_F = h_FF = ... = 0, so it has no elliptic axis.
   Along every field line it makes 1/|B|^2 affine in the B-flow time s (d/ds = B.grad) and log|B| affine in Boozer
   time tau (d tau = |B|^2 ds; tau = G0 phi_Boozer in vacuum). For every profile, on |B| = B0:
   (log|B|)_tautau = g (log|B|)_tau^2 + (2k/3) (log|B|)_tau^3 + O((log|B|)_tau^4).
   **It is not a scaling class.** The symmetries B~(x) = mu B(lambda x) give F, G, H, W the weights 2m, 3m+l, 4m+2l,
   6m+3l. The invariant profiles h = cG^2/F, w ~ F^(2c) exist for l = (4c-6)m/3, so every omega_F = 2c occurs
   (3 for B -> mu B, 9/2 for the potential-preserving scaling). S3's "scaling-covariant" guess is therefore wrong as
   stated; the field-line property is what singles out 4.
3. **Boozer form.** Recomputed independently of M151's script, from H and from W: omega_F = 3 + (B20 + 3B2c)/etabar^2
   [4c382de0]. Writing log|B| = etabar X + r^2(beta20 + beta2c cos 2vt + beta2s sin 2vt) + O(r^3):
   - g = (beta20 + 3 beta2c)/etabar^2;
   - k = -3(B2s(B20 - 9B2c) + 4 etabar B33s)/(etabar^4 lambda), where B33s is the sin 3vt coefficient of |B| at r^3;
   - k does not involve iota's shear;
   - **k = 0 for every stellarator-symmetric field** (h and L are even in G there).
   So X89's case k = 0 contains the stellarator-symmetric profiles.
4. **Where the 4 comes from.** C3 at Q = 0 is K Kb [(4 - omega_F)|ga|^2 - h_F omega_G(Kb ga + K gb) + (5h_F - h_FF)|K|^2].
   Here -omega_F|ga|^2 is the profile term (1/2) h_GG G_1^2. The 4 is geometric: [Z Zb] H_2 at Q = 0 is
   4|ga|^2 + (13/2) h_F |K|^2, and its |ga|^2 part is that of 2G_1^2. This split is read from the C3 file plus a
   hand h(F,G)_2. H_2 was not built in an engine.
5. **The velocity layers (V).** In C3 and the twelve level-4/5 rows (raw files, K gb - Kb g = delta imposed):
   - The velocity top is profile-free in every row except C3, whose top carries only omega_F: the (4 - omega_F)|ga|^2
     term.
   - The next layer carries only omega_F, k, omega_G and l_GG, plus C3's h_F omega_G. l_FG occurs only through k.
     These are coefficients of h(1,.) and L(1,.), the profile on the axis level.
   So X88's boundary [beca9ab9], and with it every occurrence of omega_F = 4 listed above, has one profile input:
   C3's top coefficient K Kb (2*2 - h_GG)|ga|^2. It enters the rows through D_u's a^2 term.

Related facts:
- X89's q-step uses only rows from 6H_03, W_12, W_21 (pivots 0, 3, 6; norm and minors from 1, 2, 4, 7).
- M160 (`swarm/M160/result.md` §1) proves N = 0 with rows 0-8 alone.
- At p_u, p_v the profile acts on the four-jets by an h-preserving coordinate change. This is CLAIM, with h_F's field
  the eta-shift -+h_F/2. No representative with <= 4 monomial fields was found for omega_G or omega_F
  (`swarm/M159/REVIEW.md`, verdict 3 and addendum A1-A3).
- At q the family is not flat (closed-fibre length 7, generic length 0 or 1; X89 §5-6).

## The problem

1. **The meaning, checked and written (first, short).**
   - Re-derive items 1-5 with your own code. For item 4, build H_2 in M145's engine rather than reading C3, and give
     the hand derivation of the 4 from M145 §2 (F_2 = 3P^2 + ..., L_1, P_3 from Laplace).
   - For item 5, check it in the chart's velocity grading as well (`swarm/M146/attach/rows/`, S3's
     `rounds/R18/strategy/weights.py`).
   - Decide whether (V) gives a short hand proof of the profile part of X88's (K3), that the velocity top is
     t^nu cd f(a,u,v,eta,G). If it does, write it.
   - Output: a self-contained page for X89-a, "what g and k are". Say for each statement whether it is proved, exact
     or a reading.
2. **Why q sees only (g, k) (the main open question; X89 open question 2).** The first two velocity layers of the
   9-row system carry g, k, omega_G, l_GG and h_F omega_G (item 5). The radial depths add h_F, omega_G (2) and l_GG
   (4) as well. X89's faces at q see only k (weights z:4, h:5) or only g (z:2, h:3, after D_*). Find out why:
   - Is the scalar pair (F, D_12) (k != 0), resp. (F, D_*) (k = 0), on X89's line a coordinate change in (z, h) of
     the same pair for a (g,k)-model profile with the same g and k? One candidate model: every constant zero except
     omega_F = 4 + g and l_FG = k/2. Another: a profile in the class of item 2, deformed by (g, k).
   - Or do omega_G, l_GG and h_F act at q by coordinate changes before the reduction to the scalar pair?
   - Or is the face independence a cancellation with no such reason? A clean negative answer counts.
   - Any mod-p test needs a negative control (random coefficients on the same supports), as in M159's review.
3. **p_u, p_v (optional, last).** If item 2 produces a natural field, test it against M159's omega_G and omega_F
   classes at p_u, p_v (`swarm/M159/brief/fields.py`, `swarm/M159/review/sparse_fields.py`). M159's 14 natural
   fields and its <= 4-monomial search are already negative.

Not wanted:
- A hand derivation of X89's face polynomials P, Q. Their coefficients have up to 25 digits
  (`swarm/X89/collision_certificate.txt`).
- New certificates for N = 0. X89's and M160's stand.

## What we learn

- **If it works:** X89-a states its case split (k != 0 | k = 0 != g | g = k = 0) through the first two coefficients
  of h(1,.) - 2G^2. The other constants enter q only by coordinate changes (or the precise reason they drop out).
  All recurrences of omega_F = 4 are traced to one coefficient of C3.
- **If item 2 fails:** the meaning (item 1) still goes into X89-a. The q-step stays a computed fact.
- **Where a counterexample could live:** nowhere new. The lane explains accepted steps and changes no coverage of (N).

## Setup

Claude Opus, effort xhigh, in the repository. Cores 4-7, 2 GB, time limit 3 hours from 2026-12-07 18:09 (orchestrator,
at launch). The cluster is available (`rules/CLUSTER.md`). Rules: `rules/LANE.md`, `rules/COMMON.md`. Running beside you:
M158's referee (cores 0-3), M160's referee (8-11), M163's brief writer (12-15).

## Reading

- `swarm/M145/hierarchy.md` §1 ((D), (3)), §2 (tube formulas), §4 ((13): C3 = K Kb [Z Zb] R_2).
- `swarm/X88/proof.md` §1 (chart, dictionary), §3 (velocity field and boundary).
- `swarm/X89/proof.md` §4-6 (q, the faces, D_*); `swarm/X89/radial.py`, `collision_certificate.py`; the referee's
  `swarm/X89/review/indep_face.py` (faces at given profiles).
- `swarm/M160/result.md` §1 (rows 0-8).
- `swarm/M151/result.md` Sec. 3.4 and `checks/boozer_level3.py` (Boozer dictionary).
- `swarm/M159/REVIEW.md` verdicts 1, 3 and the addendum (what is known at p_u, p_v, q; contact-orbit tests).
- `swarm/M162/brief/` (`meaning.py`, `raw_top2.py` and their outputs).
