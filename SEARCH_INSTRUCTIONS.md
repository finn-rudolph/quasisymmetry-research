# Search brief: an exact quasisymmetric MHD equilibrium

Instructions for a future (AI) search. Status on 2026-11-12: **no solution is known**, here or in the
literature. Read `reports/quasisymmetry.tex` first; it is short and records what was tried and why it failed.

## Goal

Find a magnetic field $\mathbf B$ and a pressure $p$ on a solid torus in $\mathbb R^3$ such that

1. force balance holds exactly (`equations.tex`):
   ```math
   (\nabla\times\mathbf B)\times\mathbf B=\nabla p,\qquad \nabla\cdot\mathbf B=0 ;
   ```
2. the flux surfaces are continuously nested tori around one closed axis (level sets of a smooth $\psi$ with
   $\mathbf B\cdot\nabla\psi=0$; $\psi=p$ wherever $\nabla p\neq0$);
3. the field is quasisymmetric (next section), with $|\mathbf B|$ really varying on the surfaces;
4. there is no continuous Euclidean symmetry (not axisymmetric, helical or translation-invariant).

A proof that no such field exists would also settle the question. Approximate solutions (optimiser residuals
of $10^{-5}$) are known and do not count.

## Equations

Notation: $\mathbf J=\nabla\times\mathbf B$, $B=|\mathbf B|$. The standard definition is
$B=B(\psi,\,M\vartheta_B-N\varphi_B)$ in Boozer coordinates. For an equilibrium with $\nabla p\neq0$ the
following are equivalent to it and need no special coordinates:

```math
\begin{aligned}
&\text{symmetry field} && \exists\,\mathbf u:\quad \mathbf u\cdot\nabla B=0,\quad \mathbf B\times\mathbf u=\nabla p,\quad \nabla\cdot\mathbf u=0\\
&\text{triple product} && (\nabla p\times\nabla B)\cdot\nabla(\mathbf B\cdot\nabla B)=0\\
&\text{two-term} && (\mathbf B\times\nabla p)\cdot\nabla B=C(p)\;\mathbf B\cdot\nabla B\\
&\text{parallel current} && \mathbf J\cdot\mathbf B=-C(p)-D(p)\,B^2\\
&\text{one system} && \nabla\times\mathbf B=-\mathbf u-D(p)\,\mathbf B,\quad \mathbf u=\frac{C(p)\,\mathbf B+\nabla p\times\mathbf B}{B^2},\quad \nabla\cdot\mathbf B=0,\quad \mathbf B\cdot\nabla p=0
\end{aligned}
```

- The last line is the whole problem (it implies force balance): five first-order equations for the four
  unknowns $(\mathbf B,p)$, with two free profile functions $C$, $D$. In Boozer terms
  $C=\frac{dp}{d\psi}\,\frac{NI+MG}{\iota M-N}$.
- Known solutions have a Killing field $\mathbf u$ (rotation, translation or screw motion), with
  $\mathbf B=(\mathbf u\times\nabla\psi+c(\psi)\,\mathbf u)/|\mathbf u|^2$ and $\psi$ from a Grad–Shafranov
  equation. The question is whether any solution has a non-Killing $\mathbf u$.
- Two degenerate ways to satisfy the equations: $B$ constant on the surfaces (isodynamic; both sides of the
  two-term form vanish), and $\mathbf J\cdot\mathbf B\equiv0$ (then $C=D=0$ and $\mathbf u\parallel\mathbf J$).
- Without a pressure gradient (vacuum, force-free) $\psi$ is an extra unknown, and if all field lines are
  closed it is not unique.

## Testing a candidate

A candidate is a closed-form $\mathbf B$ and $\psi$, in Cartesian coordinates or through a coordinate map
$\mathbf x(q)$ with $\mathbf B=\partial\mathbf x/\partial q_k$.

