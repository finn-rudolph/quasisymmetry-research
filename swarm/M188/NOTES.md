STATUS 22:44 | now: all runs finished (T1 re-run, flat2, nomirror, flat_check); result.md filled | since last: Prop 8 confirmed numerically (flat2); N_f=2 paraboloids: identity return, no planar level disk for generic phase (no mirror); flat return formula checked; found [b640a3af] makes T1/T2 confirmations only | next: review of result.md, possibly one more piece of theory, final sync before 00:30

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
4. **T1** (`web_test1.py`, output `web_test1.txt`): for $\iota=j/q$ members, $T=\oint dl/|B|$ is a function of the
   label, strictly monotone, so any candidate section for any filling is a label circle; on label circles
   $\max F$ along the line varies. No nonresonant QS torus (numerical, float64).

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
   not a limit of the $\mathbb R^3$ problem at fixed period number (scope in proof.md §8 remark 7).

9. **Found late (22:35): [b640a3af] (X146, proved, accepted) already excludes every angular QS torus for any filling
   in the undeformed charts of the web family**, and [a712a9f3] gives the transform of all paraboloids
   (zero for $N_f>1$). So T1 and T2 are numerical confirmations of an accepted theorem, not new results. I had read
   [2e5d241d] too quickly: its last evidence item cites X146. Lesson: follow the `depends_on` links of a fact before
   planning runs on its family.
10. **`nomirror.py`**: paraboloids with $N_f=2$ have identity return; test whether any level disk is planar (Lemma 2
    says a mirror needs that).

## Dead ends
- A functional $A_g$ with no interior critical point in general: none ($\Delta\log|\nabla\Phi|$ has no sign in 3D).
- The first status of T1 used a normalization by the range of $F$ over the whole grid, which is dominated by the
  far corner for $\iota=1/2$. Re-run as `web_test1b.txt` with per-curve normalization.
- Rotation numbers printed for `p5` at large $\rho$ and for `p:4.0:0.8` in `web_test2.txt` are aliased (per-turn
  unwrapping; fixed in the script afterwards; only `e7` ran with the fixed estimator). Re-run planned.

## Wall-clock note
The first status time was wrong; real start 20:55, the clock runs slowly relative to the work, so check `date`.
