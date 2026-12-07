Last updated 2026-12-07 02:40 by the referee of M146 (Claude Opus 5.5, cores 4-13)

# M146 review: invariant curves and surfaces (S2-1, one argument), independent lane

Scope. Independent lane on `statements/invariant_curves_surfaces.md` with its dictionary. This review covers
`lane/result.md` (737 lines, at 7af7bf5), `lane/NOTES.md`, `lane/proof/` (all scripts), `lane/explore/` (read, the
surveys only skimmed), `BRIEF.md`, `BRIEF_NOTES.md`, `brief/`. The rows the lane used are `swarm/M146/attach/rows/`
(identical to the lane's copy). Context read: the graph facts a282cf5c, 0e11e0c0, c398917b, 58f63063, 1acb4528,
30ee138c, 866bc8b6, bd5c8b3e, 2f15dd88; the R17 proof map (follow-up 1); M148's `REVIEW.md` and `lane/result.md`
Secs. 2, 5, 6, 9. The lane worked 21:57-01:32 (limit 01:57), 2 cores, 2 GB.

All runs through `swarm/sw run M146` on cores 4-13 (`SW_CORES=4-13`), each under 4 GB. Files in `review/`:

| script / command | what it checks | output | time |
|---|---|---|---|
| `rerun_all.py COPY JOB...` (COPY = copies of `lane/proof`, `lane/explore` and the rows as `rows/`: `mkdir -p scratch/M146rr && cp -r swarm/M146/lane/proof swarm/M146/lane/explore scratch/M146rr/ && cp -r swarm/M146/attach/rows scratch/M146rr/rows`; then `SW_CORES=4-13 swarm/sw run M146 swarm/M146/review/rerun_all.py scratch/M146rr <jobs>`) | the lane's scripts of §9 (Singular through the fail-closed `qslib.singular.run`), plus Prop. F with second primes (10007, 30011) and Prop. D modulo a second prime (30011; job `bopen_p2` needs `sed 's/32003/30011/g' COPY/explore/bopen.sing > COPY/explore/bopen_p2.sing` first) | `rerun_all.txt` (one line per job), all outputs in `rerun_outputs.txt` | see `rerun_all.txt`; 45 min in all, 30 of them the order-4 symbolic run |
| `thm1_own.py` | **own re-derivation of Theorem 1, Step 3**: field ($A$, $D\eta$) from the X88 referee's engine `swarm/X88/review/own.py` (own solution of C3, W11 from the raw rows; no M146 file), own sympy algebra, and a five-coefficient hand chain instead of a Gröbner basis | `thm1_own.txt`, `thm1_ideal_1.txt`, `thm1_ideal_2.txt` | 14 s |
| `propC_own.py` | **own check of Lemma 4.1 and Prop. C**: field and all eight rows from `own.py`, own grading code, own solve of the ray equations (sympy) | `propC_own.txt` | 38 s |
| `series_own.py propE SEED` | **own formal-series engine** on the inflection stratum (field and rows from `own.py`, own series algebra in python-flint, exact at rational points): Prop. E at three points per seed, seeds 1, 2 | `series_own_propE.txt` | 50 s per seed |
| `series_own.py slice a 3`, `slice b 3` | the same engine on the two slices of Prop. F: the lane's numerators $N\{q\}_{l}$ ($3\le q\le6$) against own coefficients at three random points per slice | `series_own_slice_a.txt`, `series_own_slice_b.txt` | 60 s each |
| `theta3_irred.py` | $\Theta_3$ irreducible over $\mathbb Q$ (it is linear in $\ell_{FF}$; gcd of the two coefficients) | `theta3_irred.txt` | 2 s |

Rerun result: every job `ok`, no `FAIL`/`NOT`/error line; regenerated files (`Ptop.txt`, `Ftop.txt`,
`inflection_lead.txt`, `inflection_sub.txt`, `inflection_theta.txt` at order 3, `inflection_slice.txt`,
`inflection_slice_b.txt`) are byte-identical to the lane's; outputs equal the lane's git-ignored `*.out`
(`~/Code/lanes/M146/proof/`) up to timings. The order-4 symbolic run (`inflection_sym.sing`, NO = 4, 30 min,
0.8 GB) regenerates `inflection_theta4.txt` byte for byte.

## Verdicts

Notation as in the lane: $F=\mathbb C(S)$, $B$ the position image, $K_B=\mathbb C(B)$, $T=\delta t$, $x=tc$, $y=d/t$,
$\phi=\delta-2y_0$, (E1)-(E7) the seven components of (1).

**1. Theorem 1 (no surface over a position curve)** (`result.md` §3). For every value of the fourteen constants
(δ = 0 and h_F = 0 included) there is no irreducible D-invariant surface $S\subset U$ with $R_0,\dots,R_7\in I(S)$,
$t$ not constant on $S$ and $\dim B=1$; hypothesis 2 ($D\ne0$ on $F$) is not needed. **ACCEPTED.**
- Read line by line. Step 1: $K_B/\mathbb C(t)$ is finite, so $Dc=c'Dt$, $Dd=d'Dt$, and (E2), (E3) make $u,v$ affine in
  $a$ over $K_B$ (3.1); $\eta$ is algebraic by the $\eta^2$-coefficient of $R_0$; so $a$ is transcendental over $K_B$
  (this also gives $Dt\neq0$). Step 2: $a$ is non-constant on each geometric component $\Gamma$ of the covered generic
  fibre (conjugate components), so it has a pole at a point $q$ of $\bar\Gamma\subset X_P$ (K2); since $u,v$ are affine
  in $a$ and $\nu_q(\eta)\ge2\nu_q(a)$ by (F2), the pole order of $a$ is $n$ and $a_0\ne0$ outright (the lane's
  exclusion of $(0:0:0:1:0)$ by the conics is correct but not needed); (K3)(3) then gives
  $(-2tc'/c,-2td'/d)\in\{(Y,0),(0,Y)\}$, i.e. $B=\{d=d_0,\ c=c_0+\kappa/t\}$, $\kappa=(\omega_F-4)/(24d_0)$, or the mirror
  (also for $\omega_F=4$, $\kappa=0$). Step 3: $F=\mathbb C(t,a)$, $u,v,\eta$ are forced by (E2), (E3), (E6) (resp.
  (E5)), and (E5), (E7) (resp. (E6), (E7)) must hold identically. K2 and K3 hold at every position over any field
  containing the constants, so the scope "all constants" is right.
- Evidence: `proof/fam21.sing` rerun ($d_0^4\in I_1$, $c_0^4\in I_2$ with `lift` cofactors, residual 0;
  $d_0^2\delta^2\in I_1$, $c_0^2\delta^2\in I_2$). **Independent re-derivation** (`thm1_own.txt`): with the field of
  the X88 referee's engine and own algebra I get the same denominators ($16d_0t^2(c_0t+\kappa)$,
  $256d_0^2t^3(c_0t+\kappa)$) and 27 coefficients per family, and a hand-readable decision that uses five of them:
  family 1 contains $\kappa(16d_0\kappa+1)$ and $d_0\kappa(208d_0\kappa-5)$ (so $\kappa=0$: else $16d_0\kappa=-1$ and
  $208d_0\kappa=5$, but $208=13\cdot16$), then $c_0d_0^2\delta$ (so $\delta=0$, as $c=c_0\ne0$), then at
  $\kappa=\delta=0$ the coefficients $-16c_0d_0(c_0+d_0)$ and $-64c_0d_0^2(17c_0-3d_0)$, whence $20d_0=0$; family 2 is the
  mirror. So Step 3 needs neither $h_F$, $\omega_G$ nor the $\ell$'s, and no Gröbner basis.