- `src/qsdiag.py` gives $\nabla\cdot\mathbf B$, the force residual and the two-term, current and triple-product
  residuals on a flux surface by automatic differentiation. Templates: `src/test_landreman_qs.py` (Cartesian
  field), `src/test_nfp_families_qs.py` (coordinate map), `src/test_vacuum_closed_line_qs.py` (vacuum, any
  choice of surfaces).
- All residuals must sit at round-off ($\lesssim10^{-12}$) on several surfaces. A residual that stalls at
  $10^{-6}$–$10^{-10}$ is an approximate solution, not an exact one.
- `Bvar` must be clearly non-zero (otherwise the field is isodynamic).
- No Euclidean symmetry: `System.killing_defect` in `src/pjets.py` (zero iff a Killing field leaves the Taylor
  jet invariant).
- The surfaces must be compact nested tori in $\mathbb R^3$, not a periodic cylinder or open tubes.

## Already established (details and scripts in the report)

- **Exact non-symmetric toroidal equilibria exist, but none tested is quasisymmetric:** both families of
  `refs/analytic_3d_equilibrium.tex`, the three families of `refs/equilibria_arbitrary_field_periods.tex`
  ($N=1..5$), and the vacuum field of `refs/vacuum_closed_line_field.tex` (for no choice of surfaces).
  Not yet tested: `refs/equilibria_without_stellarator_symmetry.tex` and `refs/vacuum_nested_surfaces.tex`.
- **Exact and quasisymmetric, but not an answer:** a helical equilibrium (Euclidean symmetry) and a
  "sheared θ-pinch" (no symmetry, but isodynamic and with open field lines).
- **Excluded ansatz classes:** see the list in the report (oscillator-type and central-force field lines,
  affine $\mathbf u$, planar field lines along a curve, gluing symmetric pieces, the straight closed-line
  family of Salat and Kaiser).
- **Perturbing a symmetric solution does not work.** Numerically, to 9th order in Taylor jets, every
  first-order quasisymmetric deformation of an axisymmetric or helical equilibrium is again Euclidean-symmetric;
  the same holds for force-free and vacuum fields (to 8th order). This is evidence, not a proof. Near-axis expansions about
  a regular axis are overdetermined at third order (Garren–Boozer).
- **Exceptions to that rigidity**, neither usable so far: seeds with $\mathbf J\cdot\mathbf B=0$ (one extra
  deformation, not periodic in the toroidal angle) and isodynamic seeds (many).

## Directions not exhausted

1. **A proof.** Derive the high-order compatibility condition of the one-system form (Cartan–Kuranishi
   prolongation, proposed in the Perspectives of `refs/quasisymmetry_mathematics.tex`; `src/prigidity.py` is the
   numerical version) and show that it forces a Killing $\mathbf u$, or find the branch where it does not.
2. **Solutions far from any symmetric one.** The local search (`src/plong.py`) is inconclusive there. Try
   coordinate-map ansätze with $\mathbf B=\partial\mathbf x/\partial\zeta$ and a finite Fourier content (how
   the recent exact families were found: appendix of `refs/equilibria_arbitrary_field_periods.tex`) with the
   parallel-current condition added.
3. **Symmetry field first.** A non-Killing $\mathbf u$ must satisfy equations that do not involve
   $\mathbf B$ (strain tensor with zero trace and determinant; `refs/admissible_quasisymmetries.tex`, which uses
   a slightly stronger definition of quasisymmetry). Find such a $\mathbf u$ on a toroidal shell, then impose
   force balance.
4. **Fields vanishing on the axis, closed poloidal field lines** (`refs/grad_conjecture_counterexamples.tex`):
   non-symmetric equilibria exist in abundance there and Garren–Boozer does not apply. Only the straight seeds
   were checked (quasisymmetric only if helical, `src/salat_kaiser_check.py`). Related: zero parallel
   current, $\mathbf B=g\nabla h$, in a toroidal shell.
