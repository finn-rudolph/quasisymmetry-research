# M277 review: third-order quasisymmetric solutions with a closed axis

Referee, 20 December 2026 (10:00–10:55 EST). I read `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`, `NOTES.md`,
`classification.md`, `pairs.md`, `components.md`, `INBOX.md` and the scripts named below. My scripts and logs are in
[review/](review/); the reruns ran on a copy of `swarm/M277/` (shadow tree in the scratchpad, every other directory
linked), so no lane file was touched.

**In one paragraph.** The lane did not obtain the complete classification, and says so. What it proved stands, with
one correction (the census remark) and one grade raised. The headline, a real periodic vacuum third-order solution
with moving curvature (the *vacuum conic*), **holds in an engine the lane did not use**: M126's vacuum-potential
hierarchy (`swarm/M126/lane/code/level4.py`), with all level-3 and level-4 constants solved, vanishes on it to
$2\cdot10^{-52}$ and $8\cdot10^{-49}$ relative ([review/m126_conic.txt](review/m126_conic.txt)). So it is a
real, stellarator-symmetric, elliptic, non-Killing, non-helical solution of M126's levels $\le4$, and
**(R4$^{\rm hel}$) [`85a384b9`] is answered: no.** Its axis does not close (the lane's interval certificate, and an
independent full-cell integration that reproduces the screw pitch to 20 digits). The conic stratum is complete with
and without pairs; 22 closed conic members are certified, and the generalised tail bound and the perturbation bound
the lane flagged as unreviewed are correct.

## Verdicts

Reruns (all on the shadow copy, `swarm/sw run M277 …`, cores 8–9 unless noted; outputs compared with the committed
`.txt` by `diff`, timings excluded):

| Script | Time | Result |
|---|---|---|
| `vacuum_x31.py`, `vacuum_point.py`, `vacuum_certify.py`, `vacuum_real.py` | 1.4 s, 4.8 s, 9.2 s, 2.4 s | identical |
| `vacuum_tower.py` (third engine, tangent dimension) | 3.1 s | identical |
| `vacuum_smallp.py` | 2 s | as committed; see Errors 1 |
| `families.py` (all seven source families, controls) | 17.7 s | all PASS |
| `pair_parts.py`, `pairs_analyze.py` | 1.3 s, 180 s | identical |
| `closed_check_rows2.py` | 7.2 s | identical |
| `forcefree_certify.py`, `closed_certify.py` | 20 s, 536 s | identical up to timings |
| `closed_certify2.py ff`, `fp`, `sm` (sm on cores 18–19) | 359 s, 558 s, 1574 s | identical up to timings; the rewritten `closed_certified2_*.json` identical |
| `embed_thin.py` (on the json just rewritten by the `sm` rerun) | 61 s | identical up to timings; json identical |
| `unknot_certify.py` (cores 16–17), `tail_check.py` (cores 18–19) | 378 s, 41 s | identical up to timings |

My own checks:

| Script | Time | What it checks |
|---|---|---|
| [review/m126_conic.py](review/m126_conic.py) → [.txt](review/m126_conic.txt) | 2.8 s | the vacuum conic in M126's chart (below) |
| [review/closure_indep.py](review/closure_indep.py) → [.txt](review/closure_indep.txt) | 21 s | closure of the vacuum conic and of all 22 certified members by plain Frenet integration; X31's $H$, $\mathrm{pp}$ at the midpoints |
| [review/lemma1_check.py](review/lemma1_check.py) → [.txt](review/lemma1_check.txt) | 7.5 s | Lemma 1 and the conic identities (sympy) |