- Nothing missing.

**2. Lemma A and Corollary A1 (finite positions)** (`result.md` §1-§2). At a valuation of $F$, transversal of
order $k$ in the sense (T), with $t,c,d$ units, the velocities $a,u,v,\eta$ are regular; all constants; of the rows only
$R_0$. Hence a curve $S$ with $D\ne0$ on $F$ is finite over its position image $B$, $B$ is closed in $(\mathbb C^\times)^3$,
and every place at infinity of $S$ lies over the boundary of the position torus. **ACCEPTED.** Hand proof checked line
by line ((a): (E1) forces $k\le-n$, then (E4) has orders $\le-2n-1$ against $-2n$; (b): the $\eta^2$ term of $R_0$
dominates; (c): the same with (E2)/(E5) or (E3)/(E6)); Fact 1 (every place of a curve is transversal, $k=\nu(Dz)$) is
standard (characteristic 0); the corollary is "proper and quasi-finite". Inputs (F1), (F2): `structure_check.py`
rerun (exact). Nothing missing.

**3. Remark 2.3 (surfaces: velocity poles over finite positions only on divisors tangent to the flow, over a point, a
curve t = const or the curves of Theorem 1).** Not used by the lane. **Accepted in outline.** The decomposition
$D=z^kD'$ with $D'$ primitive is standard for a divisorial valuation (the valuation ring is a localization of a smooth
surface); the case $n=-k$ uses Fact 2 and (K3) as in Theorem 1. Missing for ACCEPTED: the extension to $F(w)$ when it
ramifies (the orders $k,n$ double; the argument is unchanged but not written).

