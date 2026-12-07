# M149: periodic solutions of a near-axis system

## The problem

*Motivation (one sentence, not part of the statement):* $t$ and $q$ below are the inverse squared curvature and the
normal quadrupole of the magnetic axis of an exactly quasisymmetric vacuum magnetic field, written in arclength; they
are periodic when the axis is closed, and the statement says that periodicity then forces them to be constant when
the axis is elliptic ($h_F<0$).

Everything is real-analytic. The polynomials too long to print are in the directory `rows/`: `rows_q.txt` (the
form used below), and the equivalent chart form in `field.txt`, `rows_chart.txt` (Singular syntax).
`rows/README.md` explains the names and what has been checked; `rows/qform.py` and `rows/laurent.py` (plain Python,
exact) and `rows/load.sing` (Singular) read them.

**Constants.** Fourteen real numbers $\omega\neq0$, $h_F<0$, and $h_{FF},h_{FFF},h_{FFFF},\omega_F,\omega_G,
\ell_{FF},\ell_{FG},\ell_{GG},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$ (in the files `hF hFF hFFF hFFFF omF omG lFF lFG lGG
mFFF mFFG mFGG mGGG`). Put $\delta=-2i\omega$ (`dl`).

**Unknowns.** A period $L>0$ and real-analytic $L$-periodic functions $t\colon\mathbb R\to(0,\infty)$ and
$q\colon\mathbb R\to\mathbb C$. A prime is $d/ds$.