5. **$B$ constant along closed field lines** (Schief's reduction to an integrable system) was not pursued.

Relaxations known to work, which are *not* solutions: anisotropic pressure, a small extra force
(`refs/quasisymmetry_small_force.tex`), quasisymmetry without force balance, and numerical optimisation.

## References in `refs/`

| File | Content | Where to look |
|---|---|---|
| `stellarators.tex` (Imbert-Gérard, Paul, Wright; arXiv:1908.05360) | General background. Do not read it all. | equilibrium l. 1759; Boozer coordinates l. 2134; near-axis l. 3610; Euler analogy l. 4136; quasisymmetry l. 4241–4473 |
| `analytic_3d_equilibrium.tex` (Landreman; arXiv:2609.26742) | Two exact non-symmetric toroidal families | l. 106, l. 466; open question l. 874 |
| `quasisymmetry_mathematics.tex` (Burby, Kallinikos, MacKay; arXiv:1912.06468) | Coordinate-free theory, consequences of quasisymmetry, quasisymmetric Grad–Shafranov equation and its extra conditions | l. 197, l. 891, l. 1180 |
| `quasisymmetry_conditions.tex` (Rodríguez, Helander, Bhattacharjee; arXiv:2004.11431) | Minimal conditions on $\mathbf u$; triple-product form | l. 112, l. 218 |
| `admissible_quasisymmetries.tex` (Burby et al.; arXiv:2403.03352) | Conditions on $\mathbf u$ alone; what is open without force balance | l. 79–200, l. 441 |
| `near_axis_quasisymmetry.tex` (Landreman, Sengupta; arXiv:1908.10253) | Garren–Boozer expansion; why third order is overdetermined | l. 111, l. 129, l. 1595 |
| `generalized_grad_shafranov.tex` (Burby, Kallinikos, MacKay; arXiv:2005.13664) | Hidden symmetry of every equilibrium with $\nabla p\neq0$ | l. 310 |
| `quasisymmetry_small_force.tex` (Constantin, Drivas, Ginsberg; arXiv:2009.08860) | Nearly quasisymmetric fields with a small force; Grad's conjecture | l. 110, l. 472 |
| `grad_conjecture_counterexamples.tex` (Gómez-Serrano, Liehr, Taylor; arXiv:2609.24739) | Existence of smooth non-symmetric toroidal equilibria; equations in field-line coordinates. Long: read only these parts. | history l. 378; theorem l. 548; equations l. 946; seeds l. 1191 |
| `equilibria_arbitrary_field_periods.tex` (Issan et al.; arXiv:2611.07672) | Three exact families for any number of field periods | l. 176; derivation l. 914 |
| `equilibria_without_stellarator_symmetry.tex` (Issan et al.; arXiv:2610.07304) | Generalisations of Landreman's families | l. 108, l. 373 |
| `vacuum_closed_line_field.tex` (López; arXiv:2610.29921) | Exact non-symmetric vacuum field, closed lines | l. 137 |
| `vacuum_nested_surfaces.tex` (Sengupta et al.; arXiv:2610.28466) | Exact non-symmetric vacuum fields with shear | l. 250 |

Not available as source: Garren and Boozer, Phys. Fluids B 3, 2805 and 2822 (1991), the original near-axis
argument; Palumbo, Nuovo Cimento B 53, 507 (1968), isodynamic equilibria; Salat and Kaiser, Phys. Plasmas 2,
3777 (1995); Schief, J. Plasma Phys. 69, 465 (2003); Helander, Rep. Prog. Phys. 77, 087001 (2014), a review.

## Working rules

- Check the literature first. Six of the papers above appeared between September and November 2026, and
  each new exact equilibrium can be tested for quasisymmetry in minutes.
- Explore many directions before committing to one, and do not favour existing methods.
- Code goes in `src/`; add what worked and what did not, with a one-line reason, to
  `reports/quasisymmetry.tex`.
- Environments are not in the repository. Recreate them with `uv venv .venv --python 3.12` and
  `uv pip install --python .venv/bin/python numpy scipy sympy mpmath matplotlib jax`; only
  `src/desc_baseline.py` needs a second one, `.venv-desc`, with `desc-opt`. Run scripts from the repository
  root, for example `.venv/bin/python src/prigidity.py`.