**4. Lemma 4.1 (the all-large grading)** ($t,c,d,a,u,v$ weight 1, $\eta$ weight 2). $D$ raises the degree by at most
one; its degree-raising part $D_\infty$ and the top parts $(R_\ell)_{\rm top}=\delta^{-\nu_\ell}T^{\nu_\ell}cd\,P_\ell$
contain no constant except through $T=\delta t$; $P_0$ has $\eta^2$-coefficient $-16$. **ACCEPTED** (exact).
`alllarge_top.py` rerun; recomputed from `own.py` with own grading code (`propC_own.txt` (1), (2): all seven field
components and all eight rows, degrees 8, 8, 7, 11, 10, 9, 8, 7, term counts 127 ... 574 as the lane's).

**5. Lemma 4.2 and Proposition C (no transversal valuation of type (H); uses δ ≠ 0 and R_0 only).** No valuation
transversal with multiplier (every place of a curve; every transversal divisor of a surface) has
$\nu(t)=\nu(c)=\nu(d)=-n<0$, $\nu(a),\nu(u),\nu(v)\ge-n$ ($\nu(\eta)\ge-2n$ follows). **ACCEPTED.** Proof read: the
leading point is a ray solution $F(X_0)=\mu\,\mathcal E(X_0)$ of $D_\infty$, $\mu\in\{0,-n\phi_0\}$, and
$P_0(X_0)=0$. `alllarge_fix.sing` rerun (also each single $P_\ell$ gives the unit ideal). **Own solve**
(`propC_own.txt` (3)): $\mu=0$ has no solution with $Tcd\ne0$; at $\mu=1$ the two ray solutions are
$58(c+d)=-59$, $1073T=928d+472$, $116d^2+118d-29=0$ (the lane's equations), and $P_0=-768$ at both.

**6. Proposition D (all valuations of type (H), curves and surfaces together).** The sixteen forms $P_\ell$,
$D_\infty P_\ell$ have no common zero with $Tcd\ne0$. **CLAIM**: unit ideal modulo 32003 (lane, rerun, 161 s) and
modulo 30011 (referee, 153 s; `bopen_p2` in `rerun_outputs.txt`). Not proved over $\mathbb Q$ (the lane's
`alllarge_open.sing` ran out of memory at 1.7 GB). Missing: an exact computation (cluster, or the lane's lemma
"finishing modulo p" with a cheap zero-dimensional subsystem). The lane states this correctly; nothing depends on it.

**7. Proposition E (inflection stratum, orders ≤ 3; δ ≠ 0).** At a place of order $k=0$ of a curve $S$ with
$\nu(t)=\nu(d)=-1$, $\nu(c)=1$, $a,u,v,\eta$ regular (a simple zero of $\bar K$ with $K,Q,\bar Q,g$ regular and nonzero),
the leading values satisfy $\tilde\Lambda(P_0)=0$ and $\Theta_3(P_0)=0$, and through order 3 in $\zeta=1/t$ nothing
else; the power-series solution is unique through order 3 (determinants $5\delta x_0^2y_0^2\phi^4$,
$16x_0^4y_0^4\phi^6$, $324x_0^4y_0^4\phi^6$); $\Theta_3$ is linear in $\ell_{FF}$ with coefficient
$-163840\,\delta(20y_0+\delta)x_0^3y_0^2\phi^2$. **ACCEPTED.**
- Lane: `inflection_lead`, `inflection_sub`, `inflection_sym.sing` (NO = 3), `theta_info` rerun; outputs and the
  regenerated $\Theta_3$ identical to the lane's.
- **Own engine** (`series_own_propE.txt`; field and rows from `own.py`, own series code, exact at rational points; two
  seeds, three points each, the third differing only in $\ell_{FF}$): the overdetermined stage-1 system is consistent
  ($D\eta$ at $\zeta^{-1}$ is a consequence), $v_0$ solved from the $u$-equation at $\zeta^{-1}$ satisfies the lane's
  $\tilde\Lambda=0$; $\rho_{\ell,q}=0$ for $q\le2$ and all rows, $\rho_{7,3}=0$; $\rho_{\ell,3}/\rho_{0,3}$ ($\ell=1..6$)
  independent of the point and of the other constants; $\rho_{0,3}\cdot2^{18}5x_0^3y_0^2\phi^2=\Theta_3(P_0)$ exactly with
  the lane's $\Theta_3$; $\partial\rho_{0,3}/\partial\ell_{FF}=-\delta(20y_0+\delta)/8$, i.e. the lane's coefficient.
- "$\Theta_3$ irreducible" was not checked by the lane's scripts; it is true (`theta3_irred.txt`: gcd of the
  $\ell_{FF}$-coefficient and the rest is 1).

**8. Proposition F (two numeric slices, orders ≤ 6).** For $(\delta,h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},
\ell_{GG})=(3,5,7,2,11,13,17,19)$, $(x_0,y_0)=(2,5)$, or $(2,-3,4,7,-5,1,6,-9)$, $(3,-4)$, and any values of the other
constants, no formal solution through a point of the inflection stratum annihilates the eight rows through order 6.
**ACCEPTED** (exact, scope exactly the two slices).
- The lemma "finishing modulo p" is correct (I checked the proof: $A=\mathbb Z_{(p)}[x]/(G)$ is free on the standard
  monomials because $G$ is monic, $p$-integral and a Gröbner basis over $\mathbb Q$; the determinant of
  multiplication by $g$ is a $p$-adic unit). `inflection_slice_cert3.sing` checks its hypotheses correctly (integer
  primitive forms, leading monomials preserved mod $p$, $(\bar G_2,\bar\mu_2)=(1)$). Rerun for both slices at 32003
  and at a second prime (10007, 30011): all "PROVED". The direct exact Gröbner computation over $\mathbb Q$ for the
  first slice (`inflection_slice_minors3.sing`, no lemma) rerun: unit ideal, 242 s.
