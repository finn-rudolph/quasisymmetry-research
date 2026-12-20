# M301 review · 20 December 2026

Referee (Opus 5.5, xhigh), cores 0–1. I read `BRIEF.md`, `BRIEF_NOTES.md`, `INBOX.md`, `NOTES.md`, `result.md`,
`reduction.md` and `rank_one.md` line by line, and the three scripts. I also read the inputs: `swarm/M275/REVIEW_addendum.md`,
`swarm/M275/review/selections.md`, `swarm/X140/flat.md` (all of it), M180 `proof.md` §§0–3, 9, M180
`review/analytic.md` "Accumulation", X76 `lane/result.md` §2, and the facts `d26e56f8`, `9f1389bc`, `90812a34`,
`da88e81d`, `d062b43e`, `7a162f01`, `950a3d5f`, `cd3e43ce`, `60a25b24`, `719ec79c`, `18a60bf8` and `3d5d4760`.
I re-derived every step of `reduction.md` §§0–4 and of `rank_one.md` by hand. My scripts and logs are in
[review/](review/). Nothing in the lane, the graph or the rules was changed, and nothing is committed.

**Disposition.**
1. **The main claim holds.** The canonical label, (W) for it, Theorem B and the converse (Prop. 4) are correct, and I
   grade them ACCEPTED. At constant pressure with all lines closed, `d26e56f8` is equivalent to the rigidity question
   (W\*) for closed-line force-free weakly quasisymmetric fields. The flat-label hypothesis is automatic once (E) fails.
2. **The "waveform-chart form" of (E) is false as stated** (reduction.md §5, result.md row 7). The flux density
   $\sigma$, and with it $\rho$ of the PDE system, depend on the choice of the section $D$. The step "$R$ is a constant
   multiple of $K'$" does not hold. Only $\alpha(R)/\sigma$, which is proportional to $C$, is invariant. The conclusion
   of row 8, that (E) is not forced through second order, survives once it is rewritten with the invariant. The
   proposed decisive computation (next step 1) must be re-briefed: as written, it would track a gauge artefact.
3. **Rank one (Theorem A).** A(1), the sinusoid, the odd needle order and the axis tests (R1)–(R3) are correct. The
   claim that $z$ is a homeomorphism rests on a step that depends on the section, so it is not established. (R4)
   needed that claim. I give a different proof of the input (R4) uses, $V_{1,xy}(0)=0$ for a normal section, from the
   constant sign of $C$ on the selected tori.
4. **New, CLAIM.** Rank one holds iff the canonical generator vanishes on the axis ($C|_\Gamma=0$), iff $\operatorname{Hess}G$
   has rank one there. So rank one is the degenerate-label version of branch (ii) of `d062b43e`, with $|B|$ constant.
   The X76 axis filter excludes that case for nondegenerate labels only.

## Verdicts

Hypotheses throughout: setting (S) of the brief. That is: real-analytic $B\ne0$, $\operatorname{div}B=0$, $J=\lambda B$,
all lines closed near the embedded axis $\Gamma$, and a regular nested label $s$ on the punctured tube. Boozer QS holds
on non-resonant leaves $T_i$ with nonconstant strength, shrinking to $\Gamma$.

