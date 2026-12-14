STATUS 23:22 | now: finished; all runs have exited; result.md complete | since last: last exploration batch ended 23:21 (table in result 5, inconclusive); cokernel structure and robustness of the many-period linearization (manyper_cok, manyper_rob); path redacted in twoharm.txt | next: return

# M188 notes

Started 2026-12-13 20:55. Deadline 2026-12-14 00:55.

## Working picture (not yet proofs)

- **Field-line chart.** With $P=\mathrm{id}$, $V\cong D\times S^1$ with coordinates $(a,t)$, $t=\Phi$,
  $\mu=\iota_B\mathrm{vol}$ basic on $D$. Euclidean metric $=dt^2/F+h_{ij}(a,t)\,da^ida^j$, $\det h=1/F$ in
  $\mu$-Darboux coordinates. A closed-line vacuum field is a flat metric of this form, periodic in $t$.
- **Transverse candidate, $P=\mathrm{id}$.** A circle $\Gamma\subset D$ and a degree-one $\alpha:\Gamma\to S^1$ with
  $F(a,t)=f(M\alpha(a)-N't)$, $N'=N-M\iota\in\mathbb Z\setminus0$. So all profiles on $\Gamma$ are translates and
  the phase winds $M\neq0$ times.

## Results so far

1. **Conical class excluded (internally checked, short).** $\Phi=\operatorname{Re}h(\zeta)$, $\zeta$ the
   stereographic coordinate of $x/|x|$ (radial projection, a harmonic morphism). Lines lie on spheres and on cones
   $\operatorname{Im}h=\Psi$; all close. $F=E(\Phi,\Psi)/r^2$. Nonresonant QS on a torus with section $\Gamma$ in
   the $(r,\Psi)$ plane gives $\max_tF=\max f$ on every line, so $r^2=E_{\max}(\Psi)/\max f$ on $\Gamma$: $\Gamma$
   would be a graph over $\Psi$, impossible for a closed curve. No Euclidean symmetry is needed for the argument;
   dilation is the symmetry used.

2. **proof.md** (internally checked): Lemma 1 field-line chart $X_t=X_u\times X_v$; Lemma 2 reversing isometries of
   $(V,\mathbf B)$ are mirrors (then $P=\mathrm{id}$ and (B) applies) or half-turns (no closure); Lemma 3 continuous
   similarity symmetry excludes all nonresonant QS tori; Lemma 4 = (A) with $\max F,\min F$; Proposition 5
   second-order return at $c\nabla\phi$.
3. **Exact finite-return fields with no mirror exist**: paraboloidal members of `refs/vacuum_nested_surfaces.tex`
   with rational constant $\iota=j/q$ (code `web.py`, checks `web_check.py`: div, curl, metric, label, $P^q=\mathrm{id}$
   to 1e-12). They are sums of two harmonic-morphism charts, not single-chart. So finite return does not force a
   mirror or a single-chart harmonic morphism.
4. **T1** (`web_test1.py`, outputs `web_test1.txt` (first normalization) and `web_test1b.txt`): for $\iota=j/q$
   members $T=\oint d\Phi/F$ is strictly monotone on rays, so a candidate section for any filling is a level curve
   of $T$; on those $\max F$ along the line varies by 1% to 5% of the amplitude or more. Superseded by [b640a3af]
   (item 9).

5. **T2** (`web_test2.py`, `web_test2.txt`, finished): paraboloidal $\iota=1/\sqrt5$ and $K'/K=4$, $u_0=0.8$;
   ellipsoidal reference member and the $\iota_0=\sqrt2/7$ member (sheared). On each of 24 label tori the local
   maxima of $F$ along one line (150 turns) have a spread of at least 4% (mostly above 50%) of the range of $F$ on
   the torus. A QS torus needs spread 0. Numerical, float64.
6. **Prop 5 checked** (`closure2.py`): prediction error $\propto\eta$; a no-mirror $\Phi_1$ with $\psi_2=0$ has
   $|P-\mathrm{id}|\propto\eta^3$.
7. **Lemma 6** (proof.md §6): at a sheared rational leaf the first normal jet of $P^q$ is the shear integral; it
   fixes the Boozer label; $P^q$ has a formal first integral to all orders. So no finite-order local obstruction for
   infinite return. **Lemma 7**: $\{F=\max\}$ lies where $S$ is concave along $\mathbf B$.
8. **Prop 8/9** (proof.md §8, found 22:10): for complex $\varphi$ with $(\Delta-k^2)\varphi=0$ and $J[\varphi]$
   harmonic, $J=0$ at every zero of $\varphi$ (two Gram minors in $\mathbb C^{1,1}$). Hence in the flat weak-field
   model a single-harmonic transverse profile on $\Gamma$ is incompatible with closure to second order. Model only:
   not a limit of the $\mathbb R^3$ problem at fixed period number (scope in proof.md §8 remark 6).

9. **Found late (22:35): [b640a3af] (X146, proved, accepted) already excludes every angular QS torus for any filling
   in the undeformed charts of the web family**, and [a712a9f3] gives the transform of all paraboloids
   (zero for $N_f>1$). So T1 and T2 are numerical confirmations of an accepted theorem, not new results. I had read
   [2e5d241d] too quickly: its last evidence item cites X146. Lesson: follow the `depends_on` links of a fact before
   planning runs on its family.
10. **`nomirror.py`**: paraboloids with $N_f=2$ have identity return; test whether any level disk is planar (Lemma 2
    says a mirror needs that). Result: closure to $10^{-11}$; for $\delta/K'\in\{0.13,0.25,0.37,0.5,0.75\}$ no
    planar level disk (defect $\ge7\times10^{-3}$); at $\delta=0,K'$ a planar one (defect $10^{-9}$). So identity
    return does not force a mirror.

11. **Prop 8 exact** (`gram_check.py`, sympy): the six Taylor equations of order $\le4$ at a zero are the stated
    Gram combinations and $\det_2+24\det_1=-60c(2c^2+3|\kappa|^2)$. `flat2.py` (float64): order $\le3$ solvable with
    $Q_{4,4}=-24c$; order 4 unsolvable unless $J(0)=0$. `flat_check.py`: flat return formula confirmed; the exotic
    solution $Ae^{kx}+iye^{-kx}$ has $P=\mathrm{id}+O(\eta^4)$.
12. **Many-period limit** (proof.md §9): per-period return is near the identity, so nested tori exist to all orders
    (Neishtadt, Benettin–Giorgilli). Exact integrability is beyond all orders there too.
    **Corrected at 23:15.** The first version (synced 22:48) had conditions 1–3 and claimed nonsymmetric
    solutions near the helical one. It missed condition 4: the period average of the strength at second order,
    $|\nabla\varphi|^2+x/\tilde R$ constant on $\Gamma$ (`avg_check.py` confirms the average formula). With it the
    problem is determined. See item 14.
13. **`twoharm.py`** (exploration of two harmonics in the flat model). Two designs were wrong and their runs are
    not used (`twoharm_v1.txt`): (v1) $|\varphi_1|=1$ imposed at separate points accepts totally real
    $\varphi_1$; (v2) closure on a fixed disk lets $\Gamma$ escape to large radius. I tried to stop both batches
    with `pkill` and believed I had; that was wrong. Each shell call has its own process namespace, so the command
    saw nothing (and once killed its own shell). The v1 batch ran all 18 runs; the v2 batch kept running next to
    the final batch, each of its runs using the script version on disk at its start. In the small-$\Gamma$ limit
    ($kr_0\to0$) the obstruction of Prop 8 weakens like a power of $kr_0$ (at $k=0$ the linear map $\varphi=w$ is a
    solution), so the mean radius must be held fixed for the residual to mean anything.
    Final batch (mean radius in $[0.8,1.1]/k$): end residuals $1.7$–$2.5\times10^{-2}$ (control, one harmonic),
    $3.1$–$3.7\times10^{-2}$ ($c_2=0.3$), $0.12$–$0.13$ ($c_2=1$); 17 of 18 runs stopped at the evaluation limit.
    Inconclusive; no sign of a solution.

14. **`manyper.py`** (linearization of the corrected many-period problem at the helical solution, numerical).
    Mode 1 kernel = translations; modes 2–4 invertible; the curvature forcing is not in the range (part outside
    $0.004$ to $0.5$ of the forcing, growing with $kr_0$, $M=1,2,3$). Nonlinear least squares converges at zero
    curvature and not at curvature $0.02$, $0.05$. So the straight helical torus does not continue to a bent one
    in this regime, to leading order. Linearized and numerical; the Lyapunov–Schmidt step is not written out.
15. **Pointwise Prop 8 fails for two harmonics** (`twoharm_exact.py`, sympy): $\varphi_{N'}=\sinh kx$,
    $\varphi_{2N'}=Ae^{2kx}+iye^{-2kx}$. An exclusion for several harmonics must use the boundary conditions.
16. **`swarm/sw` changed on disk at 23:14** while my last batch was running (not by me). Two wrapper calls printed
    a shell syntax error after their Python process had already written its result line.

## Dead ends
- A functional $A_g$ with no interior critical point in general: none ($\Delta\log|\nabla\Phi|$ has no sign in 3D).
- The first status of T1 used a normalization by the range of $F$ over the whole grid, which is dominated by the
  far corner for $\iota=1/2$. Re-run as `web_test1b.txt` with per-curve normalization.
- Rotation numbers printed for `p5` at large $\rho$ and for `p:4.0:0.8` in `web_test2.txt` are aliased (per-turn
  unwrapping; fixed in the script afterwards; only `e7` ran with the fixed estimator). Not re-run: [b640a3af] makes T2 a confirmation only.

## Wall-clock note
The first status time was wrong; real start 20:55, the clock runs slowly relative to the work, so check `date`.
