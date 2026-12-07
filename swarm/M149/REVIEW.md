Last updated 2026-12-07 by the referee of M149 (Claude Opus 5.5, cores 0-3, 14-15)

# M149 review: periodic solutions of the level-5 near-axis system (S2-9)

Scope: `swarm/M149/lane/` as collected in 740e7af (`result.md`, `NOTES.md`, `check_identities.py`, `work/`), the
rows `swarm/M149/attach/rows/`, `BRIEF.md`, `BRIEF_NOTES.md`, `statements/N_periodic.md` and its dictionary. Read in
full: `result.md` (747 lines), `check_identities.py`, `work/q0/lin3.sing`, `lin6.sing`, `lin8.sing`, `lin10.sing`.
Sources compared: X73 `fibers.md` (compatibility lemma), M145 `hierarchy.md` §5 and `REVIEW.md`, graph facts
d5aef20e, c0286807, 07a01a20, fca6d7dc, b353ee87, db986b4a, 4e61c220, fa5003f0, c1e7083a, 8af2d63b, 4b1dee36,
2f15dd88, 38754102.

**Headline.** (P) is not proved, and the lane says so plainly. What it proves is correct: explicit exact identities
that reduce the ten rows to the four genuine ones (a second, independent derivation of M145's genuine-row corollary,
not new in content), and two local rigidity statements near constant solutions with $q\ne0$ that use periodicity as
boundedness (new, proofs correct, conditional on algebraic tests). Its most interesting finding is also correct and
new: at six explicit real quadrupole-free helices with $h_F<0$ the linearisation of the **full** system (S) has a
real periodic mode, so (P) has no proof at first order around constant solutions. I re-derived that finding with my
own code (all ten rows, 50 digits), reproduced the exact elimination and msolve, and checked the three helices A, B, C
with $q\ne0$ and the hypotheses of Proposition 10 there with an independent chart computation. I also confirmed at
40 digits, with an exact harmonic expansion, that the second-order equations are inconsistent at the six helices
(the lane had this in floating point with sampling). None of this bears on a graph fact's grade; nothing in the graph
is contradicted.

## Reruns and own checks

All runs through `swarm/sw run M149` with `SW_CORES=0-3,14-15` (Singular and msolve under `taskset -c 0-3,14-15`),
memory under 0.4 GB. My files are in `review/`.

| What | Command | Time | Result |
|---|---|---|---|
| Lane's exact checks, on a copy | `check_identities.py` (via `runin.py`, a chdir wrapper) | 4 s | all passed, (I1)-(I10), (A1)-(A2′) (`review/check_identities_rerun.txt`) |
| Theorem 1 in a second engine | `python -m qslib.singular run review/thm1_singular.sing` (own script, field and rows read directly) | 1.5 s | all four residuals 0; two controls nonzero; $Dt,Dc,Dd,Da$ as stated (`review/thm1_singular.txt`) |
| Prop. 9, own derivation | `review/p9_linear.py` (own parser of `rows_q.txt`, sympy; own linearisation; Gauss-Newton at 50 digits on all nine 2x2 minors, 18 real equations, 5 unknowns) | 46 s | base relations equal to the lane's; all ten rows vanish identically on the base family; six points converge, residuals $10^{-47}$-$10^{-50}$ (`review/p9_linear.txt`, `p9_points.txt`) |
| Lane's elimination chain | `Singular -q < work/q0/lin3.sing`, `lin6`, `lin10`, `lin8` on a copy | < 1 s each | reproduces; `lin8.ms` byte-identical |
| Two relations behind lin6 | `review/lin6_parity_check.sing` | < 1 s | $\mu e_2=-e_1(-\nu)$, odd part of $e_0$ $=\frac{\mu^2}4\nu e_4$ (`review/lin6_parity_check.txt`) |
| msolve | `msolve -f work/q0/lin8.ms -p 96 -t 2`, `-P 1`; `review/count_real.py` | 0.7 s | dimension 0, degree 114; output identical to `lin8.real`; 14 real roots, 6 with $\mu,N>0$ = the table (`review/msolve_lin8_rerun.txt`); `qslib.msolve lint`: one layout warning (blank line), no error |
| A, B, C and Prop. 10, own chart code | `review/p10_chart.py` (own parser of `rows_chart.txt`/`field.txt`, own gradients and Hessians, numpy) | 8 min | see verdict 7 (`review/p10_chart.txt`) |
| Second order at the six helices, own | `review/p9_order2.py` (exact harmonics, 40 digits) | 200 s | inconsistent at all six (verdict 9; `review/p9_order2.txt`) |