- The slice data are right: own engine against the lane's $N\{q\}_l$ at three random points per slice
  (`series_own_slice_*.txt`): constant ratio for every $(\ell,q)$, $3\le q\le6$, and $N\{3\}_7=0$ with
  $\rho_{7,3}=0$. See Errors 2 for what the $N\{q\}_l$ are.

**9. The order-4 data of §6.2a** (order 4 symbolic in all constants; on the slice $(\dots,23,29)$,
$x_0=2,y_0=5$: $(\Theta_3,\rho_{0,4})$ a curve of degree 19, $(\Theta_3,\rho_{0,4},\rho_{2,4})$ 49 points;
$\rho_{\ell,4}\in(\Theta_3,\rho_{0,4})$ for $\ell=1,3,4,5,6$). **ACCEPTED for that slice** (exact; incidental):
`inflection_o4slice.sing` rerun on `inflection_theta4.txt`, which my rerun of `inflection_sym.sing` (NO = 4)
regenerates byte for byte; the slice has the field constants and $(x_0,y_0)$ of slice (a) of Prop. F, whose order-4
data my engine confirms. The dimension table on the slice (7, 5, 2, empty): columns 3, 4
over $\mathbb Q$ (rerun), column 5 modulo 32003 only (rerun), column 6 = Prop. F. The rank table (mod 32003) and the
counts "two-parameter family survives order 4 for generic constants", "excluded at order 5 for generic constants",
"needs order 7 for all constants" are **heuristic** (extrapolations from one prime, random points and one slice).

**10. §6.4 (a zero of t of scaling type).** Leading forms at weights $(-2,1,1,1,1,1,2)$:
$\mathrm{lead}\,R_0=-a^3(2\ell_{FG}+\omega_F\omega_G)$ and $\mathrm{lead}\,R_{3+j}\propto a^4(3m_{FGG}+2\omega_G\ell_{FG}+
3\omega_F\ell_{GG}+\omega_F\omega_G^2)$. **ACCEPTED** (`lead_w.py` rerun). Together they say
$2\ell_{FG}+\omega_F\omega_G=0$ and $m_{FGG}=-\ell_{GG}\omega_F$: exactly the constraints of X73's third pole type
(x unbounded) in [58f63063] — a consistency check between the chart and X73's variables.

