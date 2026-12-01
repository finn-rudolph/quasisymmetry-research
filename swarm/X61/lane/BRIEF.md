# Are there closed non-circular solutions? A numerical search in the degenerate-axis system

## The problem

The system is stated in the attached `degenerate_axis.md`. In short: a closed space curve $\gamma$ with curvature
$\kappa>0$ and torsion $\tau$, $p=\kappa'/\kappa+i\tau$, $u=\kappa^{-2}$, a periodic $m$ with $m'=2u\tau$, seven real
constants, and two equations: $I=u(|p|^2)'+\tfrac12\operatorname{Re}p-a_Fm-\tfrac12a_G(m^2+u^2)$ is constant, and
$\hat P=0$ (a polynomial in $p,\dots,p''''$, their conjugates, $u$, $m$ and the constants). Circles solve it. The
question is whether every closed solution is a circle.

Proofs cover many cases (below). Two cases are stuck. **This lane does not prove; it finds out numerically whether
closed non-circular solutions exist in the stuck cases.** Either answer is valuable: a solution would be the first
candidate counterexample of its kind and would end the attempts to prove this case; a careful search that finds none,
set against a dimension count that predicts solutions, would point to hidden structure.

**Case A (stellarator-symmetric).** $\kappa,\tau$ even about $s=0$ (a rotation by $\pi$ that reverses the curve), so
$p(-s)=-\overline{p(s)}$ and, after a shift of $m$, $m$ is odd. The system is covariant under this reversal together
with $(a_G,d_{FG},I)\mapsto-(a_G,d_{FG},I)$, so symmetric solutions have $a_G=d_{FG}=0$ and $I=0$; $a_F,d_{GG},\eta,
a_{FF},a_{FFF}$ are free. Known: a circle if also $a_F=d_{GG}=0$.

**Case B.** $a_F=a_G=0$, $(d_{FG},d_{GG})\ne(0,0)$. By X59 (attached `X59_result.md`, section "The real equation when
$a_F=a_G=0$") the system is then equivalent to: $E=|p|^2+\kappa^2/4$ constant, $a_{FFF}=0$, and two moment equations
$S''=w(c-d_{FG}m-d_{GG}q/2)$, $T'=w(k+2cm-d_{FG}q/2)$ with $w=\kappa^2$, $q=m^2+u^2$ and $S,T$ defined there. The shift
$m\mapsto m+c$ lets you take $d_{FG}=0$ or $d_{GG}=0$.

## Known results (do not re-derive)

- Only circles: $a_F=a_G=d_{FG}=d_{GG}=0$; constant curvature; $m$ a function of $u$ (all planar curves); $\mu=m+iu$
  on a hyperbolic geodesic; constant hyperbolic speed; mirror symmetry ($\kappa$ even, $\tau$ odd). In case B also:
  weak forcing, small oscillation of $\kappa^2$, algebraic trajectories (X59, second part not yet refereed).
- Near the circle nothing else exists, so search away from circles.
- Helices solve the equations locally but do not close. The first equation alone has closed non-circular solutions
  (an oscillation along a semicircular geodesic; uniform motion on a hyperbolic circle). The attached
  `ilaw_families.py` builds them and contains a monodromy test for closing the space curve (zero axial drift and a
  rational rotation angle of the screw motion over one period).
- For $a_G=0$ the imaginary part of $\hat P$ is the derivative of a quantity $J$ ((5) in `X59_result.md`), so $J$ is
  constant. $\hat P$ is affine in $p''''$ with coefficient $8u^2\bar p$: singular where $p=0$ (stops of $\mu$, which
  are cusps).

## What is wanted, in order

1. **A count first (short).** In case A write the system as a reversible ODE: state, the fixed set of the reversal,
   free constants, the scaling symmetry. Symmetric periodic solutions are orbits that meet the fixed set twice. Does
   the count predict families, isolated solutions, or nothing (overdetermined)? Count the closure conditions of the
   space curve too. The same for case B.
2. **The search.** Shooting from the fixed set (case A) or the periodicity map (case B), with Newton and continuation.
   Start from helices, from the families above, from random data. Report what was covered.
3. **A candidate,** if found: verify at high precision (mpmath, 30 digits or more): residuals of $I'$ and $\hat P$
   around the loop, periodicity of $\kappa,\tau,m$, closure of $\gamma$, embeddedness. Give it as explicit data. Is it
   isolated or in a family? Does the family reach a circle?
4. **If nothing is found:** state exactly what was searched; if the count predicted solutions, say what kills them.

## How to work

Numerics with structure: use the reductions (case B: the moment equations, of lower order; case A: $J$ constant)
rather than $\hat P$ itself where you can, and the reversibility. Python 3.12 with numpy, scipy, sympy and mpmath is at
`~/Code/lanes/.venv/bin/python`. No Gröbner bases or elimination. `result.md` is for a mathematician: the count, the
method, the coverage, candidates with scripts that reproduce them.

## Setup

- Time limit: 2 hours from the start; the start time is added below.
- Cores: 8 (8-15; pin your processes, e.g. `taskset -c 8-15`). Memory: 4 GB for all your processes together. No cluster.
- Attached in this directory: `degenerate_axis.md` (the statement, with $\hat P$), `X59_result.md` (the proofs so far),
  `ilaw_families.py`.

## Setup at the start

- Started: 2026-12-01 15:27 (workstation time; the command date shows it). Time limit: 2 hours, until 2026-12-01 17:27.
- Cores: 8 (8-15). Memory: 4096 MB for all your processes together.