Not rerun: `branch3.py` (the twelve continuation curves), `scan_branch.py`, `order2b.py`, `eps_test.py`,
`check_modes.py`, `hopf*.py`, `linstage*.py`, `lindet.py`, `count_test.py`, `lyap.py`. They support numerical
observations, graded CLAIM below.

## Verdicts

Notation as in `result.md`: chart $P=(t,c,d,a,u,v,\eta)$, rows $R_0..R_7$, field $D$, $b=a+\delta t$.

**1. Theorem 1, the identities (A1), (A1′), (A2), (A2′).** In the Laurent ring of the chart, all fourteen constants
symbolic, no guard: $R_4-\frac4tR_3-tcR_1+\mu R_0=0$; $R_6-4tR_7+dR_2+\bar\mu t^{-2}R_0=0$;
$DR_1+(a+4c)R_1+4tcR_2+\frac{24}{t^2}R_3-4R_5-\nu R_0=0$; and the $\iota$-image of the last, with the multipliers of
`result.md` l. 45-50. **ACCEPTED (exact).** Evidence: the lane's Fraction check (rerun) and my Singular check, which
writes the identities from `result.md`, not from the lane's code. Scope: identities between the polynomials of M146's
chart files (byte copies in `attach/rows/`). Their link to the PDE: chart = X88's reduction of X73's export
(X88 verdict 7, exact), and the export has two symbolic derivations since M145's review (c0286807 ACCEPTED (exact)
proposed there). Nothing missing.

