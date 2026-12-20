# M301 result: selected tori at a flat axis (constant pressure, all lines closed)

All results are **CLAIM** (complete written arguments, internally checked only, not refereed). Algebra marked
"exact" is checked by sympy scripts in this directory.

## Most important

**In (S), a proof of (E) cannot come from the selection, and `d26e56f8` (constant pressure, all closed) is equivalent
to a rigidity question for weakly quasisymmetric (W) force-free fields.** The given label and its flatness play no
role.
- **The selection reduces to (W).** The field always carries a canonical analytic label $G$ whose levels contain every
  selected torus. It is weakly QS for $G$ on a whole neighbourhood of the axis. The selection then only fixes the
  given label's spacing on the $T_i$.
- **What (E) is.** (E) is a property of the field alone: $B\cdot u$ must be a flux function, where $u$ is the (W)
  generator.
- **Converse.** Every (W) field of this kind admits a smooth label for which any chosen sequence of $G$-levels is
  Boozer QS. Such a label is automatically flat at the axis when (E) fails.
- **Origin.** This is the constant-pressure analogue of X140's vacuum reduction (flat.md §1).

## Results

| # | Statement | Evidence | File |
|---|---|---|---|
| 1 | Brief's observations 1–3 are correct. Obs. 1 is M180 §9 item 1; $\beta\wedge d\beta=0$ needs only $r\le2$. Obs. 3 = addendum (D). | argument | [reduction.md](reduction.md) §0 |
| 2 | **Canonical label.** $G=\oint(B\cdot\nabla F)^2dt$ (one return period) is analytic, $B$-invariant, has a strict isolated minimum on $\Gamma$ and $dG(X_{ij})\equiv0$. Its small levels are nested tori, and every selected $T_i$ is a level. | CLAIM | reduction.md §1 |
| 3 | **(W) for $G$.** $u=X/\varphi$ satisfies $B\times u=\nabla G$, $\operatorname{div}u=0$, $u(F)=0$, $[u,B]=0$. At constant pressure $u(F)=B(C)$, $C=B\cdot u$. | CLAIM | reduction.md §2 |
| 4 | **Theorem B.** $(\mathrm E)=-\varphi^2\,dC\wedge dG$. So (E) $\iff C=C(G)\iff\operatorname{div}(X/a)=0\iff$ Boozer QS on all $G$-levels. The selection says only $ds\propto dG/C$ on each $T_i$. | CLAIM | reduction.md §3 |
| 5 | **Equivalent condition on the $T_i$.** (E) holds iff the $T_i$ are also QS for the canonical label $G$, i.e. $ds\propto dG$ on infinitely many $T_i$. | CLAIM | reduction.md §3 |
| 6 | **Converse (Prop. 4).** Every analytic force-free all-closed (W) field with $C\ne0$ and nonconstant $|B|$ on a sequence of levels realizes (S) with a constructed label. If $C\ne C(G)$: (E) fails, there is no rotation symmetry, and every $C^\infty$ label of that foliation is flat. | CLAIM | reduction.md §4 |
| 7 | **Waveform-chart form.** $u=(2\Psi'/\sigma)R$ with $R=\nu^{-1}\partial_t-\partial_{\arg z}$. **(E) iff the flux density $\sigma$ is radial in the waveform chart $z$.** | CLAIM | reduction.md §5 |
| 8 | **(W\*) as a PDE system** (I)–(III) for the embedding $X(t,z)$. It is overdetermined by $k-2$ functions at degree $k\ge3$. **(E) is not forced through second order:** the linear flux-density coefficient is a free constant there. | bookkeeping exact ([order2.txt](order2.txt)); rest by hand | reduction.md §5 |
| 9 | **Theorem A(1). A curvature zero exists iff the core history has rank one.** Rank one forces the transported curvature to be antiperiodic; rank two excludes zeros (part 4). | CLAIM | [rank_one.md](rank_one.md) |
| 10 | **Rank-one normal form.** See the list below. | CLAIM; algebra exact ([check_model.txt](check_model.txt)) | rank_one.md |
| 11 | **No contradiction at the order of (R1)–(R4).** Planar "wavy circles" $k_s=\cos(\omega\ell)(\alpha+\gamma\cos\omega\ell)$ pass them with $\lambda_0=0$. | numerical (float64 samples) | [planar_axis.txt](planar_axis.txt) |

The rank-one normal form of row 10:
- $P=\pm I$;
- $c(t)=c_0\cos(nt+\theta_0)$ ($n$ odd if $P=-I$), so the zeros of $\kappa$ are simple, equally spaced in arclength,
  with alternating sign;
- waveform mode $z=e^{i\theta}(x+iV_1)$ with $V_1(0,y)\sim cy^d$, $d$ odd $\ge3$, and $z$ a homeomorphism;
- the tori are needles of width $R^d$, so $r_i=O(R_i^3)$ at least;
- the phase winds once per level, and the class of $K_i$ is $n$ meridians plus one fibre;
- axis tests (R1)–(R4): $k_s=c\beta$; the normal block of $DB$ is $(-x,-\tau;\lambda_0-\tau,x)$; the return condition
  is $\oint(\lambda_0-2\tau)\beta^{-2}=0$; at each zero, $\beta''=\beta\tau^2$ and $(\beta^2\tau)'=0$. The last pair
  is the vacuum (56) unchanged.

## What this says about the structure

- **Question B.** (E) is a first-order transverse property of the **field**, the angular part of the flux density in
  the waveform chart. The selection constrains only the **given foliation** on the $T_i$. So the flat-label framing
  of `d26e56f8` is misleading: flatness follows from the failure of (E) and is not a separate restriction.
  `d26e56f8` (constant pressure, all closed) is the (W) rigidity problem near an axis in the branch $u\ne0$, $|B|$
  constant on the axis (case (i) of `d062b43e`, at constant pressure). An example would be an analytic non-symmetric
  equilibrium with infinitely many Boozer-QS tori accumulating at its axis.
- **Heuristic.** The system (I)–(III) is overdetermined from third order, like Garren–Boozer. So (W\*) is plausibly
  of the same difficulty as the angular-filling rigidity (`9bf982ee`), with one free two-dimensional function more,
  the density $\rho$.
- **Question A.** "Curvature zero" and "rank one" are the same case. Rank one has a rigid normal form, identical to
  the vacuum one with $\lambda_0$ entering only the return condition. No obstruction appears through the axis tests.
  The brief's heuristic "pinching beyond $O(R^2)$" is confirmed (width $R^d$, $d\ge3$ odd); "to every order" is false.

**Where a counterexample to `d26e56f8` can live** (the brief's "say which"). B is not obtainable from the selection,
so (E) is the open point. A counterexample needs:
- a force-free analytic all-closed field near an axis, (W) for its canonical $G$, with $B\cdot u$ not a flux function
  (equivalently, non-radial flux density in the waveform chart);
- such a field automatically has no continuous Euclidean symmetry (reduction.md Prop. 4);
- it may have rank one, with the normal form of rank_one.md, or rank two.

For the other settings:
- **Inside $Z$.** As before (90812a34).
- **Vacuum.** `719ec79c`, with the same structure (X140 flat.md).
- **Smooth, non-analytic fields.** Nothing here applies: the planar lemma fails, $G$ is only smooth, and the $T_i$
  need not lie in one foliation of nested tori. Selections alone then constrain only one torus at a time.

## What failed, with scope

- **No proof of A.** Nothing up to the axis tests (R1)–(R4) excludes rank one. A sign argument for $C=B\cdot u$ on
  the needles excludes even $d$ (equivalent to $m\ne0$), but for odd $d$ it gives only inequalities on low-order
  coefficients of $C$. Not pursued further.
- **No proof or counterexample for (W\*).**
  - Force-freeness in $T^2$ coordinates gives only $\lambda\rho=h(G)+\partial_{\theta_2}g_{1G}$, no constraint on
    $\partial_{\theta_2}\rho$.
  - Flatness of the metric is the only remaining source, and through second order it leaves $\rho_1$ free.
  - Scope: rank two, $P=I$, formal expansion through degree 2, conditional on solvability of the remaining
    first- and second-order equations (a Riccati equation of Garren–Boozer type).

## Unfinished runs, pending requests

None. All scripts finished (check_model.py, order2.py, planar_axis.py). No cluster requests.

## Next steps

1. **Third and fourth order of (I)–(III).** (rank two, $P=I$, also rank one with the normal form of rank_one.md.)
   - Does overdetermination force $\rho_1=0$ or higher non-radial terms of $\rho$ to vanish?
   - This is the decisive computation for `d26e56f8` here. Formal series in $\xi,\bar\xi$ with periodic coefficient
     functions along the axis: write the solvability (Fredholm) conditions at each order, e.g. on Fourier-truncated
     axes as in the X1/X14 jet systems.
   - About 1–2 lane-days, workstation scale first; then the cluster for validated zeros or a unit ideal on finite
     truncations.
2. **Reuse vacuum machinery.** Port X140 §2–3 (M145 level-five hierarchy) to force-free. In vacuum it excluded return
   orders $q\ge4$ in rank two and improper symmetric axes. The force-free version would need a force-free
   hierarchy; none is in the graph.
3. **Graph.** Attach Theorem B, Prop. 4 and the equivalence to `d26e56f8`, and the rank-one dichotomy to the
   addendum's (D). Both need a referee.

## Rules

None to flag. One remark: the brief says the user allowed off-aim lanes "until 13:00" while the lane deadline is
15:06. I finished the main write-up before 13:00 and used the rest for optional checks.