| # | Result (hypotheses) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| 1a | **Vacuum conic, existence.** $A$ the root $>1$ of the degree-20 $q$, $\omega/n=1.0850227682\ldots$, $n^2=1.0497682502\ldots$, $J=(\omega-n)A$, conic data (C) of classification.md §1: P4 holds on the particular branch with $\mathrm{pp}=I_2=I_4=0$; real; moving curvature $K\in[0.1359,7.3604]$; periodic data; not Killing; stellarator-symmetric. | **ACCEPTED** | Lane: exact elimination on X31's formulas, Krawczyk box $10^{-40}$ for the real root (reran); X162's rows exact mod $p$ at four $\mathbb F_p$-points of the irreducible locus (in `vacuum_point.py`, reran); X151/X87 jets $R_j=0$, $j\le24$ (reran). **Referee, independent engine:** M126's level-3 condition $\mathcal C_3$ and level-4 residuals $w_{11},e_{03},e_{12}$ (vacuum potential in Bishop coordinates; no code of X31, X162, X87, X151, p4lib) at nine base points over a period, 60 digits, constants solved by least squares: residuals $2.0\cdot10^{-52}$ (18 equations, 3 unknowns) and $7.7\cdot10^{-49}$ (54 equations, 4 unknowns). Negative control $n\mapsto n+10^{-3}$ ($I_2=0$ kept, $\mathrm{pp}\ne0$): $4\cdot10^{-6}$ and $1.7\cdot10^{-2}$. Positive control (Killing helix): $10^{-61}$. Level-2 dictionary found, not assumed: $a=\sigma$, $\omega_0=w_0/4=-n$, $h_F=-n^2$, hence $\tilde Q=-(p+iY)/2$. Solved M126 constants: $h_{FF}=-5.40433955714$, $\omega_F=4.10694198624$, $\omega_G=0$, $h_{FFF}=-12.2807483950$, $\ell_{FF}=-4.13331817041$, $\ell_{FG}=0$, $\ell_{GG}=0.0242365846314$ ($\omega_G=\ell_{FG}=0$: symmetric constants). | — |
| 1b | Vacuum conic, **uniqueness on the conic stratum** (one real orbit up to the reflection). | accepted in outline | elimination reran; uses X31's "P4 iff $H=0$" (the characterisation is accepted in outline in [`1c5c866f`]) and M23 Thm 6 at $I_2=0$ ($\mathrm{pp}=-An^2/2$, checked from the displayed formulas). The excluded factors $s=\tfrac32,\tfrac54$ give no solution (checked by hand). | the "only if" of X31's characterisation, as in `1c5c866f` |
| 1c | Vacuum conic, **axis not closed** for any number of cells. | **ACCEPTED** | Lane: X31's validated closing map, $f_1=-0.05294609272\ldots\pm2\cdot10^{-32}$ (reran). Referee: integration of Frenet–Serret over one whole cell $[0,\pi/\omega]$ (mpmath Taylor, 30 digits; no half-turn lines): the cell is a screw with pitch $t\cdot u=-0.099015990046601127854$ (the lane's $2d$ to all 20 digits) and $\cos(\phi/2)=0.273065546333$; a screw with nonzero pitch has no power equal to the identity. | — |
| 1d | Vacuum conic is **rigid** among vacuum P4 solutions (tangent dimension 2 = orbit + gauge). | accepted in outline | exact mod $p$ at one $\mathbb F_p$-point (reran); rank specialisation gives the upper bound in characteristic 0 | a second prime, or the rank over $\mathbb Q(A)$ |
| 1e | It fails P5. | ACCEPTED | consequence of [`3a5e47e5`] ($\omega/n\notin\{1,\tfrac12\}$) and, in M126's language, of [`38754102`] ($h_F=-n^2\ne0$) | — |
| 1f | The census of M132 could not see it. | ACCEPTED with a correction | Errors 1 | — |
| 2a | **Theorem F, existence of the four pair families on conics** (S+, S−, F−, F+ with the displayed amplitudes and constants; literal convention), and their plateau slices. | ACCEPTED | exact over $\mathbb Q$ on X87's engine (lane) and X162's rows at 13 real points to $2\cdot10^{-39}$ (reran identical); pair parts reran; they agree with the ACCEPTED increments of [`b29712d1`] ($\tfrac23(pa+nb)$ in $Q_2$, $-d/2$ in $C_{32}$, $2pc+3nd$ in $Q_3$) | — |
| 2b | Theorem F, **completeness** on conics: a nonzero pair passes the three rows only in these four cases; never both pairs. | accepted in outline | frequency step read and re-derived (Floquet multiplier $\mu$: $\operatorname{Re}(u\mu^k)=\operatorname{Re}u$ for $k=1,2$ forces $u=0$ unless $\mu=\pm1$; $\mu=-1$ forces $p=n\tan(\cdot)$). **The degree step for all $|d|\ge2$**, which the lane left to X152 §4 beyond $|d|\le5$, I re-derived: on the complexified conic $(\xi+i\eta)(\xi-i\eta)=e^2$, so at a place over $k=\infty$ one of $(\xi\pm i\eta)^{|d|}$ grows as $k^{2|d|}$, while every pair-free row has Laurent degree $\le2$; the coefficient there is $-\tfrac12$ (second pair in $C_{32}$) or $\tfrac13(p_\infty\mp in)$ (first pair in $Q_2$), which is $\pm\tfrac i3\omega$ or $\pm\tfrac i3\omega(2\lambda-1)$ since $p\to\pm i(1-\lambda)\omega$ at the two places; never 0 for $\lambda\in2\mathbb Z$. First-pair terms in $C_{32}$ have degree $\le|\lambda|+2<2|\lambda|$ for $|\lambda|\ge3$; the remaining both-pairs cases $\lambda=\pm2$ are the lane's exact runs | an independent recomputation of the two both-pairs runs |
| 2c | The **radial convention** (second pair with shear allowed iff $\mathrm{pp}\ne0$; first pair forces $j_2=0$). | CLAIM | hand derivation in pairs.md §1, not machine-checked; rests on X166 §2 (CLAIM) | a machine check of the degree-3 and degree-4 radial equations |
| 3 | **Propositions H, H′**: ten closed, embedded, force-free ($\mathrm{pp}=0$) members of `x31` (moving curvature, $G\ne0$, particular branch). | ACCEPTED | H and H′ reran identical (`closed_certify.py`, `forcefree_certify.py`, `closed_certify2.py ff`). Referee: plain Frenet integration of each whole curve closes to $\le10^{-12}$ with cell angles $j\pi/q$ and pitch $\le3\cdot10^{-13}$; X31's $\lvert H\rvert\le3\cdot10^{-13}$, $\lvert\mathrm{pp}\rvert\le2\cdot10^{-14}$ at the midpoints (my evaluation of X31's json). The **generalised tail bound** of `closed_certify2.py` I re-derived: $\lvert\cos wt\rvert,\lvert\sin wt\rvert\le e^{\lvert w\rvert R}$ on the disk, $\lvert k_1\rvert+\lvert k_2\rvert\le(\lvert a+b\rvert+\lvert a-b\rvert)E$, row sums of the 36-dimensional sensitivity system $\le(2\max(\lvert a\rvert,\lvert b\rvert)+2)E$, Grönwall along rays, Cauchy remainder from degree $N+1$; the code uses exactly this ($N$ = `order`, ratio $<\tfrac15$). It is correct. | — |
| 3b | Unknottedness of five members (two-, three-, four-cell `x31`; three-, four-cell F+). | ACCEPTED | `unknot_certify.py` reran identical; logic checked: $G=XY'-YX'$ of one sign with ball enclosures on whole cells, winding one with principal-value increments $<3$ and $\operatorname{Re}(z_{i+1}/z_i)>0$ ⇒ every half-plane bounded by $\ell$ meets the curve once ⇒ closed 1-braid ⇒ unknot. Fáry–Milnor for the two-cell member (total curvature $2.14\pi$). | — |
| 3c | Other knot types (trefoils, torus knots, braids' types). | CLAIM | float64 projections; "closed braid on 2, 3 strands" is certified, which braid is not | a knot-invariant certificate |
| 4 | **Propositions I, I′**: six closed, embedded F+ members on a plateau ($n=2\omega$, $j_2=0$, $V_1\ne0$, $\mathrm{pp}\ne0$; $w=3,4$); six closed S− geometries ($n=-\omega$, $\mathrm{pp}\ne0$ certified), five embedded. | ACCEPTED | `closed_certify.py`, `closed_certify2.py fp`, `sm`, `embed_thin.py` reran identical; closure as in 3 (my integration: $\le2.3\cdot10^{-12}$); P4 by 2a; X162's rows at the midpoints (lane, reran identical). The **perturbation bound** of `embed_thin.py` I re-derived ($D'=D\Omega_\theta+F_{\theta_0}(\Omega_\theta-\Omega_{\theta_0})$, orthogonal propagator, $\lvert\delta\kappa\rvert\le\delta(1+a_{\max}t)$): correct. The sixth S− member: my float least distance between points more than a cell apart is $0.002$ (diameter $3.6$), as the lane says (undecided). | — |
| 5 | P4 tester `p4lib.py` (two affine systems). | ACCEPTED (tool) | affinity asserted on the exported rows at run time; `families.py` PASS with controls | — |
| 6 | Lemma 1 ($(p,Y)$ = on-axis strain in the Frenet frame, $I_2$ its rotation part) and the conic identities ($G=(\omega-n)^2(A^2-1)$, $K(1+\sigma^2)+1/K=2A$, Riccati for every $n$). | ACCEPTED | sympy, [review/lemma1_check.txt](review/lemma1_check.txt) | — |
| 7 | Theorem D ($\eta=0$ empty with a closed axis). | ACCEPTED | by hand: $\nabla p=p'\nabla\psi=0$ on the axis, so $(\mathbf B\cdot\nabla)\mathbf B=\nabla(B^2/2)$ there and $\nabla_\perp\lvert B\rvert=\lvert B\rvert\kappa N$ | — |
| 8 | Theorems A, B, Prop. E (quoted from M23, X31, X153, X151). | as in the graph | `e9ddaa30`, `1c5c866f`; Theorem B is the Riccati first integral $k^2(x^2+n^2)+n^2/k^2$ of X153 REVIEW §1 | — |
| 9 | Prop. G (pairs from the defects of the particular rows); the remark that Killing data carry no pair; $2w=\pm m$ on closed `m23` conics, $w=\pm m$ on closed $\omega=-n/2$ conics; M23's class has no vacuum and no current-free member ($I_2=0$: $\mathrm{pp}=-An^2/2$, $I_4=An/8$). | ACCEPTED | re-derived by hand from the accepted increments and M23 Thm 6 | — |
| 10 | No closed vacuum P4 axis among the known components. | ACCEPTED | from 1c and the cited facts | — |
| 11 | 26 further closed force-free members, knot shapes, `t_first` closures, F+ literal curves. | CLAIM (numerical) | float64 | certificates (two minutes each with the lane's scripts) |
| 12 | `psearch.py` from random starts. | no result | correctly reported as unfinished | — |

## Errors and overstatements

1. **classification.md §4, "Why the censuses missed it"; `vacuum_smallp.py` docstring; result.md, structure
   paragraph.** "q has roots only at 29 and 41, and there $n^2$ and $A^2-1$ are non-squares." Correct statement:
   among $13,\dots,61$, $q$ has roots mod 29, 37 and 41 (and mod 7). At 37 both roots have $A^2+1\equiv0$, so $n^2$
   has a pole there (bad reduction). At 29 and 41, $A^2-1$ is a non-square at every root. **The criterion is $e\in\mathbb F_p$,
   not $n\in\mathbb F_p$:** M132's census covers both square classes of the weight-one coordinates (the $k=1$ chart and
   the twisted chart), so $n^2$ a non-square does not hide a point. What hides it is that at a symmetry point
   $K=A\pm e$, so $h_F/k^2=-n^2/(A\pm e)\notin\mathbb F_p$ when $e\notin\mathbb F_p$. The conclusion, no symmetric
   $\mathbb F_p$-point at the census primes, stands. This makes the vacuum conic consistent with the census CLAIMs in
   `85a384b9`; it was a real test of the vacuum conic, since an $\mathbb F_p$-point would have contradicted one of them.