**Derived functions.** $\sigma=\delta t+2(q-\bar q)$, which is purely imaginary;
$$
a=q+\bar q-\tfrac12\delta t-\frac{t'}{2t},\qquad q_0=q,\qquad q_{j+1}=q_j'-\sigma q_j\quad(j\ge0),
$$
and $\bar q_j$ is the complex conjugate of $q_j$ (so $\bar q_{j+1}=\bar q_j'+\sigma\bar q_j$). In the files $q_j$ is
`qj`, $\bar q_j$ is `qbj`, and $t^{-1}$ is `ti`.

**The system (S).**
1. $a'=h_F-a^2-2\delta\,t\,q$.
2. The ten polynomials `C3`, `W11`, `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`, `R5_H22`, `R6_H31`, `R7_H40` of
   `rows/rows_q.txt`, evaluated at $t,t^{-1},a,q_0,\dots,q_6,\bar q_0,\dots,\bar q_6$, $\delta$ and the constants,
   vanish identically on $\mathbb R$.

**Statement (P).** Every solution $(L,t,q)$ of (S) is constant: $t$ and $q$ are constant functions.

**The chart form (equivalent where $q\neq0$).** On an interval where $q\neq0$ put
$$
P=(t,c,d,a,u,v,\eta)=\Bigl(t,\ q,\ \bar q,\ a,\ \frac{q_1}{q},\ \frac{\bar q_1}{\bar q},\
\frac12\Bigl(\frac{q_2}{q}-\frac{\bar q_2}{\bar q}\Bigr)\Bigr).
$$
There, (S) holds if and only if $P'=D(P)$ and $R_0(P)=\dots=R_7(P)=0$, where $D$ is the vector field on
$\{tcd\neq0\}\subset\mathbb C^7$ given in `rows/field.txt` (`D_t, D_c, D_d, D_a, D_u, D_v, D_e`, with $e=\eta$), and
$R_0,\dots,R_7$ are the polynomials `R0_Xi`, ..., `R7_H40` of `rows/rows_chart.txt` (Laurent in $t,c,d$; `ti ci di` are
the inverses). The first four components are
$Dt=t(2(c+d-a)-\delta t)$, $Dc=c(u+\sigma)$, $Dd=d(v-\sigma)$, $Da=h_F-a^2-2\delta tc$, with $\sigma=\delta t+2(c-d)$.
For real data $d=\bar c$, $v=\bar u$, $\bar\eta=-\eta$, and $\bar a=a+\delta t$.

($q$ may vanish at isolated points; there the chart form is undefined and the q-form is not. If $q\equiv0$, see (K3).)

## What is wanted

(P) is true: it follows from a known local theorem (every real solution of (S) on an interval is constant), whose
proof is a long case analysis; it is not given here. Wanted is a new proof of (P), complete and written down, that
**uses the periodicity**: the goal is a proof that is short and understandable, and dynamical, variational, geometric
or topological arguments are preferred to case analysis. Computations you rely on should be short and exact over
$\mathbb Q$ (an identity, a resultant, a unit ideal with its cofactors, a rank). Put every script you rely on next to
`result.md`, with the command that checks it.

Say where your argument uses $h_F<0$, where the reality of the data (bars are complex conjugates), where the
periodicity, and which rows. If you do not reach a full proof, state exactly what you proved (for which solutions,
under which extra hypotheses) and the first case you could not close, with its exact data.

## Known results you may use

All of the following is proved and refereed; you may cite it.

**(K1) Where (S) comes from.** Let $\Gamma$ be a closed magnetic axis of a vacuum field $B=\nabla\chi$ with the hidden
symmetry, normalized to $|B|=1$ on $\Gamma$, and $F=|B|^2$, $G=B\cdot\nabla F$, $H=B\cdot\nabla G$, $W=\det(\nabla
F,\nabla G,B)$. Then $W$ is constant on $\Gamma$; let $W=4\omega\neq0$ there (this holds if $\Gamma$ is elliptic).
Then $H=h(F,G)$ and $W=w(F,G)$ near $\Gamma$, and the thirteen constants are derivatives of $h$ and $\log|w|$ at the
axis. With arclength $s$, curvature $\kappa>0$, torsion $\tau$ and Frenet normal and binormal $n,m$: $t=1/\kappa^2$,
$q=\frac12(\chi_{nn}+i\chi_{nm})$, $a=\kappa'/\kappa+i\tau+2q$, and $\operatorname{Im}a=\omega t$, i.e. $\tau=\omega
t-2\operatorname{Im}q$ and $\sigma=-2i\tau$. Item 1 of (S) is the second-order condition of the expansion of $\chi$
near $\Gamma$, `C3` the third-order one, `W11` and `R0_Xi` (which is $\Xi_4-h_{FFF}$) the fourth-order ones,
`R1_W12`..`R7_H40` the fifth-order ones. The axis is elliptic (surrounded by nested flux tubes) iff $h_F<0$. By (P),
$\kappa$ and $\tau$ are then constant; a closed curve with constant $\kappa,\tau$ has $\tau=0$; and (K2) gives
$h_F>0$. So (P) implies that no such field has a closed elliptic axis.

**(K2) The Riccati identity.** On every solution of item 1, with $x=\operatorname{Re}a$:
$x'=h_F-x^2+\omega^2t^2-4\omega t\operatorname{Im}q$, equivalently $h_F=x'+|a|^2-2\omega\tau t$. Averaged over a
period: $h_F=\langle|a|^2\rangle-2\omega\langle\tau t\rangle$. Also, on every periodic solution of item 1,
$-h_F\oint\kappa^2\,ds=\oint(\kappa'^2+\kappa^2\tau^2-4\kappa^2|q|^2)\,ds$.

**(K3) No quadrupole.** If $q\equiv0$ on an interval, every real solution of item 1, `C3`, `W11` and `R0_Xi` has $t$
constant there, for every sign of $h_F$.

**(K4) Constant curvature.** If $t$ is constant on an interval, every solution of (S) there is constant (also over
$\mathbb C$ with independent bars).

**(K5) Level 5 as first integrals.** `R1_W12`..`R7_H40` are affine in the five constants
$h_{FFFF},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$; on the chart their coefficient matrix has rank
$3+[Da\neq0]+[Db\neq0]$, $b=a+\delta t$. Where $Da\,Db\neq0$, five of the rows solve for the five constants as
rational functions $\Phi$ on the chart, and along a solution of item 1, `C3`, `W11`, `R0_Xi` in that set, all seven
rows hold (for some values of the five constants) iff $\Phi$ is constant along it.

## What is known not to suffice

- **Level 2 is free.** Every closed curve with $\langle\tau/\kappa^2\rangle\neq0$ carries real solutions of item 1
  with $h_F<0$. So sign criteria that use item 1 only cannot decide (P); one such criterion is known (if $q$ never
  vanishes and its direction, corrected by the torsion, turns slowly compared with $|q|$, then $h_F\ge0$).
- **Levels 3 and 4 without `R0_Xi` pointwise.** There are closed embedded real-analytic curves (with $N$-fold
  symmetry) carrying real periodic solutions of item 1, `C3` and `W11` with $h_F<0$ and $q$ nowhere zero, along which
  $\Xi_4$ is not constant; even with $h_{FFF}$ equal to the mean of $\Xi_4$ and with six weighted averages of
  $\Xi_4-h_{FFF}$ that come from the closure of the curve in $\mathbb R^3$ vanishing. So `R0_Xi` must be used
  pointwise, not averaged. Also, where $q\neq0$, item 1 with `C3` has no nonconstant local first integral of finite
  order.
- **Level 4 is not rigid.** There is a real nonconstant solution on an interval of item 1, `C3`, `W11` and `R0_Xi`
  with $h_F<0$ ($t$ constant, the axis a helix; $q$ has a pole at finite $s$, so it is not periodic), which fails
  `R1_W12`..`R7_H40` for every value of the five level-5 constants. So a local argument must use the fifth-order
  rows. Whether item 1, `C3`, `W11` and `R0_Xi` have nonconstant periodic real solutions is not known.
- **Extrema of the curvature.** At a critical point of $\kappa$ on a real non-constant solution with $q\neq0$ and
  $Da\neq0$, the conditions $\Phi'=\Phi''=\Phi'''=0$ ($\Phi$ as in (K5), together with $\Xi_4$) allow $t''$ of both
  signs; at the symmetry point of a solution symmetric under $s\mapsto-s$ (with $\omega_G=\ell_{FG}=0$) even with
  $\Phi''''=0$. A second-derivative test at an extremum of $\kappa$ decides nothing below five derivatives of the
  fifth-order conditions.
- **Reality must be used.** The same equations in Lorentzian signature have a field with a closed elliptic axis and
  an isometric symmetry (equivalently, a complex-valued solution on a real Euclidean tube); an argument that never
  uses that bars are complex conjugates cannot exclude closed elliptic axes. Also, constant real solutions of (S)
  with $h_F<0$ exist (helices with $\tau^2>4|q|^2$, where $h_F=4|q|^2-\tau^2$): (P) cannot come from an inequality
  $h_F\ge0$ for all periodic real solutions; it must separate moving solutions from constant ones.
- **Flatness must be used.** For every closed curve and every real-analytic datum of item 1 with $h_F<0$ there are
  positive-definite curved metrics on a tube around a circle with the whole hidden-symmetry structure, Ricci
  curvature $\mathrm{Ric}(B,B)=0$ and even scalar curvature $0$, and the curve's data on the core; they fail the
  Euclidean third-order row. So item 1 with positivity and these curvature identities does not suffice: the
  Euclidean rows must enter.

## Tools

On this machine: `python3` with the standard library, `numpy` and `scipy` (no `sympy`, no `python-flint`),
`Singular` 4.4, `msolve`, `julia`. `python3 rows/qform.py rows`, `python3 rows/laurent.py rows` and, from `rows/`,
`Singular` with `< "load.sing";` check the loaders (seconds each).

## Setup

Independent lane; Claude Fable, effort xhigh. Time limit 4 hours from the start time below. 2 cores (shared with another lane), 1.5 GB of memory
for all your processes together.

## Setup at the start

- Started: 2026-12-06 22:45 (workstation time; the command date shows it). Time limit: 4 hours, until 2026-12-07 02:45.
- Cores: 2 (14-15). Memory: 1536 MB for all your processes together.