**11. §7 (structure behind δh_F ≠ 0).** $Db=h_F-b^2+2\delta td$, the formula for $16cdt\,A$, and
$D((ab-h_F)/t)=-\tfrac2t(c(b^2-h_F)+d(a^2-h_F))$: **ACCEPTED** (exact, `structure_check.py` rerun). The reading in the
variables of (K1) ($G_\pm=g\pm sK$, $\bar G_\pm=\bar g\pm s\bar K$, $s^2=h_F$, solve one $2\times2$ linear system,
$G_+\bar G_--G_-\bar G_+=2s(K\bar g-g\bar K)=2s\delta$): I checked the last identity by hand ($\delta=K\bar g-g\bar K$
from $b-a=\delta t$); the rest is CLAIM (hand, not checked against the source equations). Not used.

**12. §6.3 (tropical surveys of leading systems, modulo 32003).** Exploration, **heuristic**; not used.

## Errors and overstatements

1. `result.md` l. 17-18, 376-377: "$\Theta_3$ ... one irreducible polynomial". No script of the lane checks
   irreducibility. Correct statement: true, by `review/theta3_irred.txt` ($\Theta_3=A\ell_{FF}+B$ with
   $\gcd(A,B)=1$).
2. `result.md` l. 451-458 and §9 (Prop. F) call the polynomials $N\{q\}_l$ of `inflection_slice.txt` "the numerators
   of the $\rho_{\ell,q}$". They are the numerators of the coefficients of $x^py^{q'}\zeta^{N_\ell}R_\ell$, where
   $x^py^{q'}$ (here $(p,q')=(1,1),(2,2),(2,2),(3,2),\dots,(3,2)$, from `inflection_layers.py` with 8 layers) is a
   product of the *series* $x(\zeta),y(\zeta)$; so $N\{q\}_l$ is a constant nonzero multiple of $\rho_{\ell,q}$ plus
   multiples of $\rho_{\ell,q'}$, $q'<q$, with coefficients polynomial in $(a_0,u_0,\eta_0)$ and free of the five
   constants. Correct statement: the ideal of the conditions of orders $3..q$ is the same, so Prop. F and the
   dimension table are unaffected; but $\mathrm{FREE}$ and $\mathrm{REST}$ are sets of generators of that ideal, not
   individual coefficients. (Found because my own coefficients agree with $N\{q\}_l$ only after the same clearing,
   `series_own_slice_*.txt`.) The same holds for the printed $c_\ell$ of Prop. E (the lane says so in l. 381), and at
   order 3 it does not matter since $\rho_{\ell,q}=0$ for $q\le2$.
3. Status paragraph l. 19-20 and §6.2a l. 416-419: "for generic constants a two-parameter family of leading data
   survives order 4" is stated as a fact. It rests on the mod-p rank table and on one exact slice; correct grade:
   heuristic (the slice computation shows survival at order 4 for that slice only).
4. `result.md` §9 cites saved outputs `*.out` (e.g. `inflection_slice_cert3.out`, `inflection_sym3.out`,
   `inflection_slice_minors3.out`, `alllarge_open.out`) that `.gitignore` excludes; they are not in git. The
   referee's rerun outputs are in `review/rerun_outputs.txt`.

No error in a proof was found.

## Relation to the graph

Translated through the dictionary (chart $tcd\ne0$, $\delta=w_0/(2i)$, the eight rows = (T)'s fixed-profile rows).

**R1. Theorem 1 — new.** At $h_F\ne0$ it is a second proof of the part $\dim B=1$ of No invariant surface at
$h_F\ne0$ (X84) [0e11e0c0]; at $h_F=0$ it is **new progress on (T) at $h_F=0$ [30ee138c]**: the surfaces whose
position image is a curve are excluded, so the open surface case there is a surface generically finite over a
position surface. (Also at δ = 0, outside every fact.) Proposed fact:

> **No invariant surface over a position curve (M146) [new]: proved.** Fix any complex values of the fourteen
> constants (w_0 = 0 and h_F = 0 included). On the fixed-w_0 quotient chart t c d != 0 there is no irreducible
> D-invariant surface S with the eight fixed-profile rows in I(S) and t not constant on S whose image B in the
> positions (t, c, d) is a curve (D != 0 on C(S) not assumed). Proof: (E1)-(E3) make u, v affine in a over C(B), so
> the generic fibre is a curve on which a has a pole; that point lies on the velocity boundary of
> [beca9ab9] with a != 0, so its direction is (u/a, v/a) = (Y, 0) or (0, Y), which forces B = {d = d0, c = c0 +
> kappa/t}, kappa = (omega_F - 4)/(24 d0), or the mirror; on that surface (t, a) are coordinates, u, v, eta are
> fixed by the field, and two remaining components of the level-<=4 field, as identities in C(t, a), give kappa = 0,
> then c0 d0^2 delta = 0, so delta = 0, then c0 d0 (c0 + d0) = 0 and c0 d0^2 (17 c0 - 3 d0) = 0, i.e. c0 d0 = 0,
> off the chart.
> Rows used: R_0's eta^2-coefficient and the velocity boundary. [exact | ACCEPTED] Evidence: `swarm/M146/lane/result.md`
> Sec. 3, `swarm/M146/lane/proof/fam21.sing` (d0^4, c0^4 in the coefficient ideals, lift cofactors); the referee's
> independent re-derivation from the X88 referee's field engine with a five-coefficient chain
> (`swarm/M146/review/thm1_own.py`, `thm1_own.txt`). Uses: The velocity boundary of the fixed-profile level-5 rows
> (X88) [beca9ab9]; dim S <= 3 ... (X88) [bd5c8b3e] (the scheme X_P, K2). Verdicts: swarm/M146/REVIEW.md#Verdicts.

Notes to add: on [30ee138c] "Surfaces with t not constant whose position image is a curve are excluded at every
profile, h_F = 0 included (M146 Theorem 1; t constant is the branch of [90f798f4]); the surface case left at h_F = 0
is S generically finite over a position surface." On
[0e11e0c0] "Second proof of the case dim B = 1 (M146 Theorem 1), uniform in the constants."

**R2. Lemma A / Corollary A1 — new as a stated lemma** (elementary; the pole analyses of [58f63063] start at
places over zero or infinite curvature and do not state it). Proposed fact:

> **Velocities stay finite over finite positions (M146 Lemma A) [new]: proved.** At every value of the constants.
> Let S be D-invariant with R_0 in I(S), and nu a discrete valuation of C(S) transversal of order k (nu(Df) =
> nu(f) + k - 1 if nu(f) != 0, nu(Df) >= k if nu(f) = 0). If t, c, d are units at nu, then a, u, v, eta are regular.
> Hence an invariant curve with R_0 in I(S), D != 0 on C(S) and t not constant is finite over its position image, a
> closed curve in (C^*)^3, and all its places at infinity lie over the boundary of the position torus; the velocity
> boundary [beca9ab9] is never reached by a curve. [exact | ACCEPTED] Hand proof (level two and the
> eta^2-coefficient -16 c d t^2 of R_0), `swarm/M146/lane/result.md` Sec. 2; inputs checked by
> `swarm/M146/lane/proof/structure_check.py`. Verdicts: swarm/M146/REVIEW.md#Verdicts.

**R3. Lemma 4.1 and Proposition C — new.** A second constant-free boundary (positions and velocities all large,
η doubly), the analogue of [beca9ab9] for the hyperplane at infinity of the whole chart. Proposed fact:

> **No transversal place of all-large type (M146 Prop. C) [new]: proved.** For delta != 0 and all other constants.
> In the grading t, c, d, a, u, v: 1, eta: 2 the degree-raising part of D and the top parts of the eight rows are
> free of all constants except through T = delta t. No place of an invariant curve with R_0 in I(S), and no transversal
> divisorial valuation of an invariant surface, has nu(t) = nu(c) = nu(d) = -n < 0 and nu(a), nu(u), nu(v) >= -n:
> its leading point would be one of the two ray solutions of the top field (explicit), where the top part P_0 of R_0
> is -768 (scaled to mu = 1). [exact | ACCEPTED] `swarm/M146/lane/proof/alllarge_top.py`, `alllarge_fix.sing`;
> the referee's own derivation `swarm/M146/review/propC_own.txt`. Verdicts: swarm/M146/REVIEW.md#Verdicts.

**R4. Proposition D — new, CLAIM.** Proposed open fact: "**The all-large boundary is empty off Tcd = 0 (M146
Prop. D) [new]: open.** For delta != 0: do the sixteen forms P_l, D_inf P_l have no common zero with T c d != 0?
Then no valuation of any invariant S with the eight rows satisfies all-large (H). Evidence: unit ideal modulo 32003 and
30011 (CLAIM; `swarm/M146/lane/explore/bopen.sing`, `swarm/M146/review/rerun_outputs.txt`)."

**R5. Propositions E, F — no new fact.** The statement itself is known (the chain it is meant to replace), so no
curve of the statement has an inflection place at δh_F ≠ 0; E and F are local data towards a known conclusion,
valuable as a measurement of a method (see "What it answers"). They are about formal solutions; whether formal
solutions through the stratum converge was not examined (an algebraic $S$ gives convergent expansions, so this does not
matter for the statement). Suggested note on the R17 follow-up S2-1 (or on
[c398917b]): "M146 (delta != 0): at a zero of k = K Kb of inflection type (a simple zero of Kb with K, Q, Qb, g
regular and nonzero; in the section K = 1 the field is regular there except for the vanishing pivot of the order-3
condition) the formal solutions through order 3 form a 5-parameter family, along which the eight rows vanish
identically through order 2 and impose one condition at order 3 (exact, all constants, ACCEPTED); on two numeric slices nothing survives order 6
(exact, ACCEPTED); a local exclusion at all constants needs order >= 7 (heuristic count). The known proof never
analyses zeros of k."