2. **result.md row 1, classification.md §4:** "CLAIM, internally checked … the check in M132's own chart is left to
   a referee." I did that check in M126's own hierarchy (row 1a). The grade is ACCEPTED for existence and non-closure.
3. **classification.md §3, Theorem F; result.md row 2:** "completes the conic stratum on all branches … in each of
   the three conventions." For the literal and plateau conventions this is accepted in outline (2b). For the radial
   convention it rests on the hand analysis of pairs.md §1 and on X166 §2, both CLAIM.
4. **pairs.md §2 (ii):** "not recomputed here beyond $|d|\le5$." Not an error, but now closed: the growth argument of
   row 2b covers every $|d|\ge2$.
5. **result.md item 3, pairs.md §4, "six solutions with a second pair and shear at $\omega=-n$".** The six closed
   geometries are closed members of `x31` itself at $n=-\omega$. With zero pair they are particular-branch P4
   solutions with $\mathrm{pp}\ne0$, valid in every convention. Only the free second pair added on top needs the literal
   (or radial) convention, because their $j_2\ne0$. The certificate is about the geometry, and so it holds for the
   whole two-parameter pair family.
6. **Scope relative to the graph's P4.** [`b29712d1`] admits transported pairs only with zero transform derivatives,
   that is, the plateau convention. So entries 7a (with $j_2\ne0$), 7b (with $j_2\ne0$) and 7c (F−) are outside the
   graph's P4. The headline "every conic with $\omega=-n/2$ passes the literal third order with a first pair" must
   keep the word *literal*. The lane states the convention in every entry; the graph text must not drop it.