**2. Theorem 2 and Corollary 3** ((S) $\iff$ (S′): item 1, C3, W11, $R_0$, $R_1$, $R_2$, $R_5$, on any interval,
$q\not\equiv0$, any constants; (P) $\iff$ (P′)). **ACCEPTED** (proof read: on $\{q\ne0\}$ the chart applies, $r_1'=DR_1$
along the orbit, (A2), (A2′) give $r_3=r_7=0$, (A1), (A1′) give $r_4=r_6=0$, analyticity). **Not new in content:** it
is M145's genuine-row theorem (H′) and its corollary for the eight rows of (T) (`swarm/M145/hierarchy.md` §5,
ACCEPTED in `swarm/M145/REVIEW.md`, proposed as a new fact, not yet merged), whose relations (16) at $m=3$ are the
jet-ring form of (A1), (A2); and, pointwise, X73's compatibility lemma [d5aef20e]. The lane could not know either
(the brief gives (K5) without its proof and does not mention M145). Value: a second derivation, on another file set
(M146's chart instead of the jet ring), with explicit polynomial multipliers. Remarks 1-3 (`result.md` l. 115-120)
follow from Theorem 1: ACCEPTED. Remark 4 is X73's/M145's proof in heuristic form. The count "14 − 4k"
(l. 131-142): heuristic, with a floating-point support (`count_test.py`, not rerun).

**3. Proposition 1b** (the level-5 constants enter $R_1,R_2$ as $m(\ell_a,\ell_a,\ell_b)$, $m(\ell_a,\ell_b,\ell_b)$,
and $R_3,R_4,R_5$ through $h^{(4)}$ with $h_{FFFG}=3h_Fm_{FFG}$, ...; (I2), (I7)-(I9)). **ACCEPTED (exact)** for the
displayed formulas (rerun). The $W$ part is X73's Lemma 1 (`fibers.md`); the $H$ part and (I9) are new explicit
forms of the same mechanism ($h_G=G\lambda_F+h\lambda_G$). The interpretation (null frame, $\mathcal V$) is hand
work, accepted in outline. Incidental.

**4. Propositions 4, 5, 6, 6b, 7** (reformulations). All **ACCEPTED** (I checked the proofs by hand: the operator
identity of Prop. 5, the Cauchy-Schwarz argument of Prop. 6, the curvature formula $k|\zeta|=(\arg\zeta)'+\operatorname{Re}z'/\operatorname{Im}z$
and $\beta'(s_0)=2\omega t$ of Prop. 6b, and the comparison argument of 6b (iv); (I1), (I5), (I6) exact, rerun). None
is new: Prop. 5 is (S4.1) [4e61c220] with its pointwise form (M147's Riccati identity); Prop. 6b (iv) is X63's
level-2 sign criterion [db986b4a] (X63 even gives $|k_g|\ge\coth d_{\max}>1$ at the farthest point); Prop. 7 is the
brief's first test 3. New, and exact: 6b (iii), C3 as a second-order equation for $|q|^2$ in which the curvature
$\operatorname{Im}(\bar q_0q_1)$ of the developed curve enters linearly (I6). Incidental.

**5. Proposition 8** (no non-constant real solution bounded on $\mathbb R$ within $\varepsilon$ of a real helix $P^*$
with $q\ne0$, if no eigenvector of $J=dD(P^*)$ with eigenvalue $i\nu$, $\nu\ge0$, lies in $\ker dR_{0,1,2,5}$).
**ACCEPTED** (proof read line by line: the normalised sequence, Arzelà-Ascoli, bounded solutions of $w'=Jw$, the
independence of exponentials; "Re" is the real part for the real structure $\iota$, which works because $J$ and the
$dR_i$ are complex-linear and $\iota$-compatible). Scope: fixed real constants, any sign of $h_F$, periodicity used only
as boundedness. Remark (c) (rows 3, 4, 6, 7 add nothing) follows from (A1)-(A2′): ACCEPTED. This is the
bounded-solution analogue of the observability argument of M23 Lemma 4 [b353ee87] and M126 Theorem 5 [07a01a20]: it
needs the Hautus condition only at centre eigenvalues, the hyperbolic ones being excluded by boundedness. New.

**6. Proposition 9** (quadrupole-free helices). Statement: $\omega=1$, reversible constants; $(t,q)=(\mu,0)$ solves
(S) iff $h_F=-\mu^2$ and the five relations of l. 275-279; the linearised (S) has a real mode of frequency $\nu$
($\nu\ne0$, $\nu^2\ne4\mu^2$) iff $F_1=\dots=F_5=0$; six real solutions with $\mu,\nu>0$ (table l. 302-309,
$h_F\in[-2.39,-0.0084]$). **ACCEPTED** for the existence of the six helices and their periodic modes. Evidence:
(i) base relations: my sympy derivation gives the lane's five formulas exactly, and **all ten** rows then vanish
identically in $(\mu,\omega_F,\ell_{GG},m_{FGG})$ (the lane claims this for $R_2,R_3,R_4,R_6,R_7$ only in floating
point at six points); (ii) the reduction to $F_1..F_5$ (exact, Singular; reproduced) covers item 1, C3, W11, $R_0$,
$R_1$, $R_2$, $R_5$; (iii) msolve isolates the 14 real roots (reproduced, identical output); (iv) my own linear forms of
all ten rows vanish at the six points on the mode to $10^{-47}$ (50 digits, overdetermined Gauss-Newton). So the
statement is exact for the rows of (S′), and numerical to $10^{-47}$ for $R_3,R_4,R_6,R_7$ (an exact version: reduce
the minors of these four rows modulo $F_1..F_5$, seconds; (A1)-(A2′) do not transfer to $q=0$, their q-form versions
hold only after multiplication by powers of $q_0\bar q_0$). The lane's
own checks for two steps are wrong as printed (Errors 1), the steps are right. The C3 kernel is real
($c_Q,c_{\bar Q}$ both imaginary at all six points), so $(Q,\bar Q')$ real and the mode is invariant under the
reversal after a quarter-period shift, as stated. New.

**7. The curves of helices with $q=iq_I\ne0$ on which the linear test of Prop. 8 fails; the points A, B, C.**
Numerical. My chart check (`review/p10_chart.py`), independent of the lane's code (own parser of the chart files, own
analytic gradients and Hessians, own solve of $h_{FF},\ell_{FF},h_{FFF},h_{FFFF},m_{FFF}$ from $D_u=D_e=R_0=R_1=R_5=0$,
own Gauss-Newton in $(t,\omega_F,\ell_{GG},m_{FGG},\nu)$ and the eigenvector): at A, B, C the refined parameters agree
with the table to 10-12 digits, the solved constants are real and agree to the printed digits, all seven $D_i$ and all
eight rows vanish at $P^*$ (relative $10^{-16}$), the spectra are as in the table, and on the $i\nu$ eigenvector
$|dR_iv|/\sum_j|v_j\partial_jR_i|\le10^{-11}$ for $i=0..7$. Grade: **numerical (double precision, to about
$10^{-12}$), reproduced at A, B, C**; CLAIM for the twelve curves and the 103-point scan (not rerun). Note: in the
reversible class this is a square problem (5 real conditions on 5 unknowns at fixed $q_I$), so a Krawczyk test would
certify A, B, C cheaply.

**8. Proposition 10** (second-order version of Prop. 8, hypotheses (H1), (H2); and the sufficient condition for
(H2) through $Y=(2i\nu-J)^{-1}\frac14D''(v,v)$). **ACCEPTED** (proof read line by line; steps 1-4 are correct: the
hyperbolic part by variation of constants from $\mp\infty$, the other centre part by injectivity of $\Phi$ on the
finite-dimensional $E'$, the $K$ part by the slow phase $\zeta_n$, the limit $y$ with linear growth, which (H2) excludes
since it asks for no bound; the sufficient condition: exponents of the homogeneous solutions, polynomial in $s$ at the
eigenvalue 0, differ from $2i\nu$; remark (d) on the factor $-t$ is right). Application at A, B, C: **numerical,
reproduced**: my values of the four second-harmonic quantities are $0.911, 1.000, 0.456, 1.000$ (A),
$0.504, 0.742, 0.268, 0.427$ (B), $0.096, 0.311, 0.881, 0.165$ (C), the lane's to the printed digits; the other
centre eigenvectors have margins $0.26$-$1$; gaps $0.58, 1.42, 0.70$; distance of $2i\nu$ from the spectrum
$0.98, 2.87, 0.65$. New.

A remark the lane does not make, which makes the application robust: at a real helix close to A (any constants
nearby, reversible or not) either the linear test holds (Prop. 8) or it fails, and then only at the eigenvalue near
$i\nu$ (the margins of the other centre eigenvectors are open conditions), which is then simple with (H2) by the
second-harmonic margin. So, once the margins are certified, no non-constant bounded solution stays close to **any**
real helix in a neighbourhood of A (of B, of C) in the space of helices and constants, whether or not the test fails
exactly there. Certification of A, B, C as exact points is not even needed for that.

**9. Second order at the six quadrupole-free helices** (`result.md` §4, l. 516-532: "the second-order equations
are inconsistent", floating point, sampled). My check (`review/p9_order2.py`): the $\varepsilon^2$ coefficients of
item 1 and the ten rows computed exactly in harmonics (gradient and Hessian of each row at the helix from my own
truncation of `rows_q.txt`, series arithmetic for $t^{-1},a,\sigma,q_j,\bar q_j$), 40 digits, 9 real unknowns,
harmonics $0,\pm2$. At all six helices the mode solves the first-order equations to $10^{-35}$, the
$\varepsilon^2$ first harmonic vanishes, the $66\times9$ second-order matrix has full rank (smallest singular value
$1.8\cdot10^{-4}$ to $1.27$, at 40 digits), and $\min_x|\mathcal Q+\mathcal Lx|/|\mathcal Q|=0.28,\ 0.89,\ 0.98,\ 0.83,\
0.49,\ 0.63$ for helices 1-6 (each complex equation normalised by its largest entry; the lane's normalisation differs,
its values 0.095-0.82); harmonic 0 alone: $0.47,\ 0.85,\ 0.99,\ 1.00,\ 0.43,\ 0.95$; harmonics $\pm2$ alone: $0.10,\ 0.93,\
0.79,\ 0.74,\ 0.56,\ 0.39$. 200 s, of which 195 s for the Hessians. Grade: numerical (40 digits), reproduced
independently (exact harmonics instead of the lane's sampling); it shows that no formal branch
$(\mu,0)+\varepsilon w_1+O(\varepsilon^2)$ of periodic solutions leaves these helices along the mode. It does not
exclude periodic solutions near them (the lane says so, l. 595-600).

**10. Lemma 9a** (reversal: $(t(-s),-\bar q(-s))$ solves (S) for the constants with $\omega_G,\ell_{FG},m_{FFG},m_{GGG}$
negated). **ACCEPTED** (exact grading (I10) rerun; the argument checked: $\Theta$ is induced by
$s\to-s$, $q,\bar q\to-q,-\bar q$, $\delta\to-\delta$, and complex conjugation exchanges $q,\bar q$ and $\delta\to-\delta$).
Known in substance: M128's involution [fa5003f0] (levels $\le4$, symmetric constants) and M140's parities at level 5
[c1e7083a]; the q-form statement with the G-odd constants negated is a convenient form. On the chart its fixed set
is $\{q_R=x=u_R=\eta=0\}$, of dimension 3 in the real 7-dimensional phase space (my computation). At a symmetric
helix the spectrum is symmetric under $\lambda\to-\lambda$ in odd dimension, so 0 is an eigenvalue, and with a fixed
set of dimension 3 (not 4) the reversible Lyapunov centre theorem does not apply in its usual form; this fits the
drift seen in idea 15.

**11. Numerical observations of §4 and §7 idea 15** (helices with $h_F<0$ and a centre pair at level 4 with
$d\Xi_4v=0$; the level-5 rows obstruct there; random search for failures of the test at generic constants: none; the
conditioning of the level-5 matrix; no periodic orbit of $D$ alone near A, defect $\approx0.005\varepsilon^2$).
**CLAIM** (numerical, not rerun). They are stated with their limits.

## Errors and overstatements

1. `work/q0/lin6.sing` (cited in `result.md` l. 294-297 as the exact proof that $R_0$ and $R_2$ add no equation):
   its printed check `e2 + e1(-nu)` is a nonzero polynomial (size 122), and its check of the odd part of $e_0$ prints
   a nonzero polynomial too; the script also contains a Singular error (`content` undefined, line 38), and the lane ran
   Singular directly, not through the fail-closed runner (`rules/COMMON.md`). The relations themselves hold:
   $\mu\,e_2=-e_1(-\nu)$ and $\operatorname{odd}_\nu e_0=\frac{\mu^2}4\,\nu\,e_4$ exactly (`review/lin6_parity_check.txt`), which is
   what the text says ("its part odd in $\nu$ is a multiple of the W11 equation"; "R2: the same two"). Correct
   statement: as in `result.md`, with the evidence `review/lin6_parity_check.txt`.
2. `result.md` l. 274: "the other four rows then vanish as well at the six points below, in floating point". They
   vanish identically on the whole base family once the five relations hold (exact, `review/p9_linear.txt`).
3. `result.md` §1-§2 present Theorem 2 as the lane's reduction; it is M145's corollary (and X73's lemma pointwise).
   §3 Prop. 6b (iv) is X63's criterion [db986b4a] (the lane suspects it, l. 223). Not errors of mathematics; the
   graph merge should cite the earlier sources.
4. Evidence not in git (git ignores `*.log`, `*.out`, `*.pkl`): `work/q0/lin3.out`, `lin6.out`, `lin9.out`
   (regenerable in seconds by the `.sing` scripts; I did), `work/q0/branch3_*.log`, `scan_branch.log`,
   `lyap_A*.log`, `work/linstage_31.log`, `linstage2_41.log`, `v0_run2.log`, `linper_*.log`, `lincont_5.log`,
   `lin8.log`, `lin8r.log` (236 kB in all). The claims that rest only on them are CLAIM-level numerics (verdicts 7, 11);
   if they are to stay cited, copy them as `.txt`.

## Relation to the graph

- **Theorem 1 / Theorem 2** → cross-check of M145's proposed fact "Genuine rows of the near-axis hierarchy, levels
  3-5 (M145 Theorem (H′))" and of X73's compatibility lemma [d5aef20e]. Proposed note for the M145 fact when it is
  merged: *"Second derivation on M146's chart files (M149 Theorem 1): exact identities
  $R_4-\frac4tR_3-tcR_1+(cu-2cd-\frac16\delta\omega_G)R_0=0$ and
  $DR_1+(a+4c)R_1+4tcR_2+\frac{24}{t^2}R_3-4R_5-\frac1t(10cu-2dv-16cd-2\delta\omega_G)R_0=0$ in the Laurent ring of the
  chart, all constants symbolic, with their $\iota$-images; hence on any solution arc with $q\not\equiv0$ the ten rows
  are equivalent to item 1, C3, W11, $R_0,R_1,R_2,R_5$. ACCEPTED (exact; lane's Fraction check and the referee's
  Singular check). Files: `swarm/M149/lane/check_identities.py`, `swarm/M149/review/thm1_singular.txt`. Verdicts:
  swarm/M149/REVIEW.md#Verdicts (1, 2)."* Also a note for [a282cf5c]'s existing M145 note: none needed.
- **Proposition 9** → **new fact (proposed)**, topic "(N): the near-axis hierarchy at W != 0", or (R5):
  > **The linearised level-5 system is not rigid at six real quadrupole-free helices with h_F < 0 (M149 Prop. 9)**
  > [proved]. For real constants with $\omega=1$ ($\delta=-2i$) and $\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$, the
  > constant pair $t=\mu>0$, $q=0$ solves the system (S) of `statements/N_periodic.md` (item 1 and all ten rows) iff
  > $h_F=-\mu^2$, $h_{FF}=-(1+\omega_F)\mu^2$, $\ell_{FF}=-(\omega_F^2+\ell_{GG}\mu^2-\mu^3/2-6\omega_F+12)$,
  > $h_{FFF}=2\ell_{GG}\mu^4-\mu^5/2+(3\omega_F^2-31\omega_F+66)\mu^2$, $m_{FFF}$ and $h_{FFFF}$ as in M149
  > `result.md` Prop. 9 ($\mu,\omega_F,\ell_{GG},m_{FGG}$ free). At such a helix the linearisation of (S) has a real
  > solution $\delta q=Qe^{i\nu s}+\overline{\bar Q'e^{i\nu s}}$, $\delta t=2\operatorname{Re}(Te^{i\nu s})$ with $\nu>0$,
  > $\nu^2\ne4\mu^2$, iff five real polynomial equations in $(\nu^2,\mu,\omega_F,\ell_{GG},m_{FGG})$ hold
  > (zero-dimensional, degree 114, 14 real solutions); six have $\mu,\nu>0$, e.g. $\mu=1.545875085$,
  > $\nu=3.532767289$, $\omega_F=4.256734668$, $\ell_{GG}=0.082648980$, $m_{FGG}=-23.570410672$, $h_F=-2.38973$. So
  > real periodic solutions of (S) with $h_F<0$ cannot be excluded at first order around constant solutions. The
  > second-order equations are inconsistent at all six (numerical, 40 digits): no formal branch leaves them.
  > - [exact | ACCEPTED] Base relations and the reduction to five equations exact (Singular, lane; base relations and
  >   the vanishing of all ten rows re-derived by the referee in sympy); real roots isolated by msolve (reproduced);
  >   all ten linearised rows vanish on the six modes to 1e-47 in the referee's independent derivation (the four rows
  >   $R_3,R_4,R_6,R_7$: numerical to 1e-47 only). Second order: numerical (40 digits, referee; lane in floating
  >   point). Files: `swarm/M149/lane/work/q0/lin*.sing`, `lin8.ms`, `lin8.real`, `swarm/M149/review/p9_linear.py`,
  >   `p9_linear.txt`, `msolve_lin8_rerun.txt`, `p9_order2.txt`. Verdicts: swarm/M149/REVIEW.md#Verdicts (6, 9).
  > - Notes: consistent with [07a01a20] (the Q = 0 jets are degenerate) and [b353ee87]; the helices lie on curves of
  >   reversible helices with $q=iq_I\ne0$ on which the same failure persists (numerical, M149 Prop. 9; three points
  >   reproduced in the chart by the referee).
- **Propositions 8 and 10** → **new fact (proposed)**, same topic:
  > **Bounded solutions near a helix with q != 0: a first- and a second-order test (M149 Props. 8, 10)** [proved].
  > Fix real constants and a real constant solution $P^*$ of (S) with $q\ne0$ (chart of `statements/N_periodic.md`),
  > $J=dD(P^*)$. (i) If no eigenvector of $J$ with eigenvalue in $i\mathbb R_{\ge0}$ lies in
  > $\ker dR_0\cap\ker dR_1\cap\ker dR_2\cap\ker dR_5$, every real solution of (S) on $\mathbb R$ that stays within some
  > $\varepsilon$ of $P^*$ (in particular every periodic one) is $P^*$. (ii) The same if exactly one simple pair
  > $\pm i\nu$ fails (i), no other centre eigenvector does, and the second-order equations along the mode have no
  > solution (sufficient: $2i\nu\notin\operatorname{spec}J$ and $dR_iY+\frac14R_i''(v,v)\ne0$ for some
  > $i\in\{0,1,2,5\}$, $Y=(2i\nu-J)^{-1}\frac14D''(v,v)$).
  > - [proved | ACCEPTED] Proofs read line by line (M149 REVIEW verdicts 5, 8). Application of (ii) at three
  >   reversible helices with $h_F<0$ at which (i) fails (A, B, C of M149 Prop. 9): numerical, reproduced by the
  >   referee in the chart; with the margins, (i) or (ii) holds on a neighbourhood of each. Files:
  >   `swarm/M149/lane/result.md` §3, `swarm/M149/review/p10_chart.txt`.
  > - Notes: the bounded-solution analogue of the observability arguments of [b353ee87] and [07a01a20]; uses
  >   periodicity only as boundedness, not $h_F<0$.
- **Lemma 9a** → note on [c1e7083a] or [fa5003f0]: "q-form form of the reversal for all constants (G-odd
  constants negated), exact grading (M149 Lemma 9a, check (I10))". Optional.
- **Prop. 6b** → nothing (X63's [db986b4a]); optionally a note on [db986b4a]: "re-derived independently (M149 Prop.
  6b); C3 is a second-order equation for $|q|^2$ in which the developed curve's curvature enters linearly (exact,
  M149 (I6))".
- **§4, idea 15** → optional note on Q8 [4b1dee36]: "real helices with $h_F<0$ at which the linearisation of levels
  $\le4$ (field $D$ with $\Xi_4$) has a centre pair with $d\Xi_4v=0$ exist (M149 §4, numerical CLAIM); whether the
  level-$\le4$ flow has periodic orbits near them is open; near the elliptic reversible helix A shooting finds none
  (numerical CLAIM)."
- **Contradictions:** none. (P) itself is not in the graph; [2f15dd88] and [38754102] unchanged.

## Open questions

1. **The quadrupole-free helices of Prop. 9.** For the constants of one of the six rows of the table (e.g. no. 6),
   does (S) have a non-constant real periodic solution close to $(t,q)=(\mu,0)$? Known: the linearisation has the
   mode; the second-order equations are inconsistent (verdict 9). Missing: an argument that turns "no formal branch"
   into "no solution" at a point where the system is singular ($q=0$; the chart coordinates of a small solution are
   not small).
2. **The helix family.** Is there a real helix with $q\ne0$, $h_F<0$ at which both tests of Props. 8 and 10 fail
   (several modes, a double eigenvalue $i\nu$, $\nu=0$ modes, or a vanishing second-harmonic quantity)? In the
   reversible class the failures of the first test form curves (numerical); the 23 points of the scan with small
   margins lie near $\nu\to0$ and eigenvalue crossings.
3. **Level 4 near elliptic reversible helices.** Does the flow $D$ alone (item 1, C3, W11) have non-constant periodic
   orbits near the helix A, where all eigenvalues of $dD$ are imaginary? The zero eigenvalue is forced by the reversal
   in odd dimension and the reversal fixes a 3-dimensional set in 7 dimensions, so the reversible Lyapunov centre
   theorem does not apply in its usual form; the lane's shooting sees a second-order drift.

## What it answers

- **The question.** The brief asked for a proof of (P) that uses the periodicity. There is none here. What the lane
  proves with periodicity is local (Props. 8, 10: no bounded solution near a constant solution, under algebraic
  tests). Prop. 9 shows that such local statements cannot be uniform at first order. Nothing here approaches the
  global statement: the only global uses of periodicity are integral identities that hold on item 1 alone (Props. 5,
  6, 6b), as was known (X63, M126, X67).
- **Premise and dictionary.** The statement is right and true; the dictionary's two implications ((P) ⇒ (N) through
  $\tau=0$ and the Riccati identity; (R5) real at $h_F\ne0$ ⇒ (P), with [8af2d63b] at $q\equiv0$) are correct, and
  the q-form is the right choice at zeros of $q$. The question is a second proof of a proved fact; its value was a
  short dynamical proof, and the lane's outcome makes that look unlikely without a new global mechanism. One premise
  problem: the brief gave (K5) without X73's compatibility lemma and did not mention M145 (ACCEPTED the same
  evening), so the lane spent about an hour of its first two re-deriving the genuine-row reduction (`NOTES.md`,
  22:53-00:03). The brief writer's heuristic
  that "(P) has no perturbative content" (`BRIEF_NOTES.md`, first test 1, from three random Killing points) is
  wrong at special helices (Prop. 9, the curves of Prop. 9); harmless, since it was not given to the lane as a fact.
- **What follows if the results hold as stated.** For (N), nothing new: (N) is proved through (T). The local theory
  gives: no non-constant periodic solution of (S) stays close to a helix with $q\ne0$ that passes the tests, in
  particular near A, B, C and an open set of helices around each (numerical margins); open near the six
  quadrupole-free helices and wherever both tests fail.

## Tools and techniques

- **Centre observability for bounded solutions** (Props. 8, 10). Periodicity enters as boundedness, which discards
  the hyperbolic directions, so the algebraic test is needed only at centre eigenvalues; at second order the
  sufficient condition is one linear solve and one Hessian evaluation. Reusable for any constrained ODE with
  first-integral rows near equilibria: Q8-type questions at levels $\le4$ (test with $d\Xi_4$ only), the
  degenerate-axis system near circles, the pressure hierarchies (X85, X87). Certifiable cheaply (interval
  arithmetic on a 7x7 eigenproblem and four rows).
- **Linearisation at $q=0$ in the q-form**, and the exact second-order expansion by harmonics (gradient and Hessian
  of the rows at the helix, series arithmetic for the derived jets): seconds, no sampling; `review/p9_order2.py`.
- **A necessary test for candidate global identities** (my remark, after the lane's ideas 2 and 14): a certificate
  $\sum\lambda_iR_i+Df=w\,|a'|^2$ ($w>0$) evaluated along $P^*+\varepsilon w_1+\varepsilon^2w_2$ at a helix with a periodic
  linear mode $w_1$ gives, averaged over a period, $\langle\lambda(P^*)\cdot(\text{harmonic-0 part of the second-order
  rows})\rangle=w(P^*)\langle|\delta a'|^2\rangle>0$. So a signed identity can exist only if the harmonic-0 part of the
  second-order system is obstructed at every such helix, in a direction with a fixed sign. The six helices of Prop. 9
  and the curves through them are test points for any proposed identity.
- **Explicit genuine-row identities in the chart** (Theorem 1): for eliminations on the chart (M140's loci, X88's
  generators, M145-a "(T) with four rows"), $R_3,R_4,R_6,R_7$ (8700-9400 terms each) can be replaced by $DR_1$, $DR_2$
  through (A2), (A2′) without leaving the chart's Laurent ring.

## Important

Nothing in the graph is shown wrong or incomplete. For the merge: M145's genuine-row fact gets M149 Theorem 1 as a
second derivation; Prop. 9 and Props. 8/10 are new facts (texts above). The lane's `.log`/`.out` evidence is not in
git (Errors 4).

## Next steps

1. **No new lane on (P) as stated** unless it brings a concrete global mechanism. The candidates the lane lists
   (idea 4: a Bochner or Gauss-Bonnet identity for the shear $\pi=\mathcal L_ug$ over a flux tube) are the programme
   of X77/M139/X80 (area condition [d1f7594a], open); that is where such an idea belongs.
2. If the local theory is wanted (as a tool, not for (N)): one short lane (2 h, 2 cores) to (a) certify A, B, C and
   their margins by Krawczyk/interval arithmetic, (b) make Prop. 9 exact for $R_3,R_4,R_6,R_7$ (reduce their minors
   modulo $F_1..F_5$), (c) compute the set $\Sigma_1$ of reversible helices failing the first test exactly (five
   equations in six unknowns with $q_I$; the lane's `branch3.py` matrix written over $\mathbb Q(i)$), and (d) decide
   open question 1 by a blow-up at $q=0$ (polar coordinates $q=re^{i\theta}$ in the co-rotating frame of Prop. 6b).
   Low priority.
3. The level-4 question (open question 3) connects to Q8 [4b1dee36], far from the circle; a centre-manifold
   computation at helix A (normal form to third order, the zero eigenvalue's drift coefficient) would decide the
   local picture there in an afternoon.