**R6. §6.4** agrees with [58f63063] (third pole type). No new fact.

No fact of the graph is contradicted.

## Open questions

1. (The open half of S2-1.) At δh_F ≠ 0, exclude invariant curves and surfaces generically finite over their position
   image ($\dim S=\dim B\in\{1,2\}$) by one valuation argument at the places/divisors over $t=0$ (infinite
   curvature). By Lemma A every place at infinity of a curve lies over the torus boundary; by Prop. C not of
   all-large type. Is there a weighted boundary at $t=0$ whose leading forms are as robust as (K3) and Lemma 4.1?
   (The lane's survey, CLAIM-level map only: 34 consistent leading systems at zeros of $t$ against 210 at poles.)
2. Prop. D over $\mathbb Q$, and the corners $Tcd=0$ of the all-large boundary.
3. At $h_F=0$: surfaces generically finite over a position surface (what is left of the surface half of [30ee138c]).
4. The mirror inflection stratum (simple zero of $K$): is the bar symmetry of (K1) an exact symmetry of the attached
   files (with which action on the constants)? Then E and F transfer.

## What it answers

The brief asked for one argument for invariant curves and surfaces (R17 follow-up S2-1). **Not answered.** The lane
proved the half the brief writer's first test had already shown to yield (surfaces over a position curve), with a
cleaner proof and at the full scope (all constants; the brief writer had δ ≠ 0), plus two general lemmas (finite
positions, all-large boundary). The other half — every $S$ generically finite over its position image, which is all
curves and the surfaces over position surfaces — stays open, and the lane did not find a unified argument for it.

Its first open case, the inflection stratum, is a **detour**: it is a pole of $t$ (a zero of the curvature
$k=K\bar K$). In X88's section $K=1$ the lane's coordinates $(\zeta,x,y,a)$ are just $(\bar K,Q,\bar Q,g)$, and the
field is polynomial there except through the pivot $8cd/t=8K\bar KQ\bar Q$ of the order-3 condition, which vanishes
(whence $\tilde\Lambda=0$). So the stratum is nearly a regular point (the lane's "regular point in disguise",
heuristic): the rows vanish identically along the formal solutions through order 2 and only their overdetermination at
order 5-6 bites (on the slices). The known proof of the curve case uses only poles of $k$ ("zeros of k need no
analysis", [c398917b]): a non-constant $k$ on a complete curve has a pole. The lane reached the same conclusion at
the end (§8 item 1: "a short proof has to exclude the zeros of t instead"). So the measurement is useful: **the
single argument should be built at $t=0$, not at $t=\infty$.**

Premise and dictionary: correct. The statement is the conjunction of [c398917b] (at fixed constants, chart
$tcd\ne0$; an invariant curve with $D\ne0$ is an orbit closure) and the surface half of [a282cf5c] with "t not
constant" (the branch $t$ constant is [90f798f4]); $R_0=6H_{03}=\Xi_4-h_{FFF}$ agrees with the X88 referee's engine
(I used that engine throughout). Withholding the known methods was a fair test, but it also let the lane start at
the wrong end; a development lane should be told where the known proofs work (see Next steps).

What follows if the results hold as stated: (T) at $h_F=0$ [30ee138c] loses the surfaces over position curves;
the S2-1 replacement of [0e11e0c0] and [c398917b] still needs the finite half.

## Tools and techniques

- **One boundary direction pins the position curve; the field alone kills it** (Theorem 1). Five coefficients of two
  field components on an explicit surface, no rows beyond (K3). The analogue, one dimension lower, of M148's Prop. 1
  + Prop. 6; shorter here because the fibre at infinity is a single point direction.
- **Velocities stay finite over finite positions** (Lemma A): three lines per velocity, for any transversal
  valuation; reusable for transversal divisors of any invariant variety (with Remark 2.3 for the tangent ones).
- **The all-large grading** (Lemma 4.1): a second boundary on which the field and the rows are constant-free (only
  $T=\delta t$), with two explicit ray solutions of the top field. If Prop. D holds over $\mathbb Q$ it is a complete
  description of that boundary, usable for surfaces and threefolds alike.
- **Finishing a unit-ideal certificate modulo p** (§6.2a): an exact zero-dimensional Gröbner basis of a subsystem,
  monic and $p$-integral, plus one modular unit-ideal computation, is a proof over $\mathbb Q$. Cheap, rigorous, and
  general; it would turn many "unit ideal modulo two primes" CLAIMs into proofs. Worth a small `qslib` helper (input:
  generators; it picks the subsystem, checks $p$-integrality and the leading monomials, as
  `inflection_slice_cert3.sing` does).
- **A regular point in disguise** (§6.2): before a local analysis at a boundary stratum of the chart, look at it in
  a section ($K=1$): if the original variables stay finite and nonzero and only a pivot degenerates, expect no
  low-order obstruction.
- **The Wronskian reading of δh_F** (§7; heuristic): $g\pm\sqrt{h_F}K$ solve one $2\times2$ linear system with
  Wronskian $2\sqrt{h_F}\,\delta$; at $h_F=0$ the two solutions merge, which is where logarithms appear — consistent
  with the log-regular primes that keep (T) at $h_F=0$ open.

## Important

Nothing in the graph is shown wrong or incomplete. For the graph merge: Theorem 1 settles the surfaces over position
curves at $h_F=0$, a piece of the open [30ee138c] (R1). Process (as M148's referee noted): the lane's evidence
transcripts are git-ignored `*.out`; the rerun outputs are in `review/rerun_outputs.txt`.

## Next steps

1. Graph merge: R1-R4 (new facts, notes on [30ee138c] and [0e11e0c0]); R5 as a note on S2-1.
2. **S2-1, second attempt, as a development lane** (Claude, 4 h): the finite half at $t=0$. Give it this lane's
   Theorem 1, Lemma A, Prop. C, Fact 2, the valuation framework of §1, and the known maps of the $t=0$ end: X73's pole
   types on curves ([58f63063], `swarm/M137/a_proof.md`) and X84's primes over $t=0$ on surfaces
   (`swarm/X84/slope_projection.md`), and ask for one statement about a valuation over $t=0$ (transversal or tangent)
   that covers both. Expected: the case tree of X73/X84 merges into one table; whether it becomes short is uncertain.
3. Prop. D over $\mathbb Q$: one cluster job (`proof/alllarge_open.sing` over $\mathbb Q$, 64 GB, a few hours) or the
   lemma "finishing modulo p" on a zero-dimensional subsystem. Low priority: no fact needs it.
4. `qslib`: the "finishing modulo p" helper (above), with a test on Prop. F.
5. **M148's suggestion (its Prop. 1 and the t = ∞ argument on M146's surface problem): not promising for what is
   open.** Prop. 1 acts on the points at infinity of a positive-dimensional fibre over the position image; in M146's
   statement that is exactly the case $\dim S=2$, $\dim B=1$, which Theorem 1 already closes more briefly. For $S$
   generically finite over $B$ there is no such fibre, hence no normal form ($u,v$ affine in a transcendental $a$)
   and no linear system along $t$ for Lemma 6's indicial exponents. What remains of the t = ∞ boundary is its limit
   field $\delta t(-t\partial_t+c\partial_c-d\partial_d)$, whose orbits $tc=\mathrm{const}$, $d/t=\mathrm{const}$ are
   exactly the lane's inflection stratum ($x=tc$, $y=d/t$): there Prop. E shows the rows give nothing through order 2
   and one condition at order 3 (the stratum is nearly a regular point in the section $K=1$). The one place where
   M148's tools could bite is another fibration: for $\delta\ne0$, $(t,a)$ are "positions" with "velocities" $(c,d)$
   (§7, §8 item 3; this is X84's $(t,x)$ projection); a surface whose $(t,a)$-image is a curve has a line as fibre,
   and Prop. 1-type boundary components plus a Theorem-1-type field computation might exclude it. A one-hour
   exploration inside the lane of item 2, not a lane of its own.