No other errors found. The numerical statements I tested (the 50-digit point, the closure numbers, the $I_2$ of every
member, $\mathrm{pp}$ and $H$ at the midpoints) agree.

## Relation to the graph

**Vacuum conic (rows 1a–1f).** New. It contradicts no proved fact. It refutes the open question `85a384b9` as posed,
and it changes the notes of `4b1dee36` and `4f93b5f8`. M126's levels $\le4$ are tested directly in M126's own code,
so the result does not depend on the graph's identification of vacuum P4 with M126's levels $\le4$.

*Proposed new fact (proved).* **A real periodic non-Killing vacuum solution of levels $\le4$ with moving curvature;
its axis does not close (M277).** Let $A=3.7481243052488845431594708\ldots$ be the unique root $>1$ of
$q(A)=124416A^{20}-1373760A^{18}-\dots+5436403$ (irreducible, `swarm/M277/vacuum_point.txt`),
$\omega/n=1.0850227682025682316\ldots$, $n^2=1.0497682502201351982\ldots$, $J=(\omega-n)A$. The conic
$k^2=A+\sqrt{A^2-1}\cos2\omega(l-l_0)$, $\tau=J-\omega/k^2$, $\sigma=k'/(\omega k)$ with $I_2=I_4=\mathrm{pp}=0$ and
X31's constants solves P4 of `b29712d1` (particular branch; $b_{11}=0$, $c_{21}=c_{03}$). In M126's chart it is a
solution of levels $\le4$ with $h_F=-n^2<0$ (elliptic), $w_0=4n$ up to sign, $\omega_G=\ell_{FG}=0$ (symmetric
constants), stellarator-symmetric, not Killing, not helical. Its data are periodic with period $\pi/\omega$. Each cell
is a screw motion with translation $0.0990159900466\ldots\neq0$, so the axis never closes. It is rigid among vacuum
P4 solutions (tangent dimension orbit + gauge, exact mod $p$; in outline). It fails P5 (`3a5e47e5`, `38754102`). On the
conic stratum it is the only vacuum P4 solution up to reflection (in outline: X31's characterisation and M23 Thm 6).
*Grade:* existence and non-closure ACCEPTED, rigidity and uniqueness accepted in outline. *Evidence:* exact
elimination over $\mathbb Q$ on X31's formulas with an interval-certified real root; four engines (X31's formulas,
X162's rows exact mod $p$, X151/X87 exact mod $p$, M126's level-4 code at 60 digits with solved constants, the last
by the referee); non-closure by X31's validated closing map and by an independent full-cell integration.
*Files:* `swarm/M277/classification.md` §4, `vacuum_x31.py`, `vacuum_point.txt`, `vacuum_certify.txt`,
`vacuum_tower.txt`, `swarm/M277/review/m126_conic.txt`, `swarm/M277/review/closure_indep.txt`.

