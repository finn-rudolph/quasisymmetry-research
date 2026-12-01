# Is the degenerate-axis system variational or integrable?

## The problem

The system is stated in the attached `degenerate_axis.md`: a closed space curve with $p=\kappa'/\kappa+i\tau$,
$u=\kappa^{-2}$, a periodic $m$ with $m'=2u\tau$, seven real constants, "$I$ is constant" and $\hat P=0$. The question
is whether every closed solution is a circle. A previous lane (X59, attached `X59_result.md`) found rich structure at
$a_F=a_G=0$:

- $\mu=m+iu$ is a curve in the hyperbolic plane $H^2$ with velocity $v=\mu'$. The energy $E=\tfrac14(|v|^2+w)$, with
  $w=\kappa^2=1/u$, is constant.
- $\nabla_sv=-\tfrac12\nabla w+b\,\mathcal Jv$: a particle in the potential $w/4$ with a "magnetic" coefficient $b$.
- At $a_F=a_G=0$ both the imaginary and the real part of $\hat P$ are derivatives (the imaginary part already for
  $a_G=0$), and the system is equivalent to $E$ constant and two moment equations $S''=w(c-d_{FG}m-d_{GG}q/2)$, $T'=w(k+2cm-d_{FG}q/2)$, $q=m^2+u^2$; the right sides
  are moments of Killing fields of $H^2$, and Noether-type identities hold for all three Killing fields.
- In the Frenet frame, $\mathbf F=(w/2-E)\mathbf t+\kappa'\mathbf n+\kappa\tau\mathbf b$ and $\mathbf G=\kappa\mathbf b$
  satisfy $|\mathbf F|=E$, $\mathbf G'=\mathbf t\times\mathbf F$, $\mathbf F'=b\,\mathbf G'$: Kirchhoff's equations of
  an elastic rod with a load.
- When $b$ is constant ($d_{FG}=d_{GG}=0$) the dilation moment drifts monotonically, so no closed solution exists
  except circles. For variable $b$ that argument fails.

Energies, Noether identities and rod balance laws are what a variational principle or an integrable structure leaves
behind. Find which one is behind this system, and use it.

## What is wanted, in order of value

1. **A Lagrangian.** Is the system at $a_F=a_G=0$ (or the full system) the Euler-Lagrange system of a natural
   functional on curves in $H^2$ or on space curves, possibly with multipliers? (Helmholtz conditions or a variational
   multiplier; candidates include rod energies such as $\int(\kappa^2+\lambda)\,ds$ with constraints, and magnetic
   geodesic functionals on $H^2$.) Check it exactly. Then use it: closed solutions as critical closed curves; second
   variation, convexity, or a classification.
2. **Integrability.** Count first integrals against the dimension. A Lax pair, separation of variables, or a
   Painlevé/Kovalevskaya test. If the system is integrable, solve it by quadratures, turn the closing of $(\kappa,\tau,
   m)$ and of $\gamma$ into period conditions, and classify closed solutions. Models: closed elastic curves (Langer and
   Singer 1984), closed Kirchhoff rods (Ivey and Singer 1999).
3. **A precise negative** counts: no Lagrangian in a stated natural class, or an obstruction to integrability.
4. **The stellarator-symmetric case** $a_G=d_{FG}=0$, $a_F\ne0$, with $\kappa,\tau$ even: X59 is stuck there (a period
   identity with no sign). Does the structure extend to it?

## How to work

Geometry and beauty first. Work with invariant objects: the curve in $H^2$, its Killing fields, the space curve and
its frame, the rod analogy. Use the reduced form, not the polynomial $\hat P$. No Taylor expansions and no long case
analyses: a short, beautiful argument for a special case beats a long case analysis. Python 3.12 with sympy, mpmath,
numpy and scipy is at `~/Code/lanes/.venv/bin/python`. Use it for exact checks a reader can rerun in seconds, not for
Gröbner bases or elimination. `result.md` is for a mathematician: statements, complete proofs, and what failed.

## Setup

- Time limit: 2 hours from the start; the start time is added below.
- Cores: 4 (16-19; pin your processes, e.g. `taskset -c 16-19`). Memory: 2 GB for all your processes together. No
  cluster.
- Attached in this directory: `degenerate_axis.md` (the statement), `X59_result.md` (the previous lane's result; its
  part from "The real equation" on is not yet refereed).

## Setup at the start

- Started: 2026-12-01 15:27 (workstation time; the command date shows it). Time limit: 2 hours, until 2026-12-01 17:27.
- Cores: 4 (16-19). Memory: 2048 MB for all your processes together.