| # | Result (file) | Grade | Evidence and what I checked | Missing for the next grade |
|---|---|---|---|---|
| 1 | Brief's observations 1–3 (reduction.md §0) | **ACCEPTED** | Obs. 1 is M180 §9 item 1. $\beta\wedge d\beta=0$ follows from $[B,X]=cX$ on $\{r=2\}$. Obs. 3: the span of the history covectors is $D\Phi_T^{*}$-invariant, so rank one gives a real eigenvector. A finite-order element of $SL_2(\mathbb R)$ with a real eigenvector is $\pm I$, and Bochner gives $P=\pm\mathrm{id}$. This is addendum (D) in the all-closed case. Obs. 2: same as Theorem B(b), with $f\propto 1/C$, not $\propto C$ (reduction.md l. 136). | — |
| 2 | **Lemma 1, canonical label** $G=\int_0^{\tau_q}(B\cdot\nabla F)^2dt$ (reduction.md §1) | **ACCEPTED** | (i) $\tau_q$ is analytic and $B$-invariant: the $q$-th return of the analytic $P$ with $P^q=\mathrm{id}$, and $\tau_q(Px)=\tau_q(x)$. (ii) $b=B_0$ on $\Gamma$ (selections part 1, accepted). Non-resonance makes every waveform on $T_i$ nonconstant. (iii) On $T_i$ the waveforms in magnetic time are translates, $dt=d\tilde\tau/F$. $\tau_q$ is the common least period, because $P$ acts freely on $c_i$. (iv) The planar lemma applies to the analytic functions $dG(X_{ij})$ and $d\tau_q(X_{ij})$, which are defined through $\Gamma$. (v) $\{G=0\}$ is $\{0\}$ near $0$ by the conic structure. There are no critical arcs (curve selection; $G$ would be $0$ on one). Poincaré–Hopf gives one circle per small level. For any $q\ge2$, $D\cap D_{t_i}$ is a disc by Riemann–Hurwitz ($\chi=q-(q-1)$). | Wording only: l. 65 "for $q=2$" should read "for every $q\ge2$". |
| 3 | **Lemma 2, (W) for $G$** (§2) | **ACCEPTED** | $L_B\beta=c\beta$ and $L_BdG=0$ give $B\varphi=c\varphi$, so $[B,u]=0$. $\nabla\times(B\times u)=B\operatorname{div}u+[u,B]$ gives $\operatorname{div}u=0$. $L_u\alpha=\lambda\,dG+dC$ and $L_uB=0$ give $u(F)=(L_ug)(B,B)=B(C)$. $u\in N$ gives $u(F)=0$. Off $\Gamma$, $Z_\parallel$ is empty (because $\{G=0\}=\Gamma$), so $Z'\setminus\Gamma=Z_1\setminus\Gamma$. | — |
| 4 | **Theorem B** (§3): (a) (E) $=-\varphi^2dC\wedge dG$; (b) on $T_i$, $C$ has one sign and $ds=\epsilon_i(A_i/w_i)\,dG/C$; (c) the converse on one level | **ACCEPTED** | (a) is two lines of algebra, given $a=\varphi C$, $\beta=\varphi\,dG$. (b) $K_i=hu$ with $h=w_i\,ds/dG$ smooth and nonvanishing on all of $T_i$, so $u$ extends over $T_i\cap Z_1$ and $C=A_i/h$. (c) $\alpha|_T$ and $\gamma_s$ are closed and $\alpha\wedge\gamma_s\ne0$. $K=u/C$ has constant pairings, $K(F)=0$, and $F$ is nonconstant, so $K$ is rational. | — |
| 5 | (E) $\iff$ $ds\propto dG$ on infinitely many $T_i$ (§3) | **ACCEPTED** | By (b), $C$ is then constant on those $T_i$. Then the analytic form (E) vanishes on them (on $T_i\cap Z_1$ because $a=\beta=0$ there), and the planar lemma gives (E) $\equiv0$. | — |
| 6 | **Prop. 4, converse** (§4) | **ACCEPTED** | Construction: on each band, $\partial_GS=1-(1-d_i)(\chi_*+t\chi_*')\ge d_i$, because only $\chi_*+t\chi_*'\le1$ matters. $|S-g_i|<\varepsilon_i$ on band $i$, $S=g_i$ exactly on $T_i$, and $dS=d_i\,dG\propto dG/C$ there. $S$ is defined on the orbit space, so it is $P$-invariant. Theorem B(c) then gives QS, and $u\nparallel B$ gives non-resonance. No symmetry: a Killing $V$ with $[V,B]=0$ has $V(F)=0$ and $V\in N$, so $V=\mu u$. $L_V\alpha=0$, so $u/C=V/\alpha(V)$ is divergence-free. Flatness: the M180 axis-jet argument, which I re-derived (Rolle along rays gives zero jets of $q\beta-D\,ds$ and $(D\,d(aq)-aq\,dD)\wedge ds$; $q^2(\mathrm E)=aq\,d(q\beta)-d(aq)\wedge q\beta$; real power series form a domain, and $q$ has nonzero jet when $ds$ does). | Remark: $Z'$ is superfluous in the hypotheses (l. 147–148, 165). For (W) data, $u\nparallel B$ off $\Gamma$ because $B\times u=\nabla G\ne0$. |
| 7 | **Waveform-chart form**: "(E) iff $\sigma$ radial in the waveform chart" (§5, result.md row 7) | **rejected as stated** | The chart depends on the section, and $\sigma$'s angular part is gauge. See Errors 1. Correct statement: (E) $\iff$ $\alpha(R)/\sigma$ is radial, with $\alpha(R)=B\cdot R$. Equivalently, (E) $\iff$ $\sigma$ is radial in a *covariant* section (one with $B\cdot R$ radial), which exists in rank two. [review/gauge.txt](review/gauge.txt) checks the transformation law. The formula $u=(2\Psi'/\sigma)R$ is correct in every gauge. | — |
| 8 | **(W\*) as PDE system (I)–(III); counting; "(E) not forced through order 2"** (§5, row 8) | (I)–(III): **accepted in outline**. "(E) $\iff\rho$ radial": **rejected**. "Not forced through order 2": **CLAIM, holds with the corrected invariant** | (I) is $\lvert B\rvert=\Phi$. I re-derived (II): $(d\alpha)_{tj}=cX_{tt}\cdot X_j-\partial_j\Phi^2/(2c)$. (III) is $\partial_t(c\rho)=0$. The linear coefficient $\delta_0$ of $\rho$ is gauge: a linear section change sets it to $0$ (gauge.txt (4)). The invariant $Q=X_t\cdot RX/\rho=C/(2\Psi')$ has a degree-1 part that involves first-order data only through $X_t\cdot RX$, and $f_B$ through $\rho_1$ with coefficient $2\bar e_N/(\nu\rho_0^2)\ne0$ ([review/order2_invariant.txt](review/order2_invariant.txt)). So at fixed first-order data, $Q_1$ moves with $f_B,h_B$, which enter no other equation of order $\le2$ (order2.txt, reproduced). | Solvability of the remaining order-$\le2$ equations, as the lane says. The counting is heuristic. |
| 9 | **Theorem A(1):** $\kappa$ has a zero iff the core history has rank one (rank_one.md) | **ACCEPTED** | ⇒: part 4, accepted. ⇐ for $P=-I$: antiperiodicity. ⇐ for $P=I$: the lane's oscillation argument; also simply, equal means of translates force $\hat c_0=0$. | — |
| 10a | $P=\pm I$; $c=c_0\cos(nt+\theta_0)$ ($n$ odd for $P=-I$) | **ACCEPTED** | Winding equals local degree $\in\{0,\pm1\}$ for each $z_k$. $\Delta\varphi\ne0$ because $m\ne0$. Then $k\lvert\Delta\varphi\rvert=2\pi$ for every nonzero mode. Step 4 uses $\hat c_0=0$ tacitly (row 9 supplies it). | — |
| 10b | Odd $d\ge3$; $G$-levels $=\lvert z\rvert$-levels (normal form $X^2+Y^{2d}$); needles of width $\asymp R^d$; $r_i=O(R_i^d)$ | **ACCEPTED** | X140 normal form. Width on other sections: the image of a needle under $\Phi^Y_t$ stays within $O(R^d)$ of a curve through $\Gamma(t)$. | — |
| 10c | "$z$ is a homeomorphism, analytically invertible off 0" (2(b), step 6) | **CLAIM (gap)** | "$\varphi$ affine in the Boozer orbit coordinate" fails: a section change by $\tau$ shifts $\varphi$ by $\tau$. In circle time, $\varphi=\Theta(\chi)$ with $\Theta'\propto1/F$, so it is not affine even for a Boozer-straight section. Monotonicity on $c_i$ means that $c_i$ is transverse to $K_i$, and nothing shown gives that. | A proof that $V_{1,y}$ has one sign off $0$ for a normal section, or a counter-model. |
| 10d | Winding once, class $n$ meridians $+$ one fibre | **ACCEPTED** | — | — |
| 10e | (R1)–(R3) | **ACCEPTED** | I re-derived the transport by hand: the $k_sv_t$ terms cancel, $A_{12}=-\tau$ from $v_1\equiv0$ on $\ker\lambda$, and $\beta=e^{-\int a}$. check_model.py reproduces. | — |
| 10f | (R4) $\beta''=\beta\tau^2$, $(\beta^2\tau)'=0$ at zeros | **accepted in outline, with the referee's repair** | (R4a) needs only $V_{1,yy}(0)=0$, which follows from $d\ge3$. (R4b) needs $V_{1,xy}(0)=0$ for a section normal to $\Gamma$, so that the transported $\ker\lambda$ is $\beta e_2$ with no tangential part ($v_t'=2k_sv_1=0$). The lane's reason (strict sign of $V_{1,y}$) is the gap of 10c. Repair: $u^t=2\Psi'V_{1,y}/(n\sigma_0)$, so at the waist $(\pm w,0)$ of a level, $C=\pm\kappa_1 aw+O(w^2)$ with $a=V_{1,xy}(0)$ and $\kappa_1>0$. Theorem B(b) gives one sign, so $a=0$ ([review/sign_check.txt](review/sign_check.txt)). With a tilted section, $a\ne0$ and the tangential part compensate each other, so (R4b) is intrinsic. | A second reader of the repair. |
| 11 | Planar wavy circles pass (R1)–(R4) with $\lambda_0=0$ | **numerical (float64)** | Reproduces identically. | — |
| — | Rank-two remark (§5): $K_\alpha=X/a$ analytic through $\Gamma$; $K'$; (E) $\iff\partial_{\theta_2}\rho=0$ in $T^2$-coordinates | **accepted in outline** | The lattice argument gives a constant $K_\alpha$-direction, because $F$ is nonconstant on every small level ($G>0$). The $T^2$-coordinates are canonical up to $\theta_j\mapsto\theta_j+h_j(G)$, so this form of (E) is gauge-free. Not checked: "$\lambda\rho=h(G)+\partial_{\theta_2}g_{1G}$". | — |

**Reproduction.** Each command was run as `SW_CORES=0-1 SW_THREADS=1 swarm/sw run M301 swarm/M301/review/<script>.py`.
- On copies of the lane's scripts: `check_model.py` 1.5 s, `order2.py` 2.4 s, `planar_axis.py` 1.7 s. All three reproduce the committed logs line for line ([review/](review/)`*_rerun.txt`).
- My own scripts: [gauge.py](review/gauge.py) (sympy, plus 60-digit evaluation at rational points of an arbitrary embedding), [sign_check.py](review/sign_check.py) and [order2_invariant.py](review/order2_invariant.py). Each ends `ALL OK`, in under 10 s.

## Errors and overstatements

1. **reduction.md l. 207–215; result.md l. 30, 49–50, 57, 65; NOTES.md l. 33.** The text says "$R$ … commutes with $B$ and
   preserves $|B|$, so $R$ is a constant multiple of $K'$. Hence $\alpha(R)=A(|z|)$", and concludes "(E) iff $\sigma$
   is radial in the waveform chart".
   - **Why the step fails.** Two circle actions with the same orbits, both commuting with $B$, can differ by a factor
     $f$ that is $B$-invariant but not constant on levels. The period stays the same for any such $f$, because every
     orbit covers $T/B$ the same way.
   - **Section dependence.** The waveform chart depends on the section. Moving $D$ by a $Y$-time $\tau(\xi)$ gives
     $t'=t-\tau$ and $z'=e^{i\nu\tau}z$. Then
     $$R'=\frac{R}{1+\nu\tau_\vartheta},\qquad \sigma'=\frac{\sigma}{1+\nu\tau_\vartheta},\qquad
     \alpha(R')=\frac{\alpha(R)}{1+\nu\tau_\vartheta},$$
     and $u$ and $C$ are unchanged ([review/gauge.txt](review/gauge.txt)).
   - In rank two, a $\tau$ with zero angular mean makes $\sigma$ radial for every field. So "$\sigma$ radial" carries
     no information.
   - **Example.** Take an axisymmetric field with closed lines and the poloidal half-plane as section. Then
     $R=(Y^\varphi(\xi)/m)\,\partial_\varphi$, where $Y^\varphi$ is evaluated at the base point, and so is proportional
     to $1/R_{\rm cyl}^2$ there. In that chart $\sigma\propto1/R_{\rm cyl}^2$ is not radial, while (E) holds.
   - **Correct statement.** (E) $\iff$ $\alpha(R)/\sigma$ is radial, that is $C=2\Psi'\alpha(R)/\sigma$ is a flux
     function. Equivalently, (E) $\iff$ the section that makes $\sigma$ radial (the "volume gauge") also makes $B\cdot R$
     radial (the "covariant gauge"). Both gauges exist in rank two.
   - The selection fixes $ds\propto\sigma\,dG/\alpha(R)$, not $ds\propto\sigma\,dG$ (l. 212–213).
   - X140 is not affected. Its remark (flat.md l. 164–167) is in potential time on the potential section, which is
     canonical, and it asserts no equivalence.
2. **reduction.md l. 221, 227, 236–248; result.md l. 31, 94; NOTES.md l. 33.** The text says "(E) $\iff\rho$ radial" and
   "(E) needs $\delta_0=0$". Both are false for the same reason: $\delta_0$ is set to any value by a linear section
   change (gauge.txt (4)). The conclusion "(E) is not forced through second order" is nevertheless right, with the
   invariant $Q=X_t\cdot(RX)/\rho$:
   - $Q_1$ depends on first-order data through $X_t\cdot RX$;
   - it depends on $f_B$ through $\rho_1$, with coefficient $2\bar e_N/(\nu\rho_0^2)$;
   - $f_B$ and $h_B$ enter no other equation of order $\le2$.
   See [review/order2_invariant.txt](review/order2_invariant.txt).
3. **rank_one.md l. 26, 101–104, 118; result.md l. 40.** These claim that $z$ is a homeomorphism and that $V_{1,y}$ has
   strict sign off $0$. Both are not established (verdict 10c). Correct statement:
   - $z$ is analytic, has local degree $\pm1$, and its modulus has the normal form $X^2+Y^{2d}$;
   - $V_{1,xy}(0)=0=V_{1,yy}(0)$ for a section normal to $\Gamma$ at $x_0$ (verdict 10f);
   - whether $V_{1,y}$ has one sign at higher order is open.

   The X140 analogue uses the exact angular derivative on potential sections, which the force-free case lacks.
4. **rank_one.md l. 136; result.md l. 78; NOTES.md "Dead ends".** These say that the sign of $C$ "gives only
   inequalities for odd $d$". At leading order the sign gives one equality, $V_{1,xy}(0)=0$ in the normal section. The
   inequalities (semidefiniteness of the quadratic part of $C$) start at the next order.
5. **result.md l. 52–53; reduction.md l. 189–191.** These place `d26e56f8` in "the branch $u\ne0$, $|B|$ constant on
   the axis (case (i) of `d062b43e`)". That is true in rank two only.
   - In rank one, $\bar u(0)=0$ (Hamiltonian of $G$ at its critical point) and $u^t(0)=2\Psi'J(0)/(n\sigma_0)=0$
     ($J=\det dz$ vanishes in rank one). So $u=0$ and $C=0$ on $\Gamma$.
   - $\operatorname{Hess}G=2\Psi'(0)\lvert dz(0)\rvert^2$ has rank one, so the label is degenerate. This case is
     outside `d062b43e`, which assumes a definite label Hessian.
6. **Minor.**
   - reduction.md l. 65: "for $q=2$" should read "for every $q\ge2$".
   - l. 136: $f\propto C$ should read $f\propto1/C$.
   - Prop. 4: $Z'$ is not needed.
   - rank_one.md 2(a), step 4: needs $\hat c_0=0$ (verdict 9).

## Relation to the graph

- **`d26e56f8` (open). New result: a reduction, not a resolution.** Proposed text for an evidence entry, proved |
  ACCEPTED:

  > *Reduction to weak quasisymmetry (M301).* Setting of `d26e56f8` at constant pressure with all lines closed, with
  > non-resonant selected tori $T_i$ of nonconstant strength.
  > - $G=\int_0^{\tau_q}(B\cdot\nabla F)^2dt$ is analytic and $B$-invariant, with a strict isolated minimum on
  >   $\Gamma$. Here $\tau_q$ is the period of the circle action of the closed lines.
  > - Its small levels are nested tori, and every $T_i$ is one of them.
  > - Off $\Gamma$ and the analytic set $Z'$ where all $X_{ij}\parallel B$, put $u=X_{ij}/\varphi_{ij}$ (from
  >   $\beta_{ij}=\varphi_{ij}dG$). Then $B\times u=\nabla G$, $\operatorname{div}u=0$, $u(|B|)=0$ and $[u,B]=0$, and
  >   $C=B\cdot u$ is $B$-invariant.
  > - $(\mathrm E)=-\varphi_{ij}^2\,dC\wedge dG$. Hence (E) $\iff$ $C=C(G)$ $\iff$ $ds\propto dG$ on infinitely many
  >   $T_i$.
  > - The selection itself is equivalent to $ds\propto dG/C$, with a constant factor, on each $T_i$.
  > - Conversely, let an analytic force-free field have all lines closed near an embedded closed line, be weakly QS for
  >   an analytic $G$ with a strict minimum there, and have $C\ne0$ and nonconstant $|B|$ on a sequence of levels. Then
  >   it carries a smooth label, flat at the line, for which those levels are Boozer QS. If $C\ne C(G)$, (E) fails, no
  >   Euclidean Killing field commutes with $B$, and every $C^\infty$ defining label of that foliation is flat.
  > - So in this case `d26e56f8` is equivalent to (W\*) below. The flat-label hypothesis is automatic once (E) fails.
  >
  > Files: `swarm/M301/reduction.md` §§1–4. Verdicts: `swarm/M301/REVIEW.md`, verdicts 2–6.

- **New open fact (W\*)**, tagged with the "(W) on closed-line surfaces" topic and `d26e56f8`.
  - *Statement.* Let $B$ be real-analytic, nonvanishing and force-free, with all lines closed near an embedded closed
    field line. Let it be weakly QS for an analytic label $G$ with a strict minimum on the line. Suppose $|B|$ is
    nonconstant and $B\cdot u\ne0$ on a sequence of levels. Must $B\cdot u$ be a function of $G$?
  - *Consequences.* "Yes" closes `d26e56f8` at constant pressure with all lines closed. "No" gives an analytic, locally
    non-symmetric, closed-line force-free (W) field near an axis. Its $G$-levels are nested tori, and infinitely many
    of them are Boozer QS for a flat label. That is a (W)-only example of the kind `PROBLEM_STATEMENT.md` calls "of real
    interest".
  - *Vacuum.* At $\lambda\equiv0$ the question is in substance `719ec79c`, through X140 (54)/(5) and `18a60bf8`. I did
    not match the hypotheses exactly.
  - *Invariant.* The free datum is the non-radial part of $C$. It is not the non-radial part of $\sigma$ or $\rho$ in an
    arbitrary waveform chart.
- **Rank one (attach to `d26e56f8`, with the addendum's (D)).** Proposed text, proved | ACCEPTED except where marked:

  > In `d26e56f8`'s setting with all lines closed:
  > - the axis curvature has a zero iff the core history has rank one;
  > - then $P=\pm\mathrm{id}$, the transported curvature is $c_0\cos(nt+\theta_0)$ ($n$ odd for $P=-\mathrm{id}$), and
  >   the zeros are simple, equally spaced and alternate in sign;
  > - the selected tori are needles of odd order $d\ge3$, with $r_i=O(R_i^d)$;
  > - the generator class is $n$ meridians plus one fibre;
  > - the axis satisfies (R1)–(R3), and (R4) (accepted in outline, with the referee's sign repair).
  >
  > That $z$ is a homeomorphism is CLAIM.
  >
  > Referee CLAIM: rank one holds iff the canonical generator vanishes on $\Gamma$ ($C|_\Gamma=0$, $\operatorname{Hess}G$
  > of rank one). Rank two holds iff $C|_\Gamma\ne0$, which is branch (i) of `d062b43e` with $G$ as label.
  >
  > Files: `swarm/M301/rank_one.md`, `swarm/M301/REVIEW.md`, verdicts 9–10.

- **`d062b43e`, `7a162f01`.** No conflict. Rank two is branch (i), with the label $G$ in place of $p$. The X76 proof
  uses only the weak equations, so this is legitimate. Rank one lies outside these facts, because the label Hessian is
  degenerate.
- **The M180 axis-jet extension** (the CLAIM in `d26e56f8`, "axis with a label of nonzero finite jet"). I re-derived the
  axis part (verdict 6). It can be recorded as accepted in outline for the axis case. I did not check the regular-limit
  part.
- **`18a60bf8`, X140 flat.md §1.** M301 §§1–4 is the force-free analogue, and it is intrinsic: the canonical $G$ needs no
  section and no potential. The §5 transfer of the vacuum chart is where the analogy breaks (Errors 1).

## Open questions

1. **(W\*)** as stated above.
2. **Gauge-invariant overdetermination.** In the formal (W\*) system, does order 3 or 4 force the non-radial part of
   $C=2\Psi'X_t\cdot RX/\rho$ to vanish? This can be posed in rank two with $P=I$ (the first case), in rank two with
   $P$ of order $q\le3$, or in rank one with the normal form.
3. **Degenerate axis filter.** Can X76's filter exclude rank one? The setting is $u=0$ on $\Gamma$, $|B|$ constant there,
   and a label $G\sim X^2+Y^{2d}$ whose Hessian has rank one. The rank-two Hessian is what makes X76's corollary work,
   and here it fails at first order exactly as the normal form allows.
4. **Homeomorphism in rank one.** For a normal section, does $V_{1,y}$ have one sign on the punctured disc? Equivalently:
   are the section circles $c_i$ transverse to $K_i$?
5. **Return orders in rank two.** Force-free analogue of X140 §2. Is $q\ge4$ excluded, and is it excluded in terms of
   the invariant $C$?

## What it answers

- **Question B: answered negatively.** The selection cannot give (E). The exact free datum is the oscillation of
  $C=B\cdot u$ along the canonical levels. The lane says it is "the angular part of the flux density"; the correct
  invariant is $C$. This is what the brief asked for in the "if it fails" branch.
- **Question A: partly answered.** Curvature zeros are exactly rank one. Rank one has a rigid normal form. No exclusion
  is found, and none follows from the axis tests.
- **Premise check.** The brief asked the right question. The lane shows that `d26e56f8`'s flat-label framing is not a
  separate restriction, so `d26e56f8` should be restated as (W\*) for this case. The round's aim (R25, formalization) is
  not touched; the lane was off-aim with the user's leave.
- **What follows if the results hold.** Analytic constant-pressure all-closed selections at an axis are now one
  question, (W\*). Its $\lambda\equiv0$ case is the vacuum question `719ec79c` in substance.
  - "Yes" for all $\lambda$ closes `d26e56f8` at constant pressure with all lines closed, vacuum included. With the
    M180 referee extension (CLAIM) for regular limits inside $Z$, the constant-pressure all-closed part of `90812a34`
    would then hold for accumulation anywhere in a compact subsolid, the axis included. Only smooth fields would remain,
    where nothing here applies.
  - "No" does not answer the main problem, because QS holds only on the $T_i$ of a non-analytic foliation. It would
    refute the expected "rotation" answer of `d26e56f8` and give a (W) example.

## Tools and techniques

- **The canonical label $G=\int(B\cdot\nabla F)^2dt$.** It is the Dirichlet energy of the waveform over one period. It
  applies to any analytic closed-line problem with selected tori (waveforms translate on each), and it turns a sequence
  of selections into (W) on a neighbourhood. In vacuum it gives a section-free label that may simplify X140's
  potential-section arguments for `719ec79c` (not checked).
- **Gauge structure of waveform charts.** Under a change of section, $R$, $\sigma$ and $\alpha(R)$ scale by
  $1/(1+\nu\tau_\vartheta)$ and $C$ is invariant ([gauge.py](review/gauge.py)). Every future near-axis expansion in this
  setting must fix a gauge or track $C$. Natural choices:
  - the volume gauge ($\rho$ radial);
  - the covariant gauge ($B\cdot R$ radial);
  - in rank two, the $T^2$-coordinates of $(Y,\tau u)$. Both actions there preserve volume, so $\rho=\rho(G)$, and
    (E) $\iff$ $B\cdot(\tau u)$ is radial.
- **Sign of $B\cdot u$ on needles.** The constant sign of $C$ on each selected torus (Theorem B(b)) is a source of
  equalities at leading order, not only inequalities.

## Important

1. **Do not launch M301's next step 1 as written.** "Does overdetermination force $\rho_1=0$ or higher non-radial terms
   of $\rho$ to vanish?" computes a gauge artefact: $\rho_1$ can be set to $0$ by a choice of section. The target must
   be the non-radial part of $C=2\Psi'X_t\cdot RX/\rho$, or of $\rho$ in a covariant gauge, or of $B\cdot K$ in the
   $T^2$-gauge.
2. **Do not merge reduction.md §5's "(E) iff $\sigma$ radial" or "(E) iff $\rho$ radial" into `d26e56f8` or any new
   fact.** Use the invariant form of Errors 1–2.
3. The core reduction (verdicts 2–6) is sound and ready to merge as above.

## Next steps

1. **A lane on the gauge-invariant (W\*) jets (re-brief of M301's next step 1).**
   - Rank two, $P=I$, waveform coordinates in the covariant gauge (or the volume gauge, tracking $B\cdot R$).
   - Expand (I)–(III) to degree 4 with Fourier-truncated periodic coefficients, and write the Fredholm conditions for
     $C_1,C_2,\dots$.
   - Run first at $\lambda\equiv0$ and compare with X140 §2. In potential time, X140 needs a non-radial $J_z$ term of
     degree $\le3$ and excludes $q\ge4$. This is a consistency test of the formalism, and it addresses `719ec79c`'s
     "order three" question.
   - Then $\lambda_0\ne0$.
   - Workstation scale: sympy/flint jets as in X1/X14. Exact over $\mathbb Q$ on finite truncations.
2. **A short lane or referee task on the degenerate axis filter** (open question 3). Second-order X76-type identities at
   a rank-one axis, using $u=0$ on $\Gamma$, $C|_\Gamma=0$ and the needle normal form.
3. **Graph merge** with the texts above. Add (W\*) as an open fact. Add the rank-one dichotomy to the addendum's (D).
   Correct the framing of `d26e56f8`.

## Rules

None to flag.