*Proposed change to `85a384b9` (R4$^{\rm hel}$): status **refuted**.* Add: "The vacuum conic is a real elliptic
stellarator-symmetric non-Killing solution of levels $\le4$ with moving curvature, not one of the four helical points.
At a symmetry point $W\ne0$ and $Q=i\beta$ with $\beta=-(\omega-n)(A-1/K)/2\ne0$, so it also answers
(R4$_\sigma^{\rm hel}$) negatively. The census statements remain true as statements about $\mathbb F_p$-points
(CLAIM per prime): the conic has no symmetric $\mathbb F_p$-point at $13,\dots,61$, because $A^2-1$ is a non-square at
29 and 41, the reduction is bad at 37, and $q$ has no root at the other primes. This is a concrete instance of the
census's miss rate (M132 REVIEW, open question 3), as X151's degree-21 arc was for M141." The parts
`eb8bf9bd` and `828a3af9` stand.

*Proposed note for `4b1dee36` (Q8):* "(R4$^{\rm hel}$) is refuted by the vacuum conic (M277), which does not close.
On the conic stratum there is no closed vacuum P4 axis. Off the conics Q8 is open; a closed vacuum axis would need a
new periodic vacuum P4 orbit and two more closure conditions."
*Proposed note for `4f93b5f8`:* "A periodic orbit of X on the hypersurface (III) exists: the vacuum conic (M277).
Its axis is an open screw-periodic curve."

