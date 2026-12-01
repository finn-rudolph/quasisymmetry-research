# Closed solutions of a degenerate near-axis system

## The problem

*Motivation (one sentence, not part of the statement):* the system below is the limit, as the invariant
$W=\det(\nabla|B|^2,\nabla(B\cdot\nabla|B|^2),B)$ tends to zero on the axis, of the equations of exact
quasisymmetry up to third order in the distance from a closed magnetic axis of a vacuum field, and circles are its
obvious closed solutions.

**Curves.** Let $\gamma$ be a closed $C^\infty$ curve in $\mathbb R^3$ of length $L$, with arclength $s$, curvature
$\kappa>0$ and torsion $\tau$ (functions on $\mathbb R/L\mathbb Z$). Put
$$p:=\frac{\kappa'}{\kappa}+i\tau,\qquad u:=\kappa^{-2}.$$
($p=K'/K$ for the complex curvature $K=\kappa e^{i\Theta}$, $\Theta'=\tau$, in a parallel normal frame.)

**Data.** A solution consists of $\gamma$, a function $m:\mathbb R/L\mathbb Z\to\mathbb R$ with
$$m'=2u\tau ,$$
and seven real constants $a_F,a_G,d_{FG},d_{GG},\eta,a_{FF},a_{FFF}$. (Such an $m$ exists iff
$\oint\tau\kappa^{-2}\,ds=0$, and it is then unique up to an additive constant.)

**Equations.** With
$$I:=u\,(|p|^2)'+\tfrac12\operatorname{Re}p-a_F\,m-\tfrac12a_G\,(m^2+u^2)$$
and $\hat P$ the polynomial given below, the data form a **closed solution** if, along $\gamma$,
$$I\ \text{is constant}\qquad\text{and}\qquad \hat P=0 .$$
In $\hat P$: `p0, p1, ..., p4` are $p$ and its derivatives up to the fourth; `q0, ..., q4` are their complex
conjugates; `u` and `m` are as above; `aF, aG, dFG, dGG, eta, aFF, aFFF` are the constants; `I` is $\sqrt{-1}$.
$\hat P$ is complex-valued, so $\hat P=0$ is two real equations.

A **circle** is a solution with $\kappa$ constant and $\tau\equiv0$ (then $m$ is constant). For given $\kappa$ and $m$
it is a closed solution exactly when the constants satisfy $\hat P=0$ at $p=0$. This complex equation fixes
$a_{FFF}$ and, when $a_G\ne0$, $a_{FF}-2a_F\eta$; for instance, all seven constants $0$ satisfy it.

**Question.** Is every closed solution a circle?

**First target (near a circle).** Let $N\ge1$ and $M>0$. Is there $\delta>0$, for some fixed $k$, such that every
closed solution with
$$L=2\pi N,\qquad \|\kappa-1\|_{C^k}+\|\tau\|_{C^k}\le\delta,\qquad \sup|m|\le M,\qquad
|a_F|,|a_G|,|d_{FG}|,|d_{GG}|,|\eta|,|a_{FF}|,|a_{FFF}|\le M$$
is a circle? No hypothesis is made on the frequency content of $\kappa-1$ and $\tau$.

**Remarks (part of the statement).**
- *Hyperbolic form.* $\mu:=m+iu$ satisfies $\mu'=-2iu\,p$. So the data $(\kappa,\tau,m)$ amount to a closed curve
  $\mu$ in the upper half-plane, with $\kappa^2=1/\operatorname{Im}\mu$ and
  $\tau=\operatorname{Re}\mu'/(2\operatorname{Im}\mu)$; the hyperbolic speed of $\mu$ is $2|p|$.
- *Helices.* Every circular helix ($\kappa,\tau$ constant, $\tau\ne0$) satisfies the equations locally, with
  $a_F=a_G=d_{FG}=d_{GG}=a_{FFF}=0$ and any $m,\eta,a_{FF}$. It does not close.

**The polynomial** (sympy syntax; 129 terms, integer coefficients):
```
Phat = (
-19*p1 - 19*q1 + 2*u*p3 - 3*p0**2 - 6*p0*q0 - 3*q0**2 + 6*u*p0*p2 - 74*u*p0*q2 + 6*u*p1**2 - 138*u*p1*q1 -
      74*u*p2*q0 + 10*u*q0*q2 + 8*u*q1**2 + 8*u**2*p2*q2 + 16*u**2*p3*q1 + 8*u**2*p4*q0 - 22*u*p0**2*p1 +
      52*u*p0**2*q1 + 48*u*p0*p1*q0 + 56*u*p0*q0*q1 + 54*u*p1*q0**2 - 12*u*q0**2*q1 - 24*u**2*p0**2*q3 -
      8*u**2*p0*p1*q2 + 40*u**2*p0*p2*q1 + 24*u**2*p0*p3*q0 + 16*u**2*p0*q0*q3 + 24*u**2*p0*q1*q2 +
      48*u**2*p1**2*q1 + 64*u**2*p1*p2*q0 + 24*u**2*p1*q0*q2 + 16*u**2*p1*q1**2 - 32*u**2*p2*q0*q1 -
      32*u**2*p3*q0**2 - 4*u*p0**4 - 4*u*p0**3*q0 - 4*u*p0*q0**3 - 4*u*q0**4 + 24*u**2*p0**3*q2 -
      56*u**2*p0**2*q0*q2 - 80*u**2*p0**2*q1**2 - 8*u**2*p0*p1**2*q0 - 224*u**2*p0*p1*q0*q1 -
      72*u**2*p0*p2*q0**2 + 16*u**2*p0*q0**2*q2 + 24*u**2*p0*q0*q1**2 - 96*u**2*p1**2*q0**2 +
      32*u**2*p1*q0**2*q1 + 24*u**2*p2*q0**3 - 32*u**2*p0**4*q1 - 72*u**2*p0**3*p1*q0 + 8*u**2*p0**3*q0*q1 -
      16*u**2*p0**2*p1*q0**2 - 16*u**2*p0**2*q0**2*q1 + 8*u**2*p0*p1*q0**3 - 72*u**2*p0*q0**3*q1 -
      32*u**2*p1*q0**4 + 16*u**2*p0**5*q0 + 32*u**2*p0**4*q0**2 + 32*u**2*p0**3*q0**3 + 32*u**2*p0**2*q0**4 +
      16*u**2*p0*q0**5
+ aF*( 6*m*p0 + 6*m*q0 - 60*I*u*p0 + 60*I*u*q0 + 8*I*u**2*p2 + 16*I*u**2*q2 + 24*u*m*p0*q1 + 24*u*m*p1*q0 +
      88*I*u**2*p0*p1 - 40*I*u**2*p1*q0 - 88*I*u**2*q0*q1 - 24*I*u**2*p0**3 - 48*I*u**2*p0**2*q0 +
      40*I*u**2*p0*q0**2 + 24*I*u**2*q0**3 )
+ aG*( -6*m**2*p0 - 6*m**2*q0 - 66*I*u*m*p0 + 54*I*u*m*q0 - 56*u**2*p0 + 40*u**2*q0 + 8*I*u**2*m*p2 +
      16*I*u**2*m*q2 + 8*u**3*p2 - 16*u**3*q2 - 24*u*m**2*p0*q1 - 24*u*m**2*p1*q0 + 88*I*u**2*m*p0*p1 -
      24*I*u**2*m*p0*q1 - 64*I*u**2*m*p1*q0 - 88*I*u**2*m*q0*q1 + 88*u**3*p0*p1 + 80*u**3*p0*q1 + 8*u**3*p1*q0 +
      88*u**3*q0*q1 - 24*I*u**2*m*p0**3 - 48*I*u**2*m*p0**2*q0 + 40*I*u**2*m*p0*q0**2 + 24*I*u**2*m*q0**3 -
      24*u**3*p0**3 - 176*u**3*p0**2*q0 - 120*u**3*p0*q0**2 - 24*u**3*q0**3 )
+ dFG*( -16*u**2*q0 )
+ dGG*( -16*u**2*m*q0 - 16*I*u**3*q0 )
+ aFFF*( 4 )
+ aF**2*( -12*u**2 - 12*m**2 )
+ aF*aG*( -4*I*u**3 + 12*m**3 + 12*I*u*m**2 - 36*u**2*m )
+ aG**2*( -12*u**4 + 12*m**4 + 8*I*u*m**3 + 8*I*u**3*m )
+ aG*eta*( 6*p0 + 6*q0 + 24*u*p0*q1 + 24*u*p1*q0 )
+ aFF*aG*( 4*I*u + 12*m )
+ aF*aG*eta*( -8*I*u - 48*m )
+ aG**2*eta*( -12*u**2 - 12*m**2 )
)
```

## Known results you may use

Normalisation as in the first target: length $2\pi N$, curvature near $1$. "Linearised at the unit circle" means:
$\kappa=1+\epsilon\kappa_1$, $\tau=\epsilon\tau_1$, $m=m_0+\epsilon m_1$ with $m_1'=2\tau_1$, the constants fixed, first order
in $\epsilon$.

1. **Linear rigidity of the circle, up to an exceptional set** (proved, exact computer algebra, independently
   re-derived). Fix $a_F,a_G,m_0$ and $\nu\neq0$. There are values of $d_{FG},d_{GG},\eta,a_{FF},a_{FFF}$ for which the
   unit circle with $m\equiv m_0$ is a closed solution and the linearised equations have a solution
   $(\kappa_1,\tau_1)=\operatorname{Re}\big((A,B)e^{i\nu s}\big)$ with $(A,B)\neq0$, **iff** $a_G=0$ and
   $$384\,a_F^4+(64\nu^2-16\nu^4)\,a_F^2+\nu^6=0 .$$
   This needs $\nu^2\ge7+\sqrt{33}$ (so $|\nu|\ge4$ when $N=1$), and a given $a_F$ allows at most two values of $\nu^2$.
2. **No formal branch off the circle** (proved, exact computer algebra, independently re-derived). Let closed
   solutions of length $2\pi N$ depend on $\delta$ as formal power series (functions of $s$, resp. numbers, as
   coefficients), with the $N$-fold unit circle at $\delta=0$. Then the first-order terms are trivial: $\kappa_1$ is
   constant and $\tau_1\equiv0$. (At an exceptional frequency of 1, the second-order equations at frequency $2\nu$
   force the amplitude to vanish.)
3. **Isolation under a frequency bound** (proved in outline, by compactness from 1 and 2). Let $N\ge1$,
   $M,\Lambda>0$. There is $\delta>0$ such that every closed solution with $L=2\pi N$, $\sup|m|$ and the seven
   constants bounded by $M$, $|\langle\kappa\rangle-1|\le\delta$,
   $$d:=\|\kappa-\langle\kappa\rangle\|_{H^8}+\|\tau\|_{H^8}\le\delta\quad\text{and}\quad
   \|\kappa-\langle\kappa\rangle\|_{H^9}+\|\tau\|_{H^9}\le\Lambda d$$
   is a circle ($\langle\cdot\rangle$ is the mean). The first target asks for this without the last condition.

## What is wanted, in order of value

1. The first target: a proof, or a counterexample (non-circular closed solutions converging to a circle in every
   $C^k$), or an exact account of why it fails.
2. The question itself, or a natural special case of it: for instance $a_G=0$; or all seven constants $0$, where $m$
   drops out and the equations involve $\kappa$ and $\tau$ alone (helices still solve them); or planar curves.
3. Structure behind the rigidity: a variational principle, a conservation law, an integral identity around the
   closed loop with a sign.

## How to work

The user asks for geometry and beauty. Work with invariant objects: the space curve, its frames and normal
connection, the curve $\mu$ in the hyperbolic plane. Look for variational structure, analogies with closed elastic
curves or with integrable curve flows, integral identities around the closed loop, and positivity. Coordinate and
Taylor expansions are not the tool here, nor long case analyses: a short, beautiful argument for a special case
beats a long case analysis.

Known result 3 works frequency by frequency, which is why it needs the frequency bound. An identity or monotone
quantity around the closed loop controls all frequencies at once: seek the first target through item 3 of "What is
wanted", not through high-frequency analysis.

Python 3.12 with sympy and mpmath is at `~/Code/lanes/.venv/bin/python`. Use it to verify identities (exact
symbolic checks a reader can rerun in seconds), not for Gröbner bases or elimination. Singular is installed, but do
not use it for elimination either.

`result.md` is for a mathematician: statements, complete proofs, and what failed, with its exact scope.

## Setup

- Time limit: 4 hours from the start; the start time is added below.
- Cores: 8 (0-7). Memory: 4 GB for all your processes together. No cluster.

## Setup at the start

- Started: 2026-12-01 11:00 (workstation time; the command date shows it). Time limit: 4 hours, until 2026-12-01 15:00.
- Cores: 8 (0-7). Memory: 4096 MB for all your processes together.
- Resumed 2026-12-01 12:33: the time limit now ends at 2026-12-01 14:33.
