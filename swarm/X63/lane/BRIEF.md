# Does the hyperbolic mechanics of the axis survive away from the degenerate limit?

## The problem

A vacuum field $B=\nabla\chi$ is quasisymmetric near a closed field line $\Gamma$ (the axis) in the sense of the
attached `X60_BRIEF.md` (its known results 1-6 give the setting, the tube coordinates and levels 2-4). The axis is
elliptic iff $h_F<0$. The conjecture (N) is that $h_F\ge0$ for every such germ.

**Level 2** holds for every $W|_\Gamma=4\omega_0\ne0$ and imposes no condition: it is a free curve
$z(s)=a+iy=(-\langle k,Dk\rangle+i\omega_0)/(\omega_0|k|^2)$ in the hyperbolic plane $H^2$ (the curve of metrics,
$y=\kappa^{-2}$). Levels 3 and 4 add one and then two real conditions along $\Gamma$ (X60's operator form, attached
`X60_result.md`, Section 1, checked against the polynomials in `polys/`).

**In the degenerate limit** $W|_\Gamma\to0$ (with the constants scaled as in `X60_result.md`, Section 2), two lanes
found a mechanics of this curve. There $z$ becomes, up to an isometry of $H^2$, the curve $\mu=m+iu$ of the attached
`X59_result.md` and `degenerate_axis.md`, and:

- Level 3 becomes a conservation law: $E=|p|^2+\kappa^2/4$ (with $p=\kappa'/\kappa+i\tau$) changes at the rate of a
  Killing moment. On the hyperboloid model $X=\big((1+m^2+u^2)/(2u),(1-m^2-u^2)/(2u),m/u\big)$, $E'$ is the restriction
  of a fixed linear function on $\mathbb R^{2,1}$ to $X(s)$ (X60, Section 2; the hyperboloid form is its referee's).
- With level 4, $\mu$ moves as a charged particle in $H^2$: $\nabla_sv=-\tfrac12\nabla w+b\,\mathcal Jv$, $v=\mu'$,
  $w=\kappa^2$. Both parts of the level-4 equation are derivatives of Killing-moment expressions; in the Frenet frame
  they are Kirchhoff's force and torque balance of an elastic rod. When $b$ is constant, the dilation moment grows at
  rate $\kappa^2/2>0$, so no closed solution except circles (X59; refereed and accepted).
- Level 3 alone in the limit has non-circular closed solutions, so level 4 is essential.
- At $a_F=a_G=0$ with nonzero forcing constants the limit system looks overdetermined: a sampled, mod-$p$ elimination
  by X59's referee cuts each energy level to a curve and then to nothing, so there may be no non-circular solutions
  there at all, closed or not (evidence, not proof).

The limit is a corner of (N): it covers only axes with small $W|_\Gamma$ and bounded constants. **The question of this
lane:** is this mechanics an artefact of the limit, or the $W\ne0$ structure seen in the limit?

## What is wanted, in order of value

1. **Yes or no, with the exact structure.** Written on the curve of metrics $z(s)$ at $W\ne0$, with the multipoles
   eliminated, are levels 3 and 4 an energy law, a magnetic coefficient and Killing moments of $H^2$ (with $\omega_0$
   as a parameter), and a force/torque balance? Known result 5 of `X60_BRIEF.md` already shows level 3 at $W\ne0$ with
   moment-like terms in $a$, $y$ and $|z|^2$.
2. **If yes:** the $W\ne0$ analogues of X59's first integrals, checked exactly against `polys/`. Then what X59's
   dilation argument and X60's sign theorem give at $W\ne0$: (N) for a class of closed axes at every $W$, for
   instance where the magnetic coefficient is constant.
3. **If no:** the exact obstruction: which term at order $\omega_0$ in level 3 or 4 is not of this form, and whether
   a modified structure (another energy, another group acting on $H^2$) absorbs it.

## How to work

Geometry and beauty first: the curve $z$ in $H^2$, its Killing fields, the hyperboloid model, the normal bundle with
its $SL(2,\mathbb R)$-connection $D$, the space curve and its frame. No coordinate or Taylor expansions and no long
case analyses: a short, beautiful argument for a special case beats a long case analysis. Python 3.12 with sympy,
mpmath, numpy and scipy is at `~/Code/lanes/.venv/bin/python`. Use it for exact checks a reader can rerun in seconds,
not for Gröbner bases or elimination. `result.md` is for a mathematician: statements, complete proofs, and what
failed, with its exact scope.

## Setup

- Time limit: 2 hours from the start; the start time is added below.
- Cores: 8 (0-7; pin your processes, e.g. `taskset -c 0-7`). Memory: 4 GB for all your processes together. No cluster.
- Attached in this directory: `X60_BRIEF.md` (the setting; its known results), `X60_result.md` (levels 3-4 in
  operator form, the degenerate limit), `polys/` (levels 3 and 4 as exact polynomials, with `README.md` and a loader
  `ring.py`), `X59_result.md` and `degenerate_axis.md` (the limit system and its mechanics; X59's part from "The
  real equation" on is under review).

## Setup at the start

- Started: 2026-12-01 16:01 (workstation time; the command date shows it). Time limit: 2 hours, until 2026-12-01 18:01.
- Cores: 8 (0-7). Memory: 4096 MB for all your processes together.
