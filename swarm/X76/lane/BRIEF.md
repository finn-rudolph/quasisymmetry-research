# X76: the quotient of the toroidal domain by the symmetry field

## The problem in a few words

We look for an exact quasisymmetric MHD equilibrium on a solid torus in R^3 that has no continuous Euclidean
symmetry, or for a proof that none exists. Quasisymmetry comes with a symmetry field u: divergence-free, tangent to
the flux surfaces, preserving |B| (u . grad B = 0), and tied to the field by B x u = grad p. If u is a Killing field
of Euclidean space (a rotation, translation or screw motion), the equilibrium is symmetric in the ordinary sense.
Our main question is whether u can be non-Killing; the theorems we are after would prove that it cannot (or
construct a field where it is). The full statement, with the equations and the acceptance tests, follows the
question below.

## The question

"Does it make sense to consider the quotient topological space of the toroidal domain by the action of the symmetry
field u? If yes, what properties does it have? How does it give insight into our main questions, and what should we
pursue in this direction in order to make progress on our theorems?"

## Time

There is no time limit: work as long as the question deserves, and stop when you have answered it. The date in the
setup section below is only a technical bound.

## The problem statement

Verbatim from the project's `PROBLEM_STATEMENT.md`. The files of the project it names (the knowledge graph,
`reports/`, `qslib`, `refs/`, `knowledge/`) are not available to you; the cited papers are on arXiv (you may search the
web).

## Problem statement: an exact quasisymmetric MHD equilibrium

The fixed statement of the problem: goal, equations, acceptance tests, references. What is proved and what is open:
the knowledge graph (`swarm/sw facts render --index`; files in `knowledge/graph/`); the long human-readable account:
`reports/guide.tex`.

### Goal

Find a magnetic field $\mathbf B$ and a pressure $p$ on a solid torus in $\mathbb R^3$ such that

1. force balance holds exactly:
   ```math
   (\nabla\times\mathbf B)\times\mathbf B=\nabla p,\qquad \nabla\cdot\mathbf B=0 ;
   ```
2. the flux surfaces are continuously nested tori around one closed axis (level sets of a smooth $\psi$ with
   $\mathbf B\cdot\nabla\psi=0$; $\psi=p$ wherever $\nabla p\neq0$);
3. the field is quasisymmetric (next section), with $|\mathbf B|$ really varying on the surfaces;
4. there is no continuous Euclidean symmetry (not axisymmetric, helical or translation-invariant).

A proof that no such field exists would also settle the question. Approximate solutions (optimiser residuals
of $10^{-5}$) are known and do not count.

Which definition (the user's decision): "quasisymmetric" means the Boozer form
$B=B(\psi,M\vartheta_B-N\varphi_B)$, equivalently the two-term form with $C=C(\psi)$. The equivalences listed in the next
section hold when the field lines on a surface are not all closed; on surfaces where every line closes, the
symmetry-field / triple-product form is strictly weaker ("weak quasisymmetry", called (W) in this project; Rodríguez,
Helander, Bhattacharjee 2020, `refs/quasisymmetry_conditions.tex` l. 176-239; `knowledge/` K12). A nonexistence
proof is wanted for the Boozer form. An exact example that is quasisymmetric only in the weak sense (W) and otherwise
meets conditions 1, 2 and 4 would not answer the question, but would be of real interest.

### Equations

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

### Testing a candidate

A candidate is a closed-form $\mathbf B$ and $\psi$, in Cartesian coordinates or through a coordinate map
$\mathbf x(q)$ with $\mathbf B=\partial\mathbf x/\partial q_k$.

- `qslib.acceptance` (`make_diag` for a Cartesian field, `make_diag_map` for a coordinate map, `evaluate`) gives
  $\nabla\cdot\mathbf B$, the force residual and the two-term, current and triple-product residuals on flux surfaces
  by automatic differentiation. Templates: `qslib/tests/test_acceptance.py`, fields in `qslib/tests/qs_test_fields.py`.
- All residuals must sit at round-off ($\lesssim10^{-12}$) on several surfaces. A residual that stalls at
  $10^{-6}$–$10^{-10}$ is an approximate solution, not an exact one.
- `Bvar` must be clearly non-zero (otherwise the field is isodynamic).
- No Euclidean symmetry: `qslib.acceptance.killing_defect` (pointwise: smallest over largest singular value of the
  Lie derivative of $\mathbf B$ and $\psi$ under the Euclidean Killing fields, over sample points; zero iff some
  Killing field preserves both).
- The surfaces must be compact nested tori in $\mathbb R^3$, not a periodic cylinder or open tubes.

### References in `refs/`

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

## Setup at the start

- Started: 2026-12-03 08:39 (workstation time; the command date shows it). Time limit: 720 hours, until 2027-01-02 08:39.
- Cores: 4 (12-15). Memory: 2048 MB for all your processes together.