**Theorem F (rows 2a, 2b).** New as a completeness statement. It contains X152 §4.2's shear compensation (S+, known)
and X165's `t_first`, `t_second` (`bec5ac7b`, `2d1e44ec`). *Proposed fact:* "On the conic stratum (classification.md
(C), $A>1$, $n\ne0$) a nonzero transported pair passes $Q_2=C_{32}=Q_3=0$ only for the second pair at $n=\pm\omega$
or the first pair at $n=\pm2\omega$, never both pairs; explicit families as in `swarm/M277/pairs.md` §2. Under
`b29712d1`'s P4 (pairs with $j_2=0$) this leaves `t_second`, `t_first`, the curve $H_{-1}=F_{-1}=0$ of `x31`
members at $n=-\omega$ with a free second pair, and the surface $\Phi=0$ at $n=2\omega$ with an active first pair."
Grade: accepted in outline (existence ACCEPTED). Evidence: rows 2a, 2b. Files: `swarm/M277/pairs.md`,
`pairs_analyze.txt`, `pair_parts.txt`, `pairs/`.

**Closed members (rows 3, 3b, 4).** New examples. The closed non-planar P4 axes of [`e9ddaa30`] ($G\equiv0$) and
[`bec5ac7b`] (pairs, large $m$) are already in the graph, so the qualitative statement "P4 does not obstruct closed
axes" is old. New: closed **force-free** members with $G\ne0$ on the particular branch; closed **plateau** members
with an active first pair at **small** $m$ ($w=3,4$, F+, which `bec5ac7b` does not reach); certified
**unknottedness**. *Proposed fact (proved):* "Closed embedded P4 axes on conics beyond M23's class (M277): ten
force-free members of `x31` (one with two cells, unknotted), six F+ members on a plateau with active first pair and
$\mathrm{pp}\ne0$ ($w=3,4$; two unknotted), six closed `x31` geometries at $n=-\omega$ ($\mathrm{pp}\ne0$; five
embedded). Boxes in `closed_certified*.json`, `forcefree_certify.txt`." ACCEPTED, files as in result.md rows 4–5.
Relation to `f1667625` (first pair at zero pressure): **not answered**; every F+ member found has $\mathrm{pp}\ne0$.

**Unchanged.** `e34df4c1` (open; the lane's (*) is its periodic version, see Open questions), `1728231a` (not
examined), `b99627ae` (P5 closure; nothing here reaches P5), `fec04cd5` (pairs off conics).

## Open questions

1. **(*) Periodic P4 orbits are conics.** Is every real periodic P4 solution with moving curvature on the particular
   branch a conic, i.e. is the first-order ellipse of constant shape, turning uniformly in a parallel frame? This
   is `e34df4c1` with periodicity added. With it the particular-branch classification with a closed axis is complete.
2. **(R4$^{\rm per}$), vacuum.** Is every real elliptic non-Killing solution of M126's levels $\le4$ whose data are
   periodic modulo the frame rotation the vacuum conic or its reflection? A "yes", with 1c, settles Q8 negatively
   (closed Killing axes are circles, which in the elliptic disk setting need $I_2\ne0$).
3. **The rigid-ellipse stratum.** $K=A+e\cos\phi(l)$, $K\sigma=-e\sin\phi(l)$ with $\phi$ arbitrary (result.md idea
   4). In M126's vacuum picture this is the stratum where the hyperbolic point $\tilde z$ stays on the circle
   $\cosh d=A$ (on a conic $\cosh d=(1+a^2+y^2)/(2y)=A$ exactly). Can a non-uniformly turning ellipse of constant shape
   pass P4?
4. **Constant curvature at P4 with a closed axis**: the Puiseux expansion of $Y-(13KI_2-37n)/(14K)$ at a pole of
   $x$ (X85).
5. **$n=0$** at third order (rows not derived).
6. **F+ at zero pressure.** Does the surface $\Phi=0$ of F+ meet $\mathrm{pp}=0$ in a closed geometry? (Three
   conditions on two parameters, so not expected; it would answer `f1667625` for $\omega=n/2$.)

## What it answers

The brief asked for the complete classification of third-order solutions with a closed axis, or a theorem on a
stated part. Delivered:
- a complete theorem on the **conic stratum**, on every branch, for the literal and plateau conventions (radial:
  CLAIM);
