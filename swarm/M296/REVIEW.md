# M296 · Referee review

Referee: Claude Opus 5.5, cores 2–3, 20 Dec 2026. I read the brief, BRIEF_NOTES, result.md, NOTES.md and all the
scripts. I checked the proof of §1.2 line by line, reran every cited script on a copy, and checked the decisive
inputs with a **second row engine**. M296 used X312's flat-metric recurrence (`m.run()`) in V and X151's raw rows in
the definite case. For my checks I used X157's embedded-disk recurrence (`Disk("V",4,bc=1).run()`) in V and X312's
definite metric rows (`metricd.Definite`) in the definite case. Each pair shares only the ring and the source
interface (profiles, pressure), so the checks are independent from the row equations on. My scripts and logs are in
[review/](review/).

**Verdict in one paragraph.** The negative is correct and well posed. Its core is a short perturbation proposition
(§1.2). It has two inputs, both of which I verified with the second engine: (i) the six constant-state rows are a
submersion in six constants, and (ii) at the even circles there are nonconstant first-order periodic solutions of
all six rows, with $\delta F,\delta G,\delta D^2(KX)\ne0$ and $H_{40}>0$. These exist for every $n\ge2$ (exact). I
reran X312's sign certificate for this and checked $n=2,\dots,6$ in two engines. So X312's priority 2 is **closed as
posed**: no pointwise identity of the usual kinds, uniform in the constants, can force $F,G$ (or affine $KX$)
constant. The negative is **narrower than its headline sentence**. It excludes identities whose positive part is
nondegenerate at second order along the resonant modes. It does not exclude degenerate (quartic) identities,
Lyapunov functions that are positive only on solutions, identities valid only away from the resonant constants,
or nonlocal, perturbative and global algebraic arguments. See [What it excludes and what it leaves
open](#what-it-excludes-and-what-it-leaves-open). The by-product $4G/F^2=(1+D\xi)^2+(D\eta)^2$ is exact, and I
re-derived it from frame.md's definitions. But "13 ⟺ $\langle4G/F^2\rangle\le1$" is an equivalent restatement of 13
($\langle|D\omega|^2\rangle=0$), not a weaker target.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| 1 | **V constant-state submersion** (§1.1). On constant states ($K\equiv K_0>0$, $X\equiv X_0$, all higher jets 0), the six rows ordered 20,32,30,43,42,40 have Jacobian in $(P,A_1,H_{40},H_{23},H_{32},H_{50})$ lower triangular with diagonal $-2,\tfrac12,12K_0,2K_0,6K_0,20K_0$, $\det=-2880K_0^4$, for all $K_0,X_0$ and all other constants. $R_{43}\equiv0$ on even constant states. | **ACCEPTED, exact** | `zeromode.py` reruns identically (39 s). The **embedded** rows give the same triangular Jacobian with the same diagonal and determinant ([review/emb_v.txt](review/emb_v.txt), 27 s), and the same $R_{43}=0$. | — |
| 2 | **Proposition (a)–(d)** (§1.2). Let $(s_*,c_*)$ be a constant solution with $H_{40}>0$ and $\delta$ a nonconstant single-harmonic periodic solution of the six linearized rows (constants fixed). Let all functions be $C^2$ in finite jets of $(K,X)$ and in the constants, with no explicit $l$. (a) If $\sum\mu_{i,a}D^aR_i=D\Phi+N$ with $N\ge0$ on a neighbourhood of $(js_*,c_*)$ in jets × constants, then $N''(j\delta,j\delta)\equiv0$. (b) If $D\Psi-c\Psi=\sum\mu D^aR$ and $\Psi(js_*)=0$, then $d\Psi(j\delta)\equiv0$. (c) The same for $D^2\Phi=\alpha D\Phi+N+\sum\mu D^aR$, $N\ge0$. (d) If $\sum_k a_kD^k\Psi=\sum\mu D^aR+E$, with $E$ vanishing to second order at the constant jet and $\chi(i\omega)\ne0$, then $d\Psi(j\delta)\equiv0$. | **ACCEPTED, proved** (one repair below) | I read the proof line by line; see [the check below](#the-proposition). (b) and (d) need neither the submersion nor varying constants. (a) and (c) need $N\ge0$ on all jets, solutions or not, and on an open set of constants. | — |
| 3 | **Resonant first-order solutions of all six V rows** (§1.3). At $K_0=2$, $X_0=\tau=0$, $I=\tfrac14$ (even constants), for each $n\ge2$ there are constants with $Z(e,n^2)=0$, $e\in(-2N,4-N)$, $H_{40}>0$, and a nonconstant $n$-th harmonic solving all six linearized rows, with $\delta K,\delta F,\delta G,\delta D^2(KX)\ne0$. | **ACCEPTED** (exact for every $n\ge2$; two engines at $n=2,\dots,6$) | `sixrow_lin.py` reruns identically (6 s; `SIX_NS=4,5,6`: 11 s). Its constants and kernel annihilate all six **embedded** rows: base values ≤ $8\cdot10^{-35}$, first harmonics ≤ $1.6\cdot10^{-29}$, against $1.5\cdot10^3$–$3\cdot10^8$ for a 1% perturbed kernel ([review/emb_v.txt](review/emb_v.txt)). There, $\delta F=106.8,\ \delta G=73.4,\ \delta D^2(KX)=528i$ at $n=2$. Existence for all $n\ge2$: X312's interval certificate ($-Z(-2N,N)$, $Z(4-N,N)$ with positive coefficients in $N-4$; $H_{40}>0$ on the interval; nonzero minors $d,f\ne0$). I reran it (`vcircle.py` passed, 15 s, [review/vcircle_rerun.txt](review/vcircle_rerun.txt)) and read its asserts. | — |
| 4 | **Consequences in V** (§1.4, first four bullets): no second-order sign or monotone identity with $N''$ nonzero on $j\delta$, e.g. $N=\alpha(DF)^2+\beta(DG)^2+\gamma(DK)^2+\dots$ with positive weights; no maximum principle for any $\Phi$ with $d\Phi(j\delta)\ne0$; no transport identity for $DF$, $DG$, $D^2(KX)$; any linear equation for $F,G,K$ from the rows is resonant at $i\omega_n$, $\omega_n^2=2n^2$. The $G$-operator of $R_{20}$ at the even circle is $\tfrac43(D^2-\tfrac18)$. | **ACCEPTED** (from 1–3) | `gop.py` reruns identically (1 s). I checked the $G$-coefficient $-\tfrac16$ by hand from the brief's form. | The 5th bullet ("what is left … $N$ behaves like the square of that obstruction … restates $Y_*\ne0$") is **heuristic** and should say so. |
| 5 | **Second-order obstruction** (§1.3, V $n=2,\dots,6$; §4, definite, 4 roots × 2 bases): at harmonic $2n$ the augmented $6\times3$ system has rank 3. | **CLAIM, numerical (80 digits)**, consistent with X312's exact $Y_*$ certificate in V | `second.py V`/`D` rerun identically (4 s, 24 s). Not needed for the negative. | A second engine, if the definite weak root is ever used. |
| 6 | **Scalar identity in V** (§2): with $\xi=z/F$, $\eta=1/F$, $4G/F^2=(1+D\xi)^2+(D\eta)^2$ on all smooth data (tilt only). Hence on a period $\langle4G/F^2\rangle=1+\langle(D\xi)^2+(D\eta)^2\rangle\ge1$, with equality iff $k,\tau$ are constant. Also $\omega=\xi+i\eta=1/\bar w$ with $w=X+i/K$, and $Dw=w^2-2i\,\mathrm{Im}(w)\zeta$. | **ACCEPTED, exact** | Independent sympy derivation from frame.md's $E,M,L,S$ with $k(l),s(l)$ arbitrary ([review/ident.py](review/ident.py), 2 s). `frames.py` reruns identically. | Wording: the equivalence with 13 is a restatement (see [Errors](#errors-and-overstatements)). |
| 7 | **General $(h,b)$ and definite** (§2): $4G=\Lambda+(F^2-4bh)-P$, $\Lambda=-\det DM$, $P=\mathrm{tr}(\mathrm{adj}(DM)(L^\top M+ML))$. In the definite case $P=(F^2-4n^2)D\varphi/n$ and $F^2-4n^2=n^2|(M_{11}-M_{22},2M_{12})|^2$, so $\oint4G/(F^2-4n^2)=\oint1+\oint\Lambda/(F^2-4n^2)-2\pi W/n$ where $M\ne I$. | **ACCEPTED, exact** | [review/ident.txt](review/ident.txt). | — |
| 8 | **Transport form of $R_{20}$** (§2): $R_{20}=c_0+Df-(2p+X)f$ with the displayed $f$. Adapted frame $\zeta=u(A+iB)$. | **ACCEPTED, exact** | `rawcols.py`, `frames.py` rerun. I matched the displayed $f$ term by term against the printed $c_1(d=1)$ (with $d_3=0$). | — |
| 9 | **Chart form of $R_{20}$** (§2, constants through five terms; 61-term constant-free part). | **CLAIM, exact, reproduced** (incidental) | `gen_rows.py`, `chart.py` rerun identically (3 s). | Not independently derived. |
| 10 | **Two-row periodic control** (§3): $R_{20}=R_{32}=0$ has a one-parameter family of nonconstant periodic solutions with nonconstant $F,G$ from the even circle ($e=-3$, $N=4$, $A_1=4785/16$, $H_{22}=-2475/64$, $P$ solved). $R_{30}$ fails on every member for every $H_{40}$. | **Numerical** (Galerkin residual $\le4\cdot10^{-10}$; two engines; two methods at small amplitude). Existence of an exact family is a CLAIM. | With the **embedded** rows, harmonic balance gives the same period and $P$ to all 12 printed digits at all nine amplitudes ([review/tworow_emb.txt](review/tworow_emb.txt), 14 s). M=24 and shooting rerun identically. $\partial R_{30}/\partial H_{40}=12K$ exactly in both engines ([review/h40.txt](review/h40.txt)), so the nonzero spread of $(R_{30}-12KH_{40})/K$ excludes every $H_{40}$. | Validated numerics or a reversible Lyapunov-centre argument for an exact family. |
| 11 | **Definite case** (§4): at the bases $K_0=4$ and $9/4$ ($n=1$, $\sigma=0$, sample $(b_{20},b_{02},I_2)$), the six constant-state rows have rank 6 in the 16 profile constants other than $c_{03}$. There are four resonant frequencies each with first-order six-row solutions, $\delta K,\delta F,\delta G\ne0$. Hence Proposition (a)–(d) holds there. | **ACCEPTED at the two sample bases** (exact reduction: roots of an exact polynomial isolated by sympy; 40 digits; two engines) | `def_lin.py` (42 s), `def_lin2.py` (93 s and 159 s) and `def_rank.py` (21 s) rerun identically. On X312's **metricd** rows the same solutions give base ≤ $5\cdot10^{-35}$ and first harmonics ≤ $1.4\cdot10^{-33}$, against 4.8–$8\cdot10^4$ for the perturbed control. The metricd constant-state Jacobian has rank 6 (smallest singular values 2.00 and 1.86) ([review/emb_d.txt](review/emb_d.txt), 99 s). | Other bases; round ($K_0=1$) and helical ($\sigma\ne0$) bases are not covered, as the lane says. |
| 12 | **Linear rigidity at generic constants** (§5): at an even and at a helical constant solution with $H_{40}>0$, the fifteen $2\times2$ minors of the linearized six-row symbol have gcd 1, hence a polynomial left inverse. | **ACCEPTED, exact at the two samples**; "generic" accepted in outline | `symbol_rank.py` reruns identically. With the **embedded** rows ([review/symbol_rank_emb.txt](review/symbol_rank_emb.txt)): the same solved constants, gcd 1 at both samples, and the same two-row periodic pair $\pm0.6614i$. Only the λ-degrees differ, as expected for unreduced rows. Genericity: the constant solutions are a rational graph over the free constants (by 1), hence irreducible, and the bad set is constructible and proper. | — |
| 13 | **Consumers** (§6): no module is shortened. Only the top theorem and 13 have periodic data. 20–22 are local. | **Agreed** | Statement 20: "No period or return is required." | — |

Every file cited as evidence in result.md is in git (`git ls-files swarm/M296`). Two committed transcripts,
`rawcols.txt` and `def_lin.txt`, have one long line cut short. The reruns agree on the
retained prefix. Harmless, but a full rerun is not byte-identical.

### The proposition

I checked (a)–(d) line by line. Points that matter:

- **Step 1 of (a), the zero mode.** On constant jets $D\Phi$ and $D^aR_i$ ($a\ge1$) vanish, because the identity is
  autonomous. So $N^c=\sum\mu_{i,0}R^c_i\ge0$ has a minimum at $(s_*,c_*)$. Then $\sum\mu_{i,0}(s_*,c_*)dR^c_i=0$.
  The submersion of result 1 forces $\mu_{i,0}(s_*,c_*)=0$. Only the derivatives in the six pivot constants are
  needed. So it suffices that the identity holds, with $N\ge0$, for these six constants near $c_*$, the other
  constants and $(K_0,X_0)$ fixed. This is slightly stronger than stated. $H_{40}>0$ makes $c_*$ interior to 13's
  constant set.
- **Step 2 of (a), averaging.** Along the straight line $s_*+\epsilon\delta$, $R_i=O(\epsilon^2)$ in every $C^m$
  norm. *Repair:* for $a\ge3$, "integrate by parts" needs $\mu_{i,a}\in C^a$, more than the stated $C^2$. Write
  instead $\oint\mu_{i,a}D^aR_i=\oint(\mu_{i,a}-\mu^0_{i,a})D^aR_i=O(\epsilon)\cdot O(\epsilon^2)$, using $\mu^0$
  constant and $D^aR_i$ a total derivative. Lipschitz $\mu$ suffices. With $C^2$ $N$ the remainder is $o(\epsilon^2)$,
  not $O(\epsilon^3)$, which is enough. The conclusion $\oint N''(j\delta,j\delta)=0$ with $N''\ge0$ is then correct.
- **(b), (d).** These are pure first-order statements: $\chi(D)\Psi^1=0$ for a single harmonic $\Psi^1$ of frequency
  $\omega\ne0$. They hold for one fixed set of constants and need no sign and no submersion. They are the most
  robust part of the negative.
- **(c).** The $\epsilon^2$ mean is computed correctly. $\alpha^1D\Phi^1=0$ because $\Phi^1=0$, and $\mu^1R^1=0$
  because $R^1=0$.
- **Inputs.** δ is not required to extend to an actual solution. It does not extend (result 5). The proposition
  uses only the formal straight line, so this is consistent.

## Errors and overstatements

- **result.md, first paragraph** ("A period-integral (sign) identity, a monotone quantity, a maximum principle or a
  periodic transport identity that forces $DF=DG=0$ from the rows cannot exist at the order at which such
  identities are normally positive"). Correct statement: *no autonomous pointwise identity whose coefficients are
  $C^2$ in jets and in the constants near a resonant constant solution, and whose positive part is $\ge0$ on all
  nearby jets (not only on solutions) with nonzero Hessian along the resonant mode, exists. No transport or
  nonresonant linear equation exists for any quantity with nonzero first variation along that mode.* The scope
  paragraphs of §1.2 and §1.4 say most of this. The headline and the orchestrator summary ("no such identity can
  exist") drop the uniformity in the constants and the "on all jets" positivity. See the next section.
- **result.md §2, "Statement 13 is equivalent to $\langle4G/F^2\rangle\le1$", and the opening "the two-invariant
  target reduces to one scalar inequality".** True, but $\langle4G/F^2\rangle-1=\langle|D\omega|^2\rangle$ exactly.
  So the inequality is 13 itself ($\omega$ constant), not a reduction in difficulty. The gain is that a ratio of the
  two invariants is a single exact scalar test with a sign in one direction. It is not a weaker target than
  "$F,G$ constant". On periodic data both are equivalent to rigidity.
- **result.md §1.4, bullet "What is left for an identity".** "So $N$ behaves like the square of that
  obstruction. Its positivity would restate the nonvanishing of $Y_*$" is heuristic. "Positivity starts at order
  four" is right along the straight line: the cubic term must vanish under $\epsilon\to-\epsilon$.
- **result.md §1.2 proof of (a), "For $a\ge1$ integrate by parts"**: needs $\mu\in C^a$. Use the repair above.
- **result.md §5, "Near a generic circle rigidity is linear algebra".** The left inverse gives injectivity of the
  linearization only. The nonlinear local statement is the lane's next step 3. The section is marked heuristic, so
  this is acceptable.

## What it excludes and what it leaves open

**Excluded** (proved; V at every even resonant circle $n\ge2$; definite at the two sample bases):

1. Every identity $\sum_{i,a}\mu_{i,a}D^aR_i=D\Phi+N$ (sign or period-integral) and every
   $D^2\Phi=\alpha D\Phi+N+\text{rows}$ (maximum principle) that meets four conditions. First, it is autonomous
   and pointwise in $l$. Second, $\mu,\Phi,N,\alpha$ are $C^2$ in finite jets of $(K,X)$ and in the constants near
   $(js_*,c_*)$. Third, $N\ge0$ on all nearby jets. Fourth, $N''(j\delta,j\delta)\not\equiv0$. This kills every
   positive-definite quadratic density in $DF,DG,DK,DX,\dots$, the natural energies, and with them
   $|D\omega|^2$, i.e. any identity proof of $\langle4G/F^2\rangle\le1$.
2. For **fixed** constants, no sign needed: every transport identity $D\Psi=c\Psi+\text{rows}$, and every linear
   equation $\chi(D)\Psi=\text{rows}+O(2)$ with $\chi(\pm i\omega_n)\ne0$, for any $\Psi$ with
   $d\Psi(j\delta_n)\ne0$. This covers $\Psi=DF,DG,D^2(KX)$, $F-F_0$, $G-G_0$, $K-K_0$. In particular affine $KX$
   cannot be recovered by transport, as the brief asked.
3. With 13's nonperiodic witness and the two-row family (numerical): any periodic argument must use $R_{30}$ or a
   quartic row.

**Left open** (none of these is touched by the proposition):

1. *Degenerate positivity*: $N$ vanishing to second order along every resonant mode $\delta_n$, positive at order
   four. Such an $N$ must "know" the resonant directions at every $c_*^n$. Only the 2-plane spanned by $j\delta_n$
   at each resonant point is constrained, so this is not excluded. The lane's heuristic is that it would encode
   X312's resultant certificates.
2. *Lyapunov functions positive only on solutions* ($N\ge0$ on solution jets only; then $D\Phi=-N$ along
   solutions). The lane notes this. My view: the averaging extends whenever the solution jets near $js_*$ form a
   $C^2$ submanifold whose tangent space contains $j\delta(l)$. Then $N(js_*+\epsilon j\delta)\ge-O(\epsilon^3)$
   by projection, and the same contradiction follows. Because of the syzygies of the six rows, that is not
   automatic. Open question 1.
3. *Identities not uniform near the resonant constants*: identities valid only on an open set of constants that
   avoids the resonant locus, with separate treatment of the resonant constants. At a single fixed resonant
   $c_*$, step 1 leaves a 4-dimensional space of zero-mode multipliers, which the lane did not evaluate. Since the
   resonant constant solutions are a thin set, this is a real gap for a "piecewise" proof. It is not a natural
   identity.
4. *Two-regime arguments*: local rigidity near constant states (gcd-1 left inverse at generic constants, plus an
   X312 vcircle §4 normal-form argument at resonances), combined with an identity valid only on jets bounded
   away from constant states.
5. *Non-pointwise arguments*: weights depending explicitly on $l$ or on the period, nonlocal functionals,
   Fourier or harmonic-balance arguments, rotation or winding numbers (§2's definite formula has the winding
   term $-2\pi W/n$), comparison and Sturm arguments, and arguments using data beyond the six rows (spatial
   closure, P6, the filling). X312's vcircle §4 isolation in periodic data is of this kind and works locally.
6. *Global algebraic arguments*: X157's current route for 13, and X151/X153/X87 for 20–22.

## Relation to the graph

No fact from X312 or M296 is in the graph yet (`grep` of `knowledge/graph` for X312/vcircle/M296: none). The
relevant fact is 59416ee3 (statement 13's theorem, proved). M296 neither contradicts nor changes it. It shows that
a proposed alternative proof route of it cannot work in the stated class. Proposed new entries:

- **New · proved (ACCEPTED, M296 REVIEW) · No second-order sign or transport identity forces the first-metric
  invariants in V.** In gauge V ($a_3=d_3=H_{31}=0$) with 13's six rows, let $(s_*,c_*)$ be the even circle
  $K=2$, $X=\tau=0$, $I=\tfrac14$ with resonant constants ($Z(e,n^2)=0$, $e\in(-2n^2,4-n^2)$, $H_{40}>0$),
  $n\ge2$. Consider an identity $\sum\mu_{i,a}D^aR_i=D\Phi+N$ (or $D^2\Phi=\alpha D\Phi+N+\text{rows}$) that is
  autonomous, $C^2$ in jets and constants near $(js_*,c_*)$, with $N\ge0$ on all nearby jets. Then
  $N''(j\delta_n,j\delta_n)\equiv0$, where $\delta_n$ is the nonconstant $n$-th harmonic solving the six
  linearized rows. For fixed constants, no transport identity and no linear equation with characteristic
  polynomial nonzero at $\pm i\sqrt2n$ exists for any quantity varying at first order along $\delta_n$. This
  includes $DF$, $DG$, $D^2(KX)$, $F$, $G$, $K$. Evidence: result.md §1.2 proof (with the repair above); constant
  state submersion $\det=-2880K_0^4$ (exact, two engines); $\delta_n$ exact for all $n\ge2$ by X312's interval
  certificate, 40 digits in two engines for $n=2,\dots,6$. Files: `swarm/M296/result.md`,
  `swarm/M296/zeromode.txt`, `swarm/M296/sixrow_lin.txt`, `swarm/M296/sixrow_lin_n456.txt`,
  `swarm/X312/vcircle.txt`. Scope: the six rows of 13 only; open questions 1–3 below.
- **New · proved (ACCEPTED at two sample bases) · The same in the definite case.** With X151's six rows (degrees
  particular, $c_{03}$ fixed), at the elliptical circles $K_0=4$ and $9/4$, $n=1$, $\sigma=0$, with the sample
  $(b_{20},b_{02},I_2)$ of `def_lin2.txt` and `def_lin2_s2.txt`, there are four resonant frequencies each.
  First-order six-row solutions have $\delta F,\delta G\ne0$, and the constant-state rows have rank 6. Hence the
  same conclusions hold there. At round circles $\delta F=\delta G=0$ and nothing follows. Files:
  `swarm/M296/def_lin.txt`, `def_lin2.txt`, `def_lin2_s2.txt`, `def_rank.txt`.
- **New · exact (ACCEPTED) · Scalar test in V.** $4G/F^2=(1+D\xi)^2+(D\eta)^2$ with $\xi=KX/F$, $\eta=1/F$,
  $\xi+i\eta=1/\overline{(X+i/K)}$, from the tilt equation alone. On a period
  $\langle4G/F^2\rangle-1=\langle(D\xi)^2+(D\eta)^2\rangle\ge0$, with equality iff $k,\tau$ are constant. So 13 is
  equivalent to $\langle4G/F^2\rangle\le1$ on periodic solutions. This is a restatement, not a weaker target. The
  general $(h,b)$ version is $4G=-\det DM+(F^2-4bh)-\mathrm{tr}(\mathrm{adj}(DM)(L^\top M+ML))$. In the definite
  case the last term is $(F^2-4n^2)D\varphi/n$, which gives a winding term. Files: `swarm/M296/frames.txt`,
  `swarm/M296/result.md` §2.
- **New · numerical · Two rows are not rigid on a period.** At the even circle with $e=-3$,
  $j=H_{13}=H_{04}=P_1=0$, $A_1=4785/16$, $H_{22}=-2475/64$, the rows $R_{20}=R_{32}=0$ have a one-parameter family
  of nonconstant periodic solutions with nonconstant $F,G$ (Galerkin residual $\le4\cdot10^{-10}$, 16 and 24
  harmonics, two row engines; shooting at the smallest amplitude). $R_{30}$ fails on every member for every
  $H_{40}$. Together with 13's nonperiodic witness, any periodic argument for 13 needs $R_{30}$ or a quartic row.
  Files: `swarm/M296/tworow_hb.txt`, `tworow_hb_M24.txt`, `tworow.txt`.
- **New · exact (ACCEPTED at two samples) · Linear rigidity of the six V rows at generic constants.** At the
  even and the helical sample of `symbol_rank.txt`, the linearized six-row symbol is left prime (gcd of the 2×2
  minors = 1). Hence it holds off a proper constructible set of constants. File: `swarm/M296/symbol_rank.txt`.

## Open questions

1. **Lyapunov extension.** Does Proposition (a) hold when $N\ge0$ only on jets of solutions of the prolonged six
   rows? Precisely: near the even resonant circle, do the solution jets form a $C^2$ submanifold whose tangent
   space contains $j\delta_n(l)$?
2. **Zero-mode quadratic invariants.** At a fixed resonant $c_*$, restrict the period means of the second
   variations of the six rows (`zeromode.pkl`, key `mean2`) to the 4-dimensional annihilator of
   $\partial_{K_0,X_0}R^c$. Is any of them definite on $\delta_n$? (The lane's next step 2.)
3. **Degenerate identities.** Is there an identity with $N\ge0$ that vanishes to second order along every
   resonant $\delta_n$ and is positive at order four, valid uniformly in the constants? A negative answer would
   need the resonant directions to be "generic" in the sense of a fourth-order test.
4. **Local rigidity at every constant solution.** Is every periodic solution of the six V rows that is
   $C^m$-close to a constant solution constant, for all constants with $H_{40}\ge0$? This would combine the gcd-1
   left inverse with X312 vcircle §4 at the resonant set. Neither covers the helical resonances.
5. **The weakly obstructed definite root.** At the largest resonant root (both samples, defect $\approx2\cdot10^{-3}$,
   two nearly parallel columns), does the second-order defect vanish for some $(b_{20},b_{02},I_2)$? If it does,
   20–22 require a third-order obstruction there. Small oscillations about an elliptical circle cannot be the
   moving conics of 22, which pass through $K=1$. This would be a cheap consistency check of 20–22.

## What it answers

- **The brief's question** (constant $F,G$ or affine $KX$ on a period, by a transport, sign, monotone or maximum
  identity, without algebraicity): answered **no** in V and in the definite case, for the class described above.
  The failure is located exactly as the brief asked: at second order, at the resonant circles, at every harmonic
  $n\ge2$ in V, and at the two definite bases. A new periodic control (two rows) has nonconstant $F,G$. 27 is not
  reached (heuristic remark only).
- **X312 priority 2** ("Can a periodic transport or sign identity force them directly on a moving physical
  disk?"): **closed as posed.** What remains of it is perturbative (vcircle §4) or global. A fresh periodic proof
  of 13 would have to contain X312's resonance certificates for every $n$, as the lane says.
- **Round aim** (simpler proof, lighter build): no module is shortened. The value is negative information: one
  route is pruned before Lean time was spent on it.
- **Premise.** The brief asked the right question for this route. It also correctly noted that 20–22 are local,
  so a periodic argument could serve only 13 and the top theorem. The one premise worth revisiting is X312's
  frame.md ("A potentially cheaper way to obtain them would be a sign argument on a physical period for $DF$ and
  $DG$"). M296 shows that such a sign argument fails at second order.

## Tools and techniques

- **A no-go pre-test for identity-type lanes.** Take a constant-state submersion in the constants and a
  nonconstant first-order periodic solution of the full system at a constant solution. Together they exclude
  every uniform second-order sign, monotone or maximum identity. They also exclude every transport or
  nonresonant linear identity, even for fixed constants. The test is cheap (a few minutes here) and
  problem-independent. It should be run **before** any lane searches for a nonlinear identity. Example: X312
  priority 1, the closed-line transport in 17–18 and 24–28, where [returnmode.md](../X312/returnmode.md) already
  has a pointwise linearized P5 mode that passes. If the constants enter as a submersion at its base, a
  nonlinear identity there must be degenerate at second order along that mode.
- **Second row engines are already in the code.** In V, `rankone("V")` returns both `r` (X157's embedded disk,
  `r.run()`) and `m` (flat metric, `m.run()`) on the same ring. In the definite case, X151 `speed.raw` and X312
  `metricd.Definite` share X151's ring. Cross-checks at a point take seconds. [review/emb_v.py](review/emb_v.py)
  and [review/emb_d.py](review/emb_d.py) are reusable evaluators for first-harmonic checks.
- **The half-plane chart** $\omega=1/\bar w$, $\Omega=\omega+l$, with $2\sqrt G$ the hyperbolic speed. It turns
  X312's "squared speed of a determinant-one metric" into an explicit scalar test with a one-sided sign. It is
  useful as a diagnostic for numerical controls. On the two-row family it equals $\langle(D\xi)^2+(D\eta)^2\rangle$
  to $10^{-14}$ and grows from $7\cdot10^{-5}$ to $0.16$. It is not a proof route.

## Important

- **X312 priority 2 is closed as posed.** Update [math_cost_map.md](../X312/math_cost_map.md) row 2 and frame.md's
  "How to use this as a fresh-proof test". No identity lane should be relaunched on it without first passing open
  questions 1–3. No accepted fact is affected: 59416ee3, X312's accepted frame and symbol results, and 13 and
  20–22 all stand.
- The headline of result.md is broader than what is proved. When the graph merge copies the negative, it should
  use the scoped statement above, not "no such identity can exist".

## Next steps

1. **No new identity lane on priority 2.** If a periodic proof of 13 is still wanted, do open question 4: a local
   statement that combines §5's left inverse with vcircle §4. About half a day. It would not shorten 13's
   present proof, which also covers large amplitudes. It is a theorem in its own right, rather than a build
   saving.
2. **Cheap (≤1 h, workstation): open question 2.** `zeromode.pkl` already holds the period means. A definite form
   would only add a local obstruction. Low priority.
3. **Apply the pre-test to X312 priority 1 (closed-line transport)** before or inside any lane on it. Check that
   the pointwise linearized P5 mode of returnmode.md has a constant-state submersion at its base. If so, any
   identity there must be degenerate at second order.
4. **Open question 5 as a 20–22 consistency check** (1–2 h): scan the second-order defect at the largest definite
   root over $(b_{20},b_{02},I_2)$.

## Reproduction

From the repository root. Each command takes ≤160 s on cores 2–3, 3 GB.

~~~sh
# the lane's scripts, on copies whose scratch path is scratch/M296_review/ (outputs *.out next to them)
for s in zeromode sixrow_lin symbol_rank frames rawcols gop def_lin def_lin2 def_rank def_rows gen_rows chart; do
  SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/rerun/$s.py; done
SIX_NS=4,5,6 V_FIRST=scratch/M296_review/v_first_n456.pkl SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/rerun/sixrow_lin.py
D_FIRST=scratch/M296_review/d_first_s2.pkl SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/rerun/def_lin2.py 3/2 1 1/5 1/4 -1/3
SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/rerun/second.py V   # and D
# referee checks (second engines, independent identities)
SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/ident.py            # 2 s
SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/emb_v.py            # 27 s, needs the v_first pickles
SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/emb_d.py            # 99 s, needs drows/d_first pickles
SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/tworow_emb.py -3 4 0 0 0.004 0.008 0.016 0.03 0.05 0.08 0.12 0.16 0.2
SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/symbol_rank_emb.py
SW_CORES=2-3 swarm/sw run M296 swarm/M296/review/h40.py
SW_CORES=2-3 swarm/sw run M296 -u swarm/X312/vcircle.py               # 15 s, passed
~~~

All reruns reproduce the committed transcripts, apart from timings and the two truncated lines noted above
(diffs in my session). Times are in [review/rerun/times.txt](review/rerun/times.txt).