- $G\equiv0$ (quoted) and $\eta=0$ (proved);
- the vacuum slice of the conic stratum: one real orbit, not closed;
- a stratified list with machine-checkable entries for M278.

**Not delivered: completeness off the conics**, which is (*). The lane found no shortcut from periodicity; its
search from random starts returned no result. The answer to "how much third-order QS exists with a closed axis" is,
on present knowledge: a great deal (closed, embedded, knotted and unknotted members in five families, all of them
conics). In vacuum none is known, and the conics give none.

Premise check. The brief's notion is right for the project. One point it left implicit the lane had to settle: with
transported pairs, `b29712d1`'s P4 is the plateau convention, so "literal P4 with shear" extends the graph's notion.
The lane made the conventions explicit, which is the correct response to M278's pitfall. For Q8 the brief's
"a complete classification settles Q8 as a special case" was optimistic: Q8 sits in (*) and in the constant-curvature case, the two strata the lane could not close.

What follows for the equilibrium problem: nothing for fillings (`QS.PressureRigidity` settles those). For the
near-axis hierarchy: third order admits closed axes in abundance; in vacuum the only known non-Killing periodic
solutions (P*, the vacuum conic) are rigid and do not close.

## Tools and techniques

- **The M126 ↔ disk dictionary** (row 1a): $a=\sigma$, $\omega_0=-n$, $h_F=-n^2$, $\tilde Q=-(p+iY)/2$ in vacuum,
  found by testing (L2) on series. Together with `review/m126_conic.py` this lets any vacuum candidate in the disk
  variables be tested in M126's hierarchy in seconds, without the 9-dimensional field X. Worth keeping: it is the
  check that separated "P4 in vacuum" from "levels $\le4$" for a non-helical orbit.
- **`p4lib.py`**: P4 for arbitrary axis data as two affine solves. It is the natural engine for a search off the conics.
- **Prop. G**: on any orbit a transported pair is an explicit function of the particular rows' defects. Not yet
  exploited off the conics; it reduces `fec04cd5` to conditions on the particular rows.
- **Certificate pipeline beyond X31's range**: the general tail bound, the thin-curve perturbation bound for
  embedding, and the closed-braid test for unknottedness. All three are correct and reusable, for example for M278's
  fourth-order closed members and for `b99627ae`.
- **Lemma 1's reading**: $(p,Y)$ is the on-axis strain; conics are relative equilibria. It gives the right
  coordinates for (*) and for the rigid-ellipse stratum.

## Important

1. **`85a384b9` (R4$^{\rm hel}$) is answered negatively** by the vacuum conic, now checked in M126's own hierarchy
   (row 1a). The graph should mark it refuted and update the notes of `4b1dee36` (Q8) and `4f93b5f8` (texts above).
   Q8 itself stays open.
2. The census remark in classification.md §4 needs the correction of Errors 1. The conclusion is unchanged.
3. For M278's referee (who reviews the lane that used `components.json`): every entry states its convention. Entries
   7a (with $j_2\ne0$), 7b (with $j_2\ne0$) and 7c are **outside `b29712d1`'s P4**, which admits pairs only with
   $j_2=0$. The six S− closed geometries are closed `x31` members at $n=-\omega$ (Errors 5). I found no error in the
   orbit formulas or the constants of any entry I tested (families.py PASS; pairs_analyze reran identical).

## Next steps

1. **Graph merge** of the texts above (no computation).
2. **The rigid-ellipse stratum** (one lane, workstation): $\phi(l)$ arbitrary, one unknown function, three rows. Use
   `p4lib.py` in the generic form and M126's hierarchy in vacuum. A finite problem that tests (*) on the first stratum
   beyond conics.
3. **(R4$^{\rm per}$) by shooting in M126's chart** (one lane, workstation): periodic orbits of the reduced vacuum
   level-$\le4$ problem with symmetric constants. Shoot from a symmetry point on Fix (three coordinates
   $\gamma,\beta,\rho$ plus five constants) to the next symmetry point, with all $X^j\Xi_4=0$ imposed through the
   constants. The vacuum conic is a known solution and a control. M126's `level4.py` with my dictionary gives the
   residuals.
4. **Decide the radial convention** with M278 (as result.md idea 2): a machine check of the degree-3 and degree-4
   radial equations with pairs and shear.
5. Low priority: certify the remaining 26 force-free members and `t_first`'s closures (minutes each with the lane's
   scripts).
