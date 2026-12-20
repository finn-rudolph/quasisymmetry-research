# M292 result · the meeting angle is a Painlevé III exponent; closure on Γ₀, Γ₁, Γ₃ is an unlikely intersection

20 December 2026. Everything here is **CLAIM**: proofs are written in [structure.md](structure.md) and checked
numerically by this lane only (internally checked, not independent). Nothing has been refereed.

## Answer to the brief's question

**There is no structural reason for the meeting angle to be rational, and none for it to be irrational, on
$\Gamma_0,\Gamma_1,\Gamma_3$.** The structure of the angle is now explicit, and it shows where the two sides live:

- The closure web belongs to the **holonomy** of the frame connection of the conic. It is a Painlevé III structure:
  the angle is the exponent of a Painlevé III transcendent at the origin, the screw pitch is a Jacobi field of the
  same transcendent, and closed curves are its conjugate points with rational exponent.
- The QS curves $\Gamma_j$ are algebraic conditions on the **coefficients** of the same connection. The map from
  coefficients to holonomy is the transcendental Riemann–Hilbert map of Painlevé III.

So closure is not decided. It is decided for $q=1$ (impossible), and otherwise reduced to one named statement, (U)
below, which is a transcendence statement of a type with no known method. What was asked for under "if it fails" is
delivered; what was asked for under "if it works" is delivered only as the reduction.

## 1. Results

Notation ([structure.md §0](structure.md#0-variables)): $A=\cosh\rho$, $\varphi=\omega(l-l_0)$, $r=\alpha/\omega$,
$p=\cosh(\rho/2)/\omega$, $q=\sinh(\rho/2)/\omega$, $x=2\sqrt{pq}$, $s=\log x$, $U=\log(p/q)=\log\coth(\rho/2)$.
$\Theta$ = meeting angle (up to $\theta\mapsto\pi-\theta$), $z$ = pitch of the cell's screw motion in units of
$1/\omega$. The lines meet iff $z=0$.

| # | Statement | Level | Files |
|---|---|---|---|
| 1 | **Sym formula.** $z=2\,\partial\Theta/\partial r$. The torsion offset $\alpha$ is the spectral parameter of the Zakharov–Shabat system of the two-frequency curvature; the meeting surface is the critical set of its quasi-momentum. | proof; numerical to $10^{-25}$, 3 points | [structure §1](structure.md#1-the-pitch-is-the-derivative-of-the-angle-in-the-torsion-offset-sym-formula), [sym.py](sym.py) → [sym.txt](sym.txt) |
| 2 | **Isomonodromic field.** $V=(1-r)p\,\partial_p+(1+r)q\,\partial_q+(p^2-q^2)\,\partial_r$ has $V\Theta=0$. It is $U_{xx}+U_x/x+\sinh U=0$, $r=-\tfrac12xU_x$: Painlevé III ($D_6$, $\theta_0=\theta_\infty=0$). In the brief's variables $\rho_s=2r\sinh\rho$, $(\log\omega)_s=r\cosh\rho-1$, $r_s=\omega^{-2}$. | proof with an exact zero-curvature identity; numerical to $10^{-13}$ | [structure §2](structure.md#2-an-algebraic-vector-field-that-preserves-the-angle), [isomono.py](isomono.py) → [isomono.txt](isomono.txt) |
| 3 | **Angle = exponent.** Each orbit of $V$ comes out of a fixed point $(p,q,r)=(0,0,r_0)$, $|r_0|<1$, and $\Theta=\tfrac\pi2(1+r_0)$. $\Theta=\pi p/q$ iff the two repelling rates $1\mp r_0$ at that fixed point are commensurable. | proof; numerical: 16 points in float64 (max error $10^{-9}$, typically $10^{-14}$), 2 points to the 28 digits printed | [structure §3](structure.md#3-the-angle-is-the-exponent-of-the-orbit-at-the-origin), [exponent.py](exponent.py) → [exponent.txt](exponent.txt), [exponent_mp.py](exponent_mp.py) → [exponent_mp.txt](exponent_mp.txt) |
| 4 | **$q=1$ is impossible** ($\Theta\in(0,\pi)$ for $A>1$): a second proof of X312's statement, by the Lyapunov function $r^2+p^2+q^2$ of $V$. | proof | [structure §3](structure.md#3-the-angle-is-the-exponent-of-the-orbit-at-the-origin) |
| 5 | **Pitch = Jacobi field.** $z=\pi J(x)$, where $J''+J'/x+\cosh(U)J=0$, $J(0)=1$, along the orbit. Meetings are the zeros of $J$: the conjugate points of the family of orbits with the same exponent. | proof; numerical to $10^{-12}$ (16 points) | [structure §4](structure.md#4-the-pitch-is-a-jacobi-field-meetings-are-conjugate-points), [jfield.py](jfield.py) → [jfield.txt](jfield.txt) |
| 6 | **Sheets.** Every orbit has infinitely many meetings $x_1<x_2<\dots$, simple, with $x_m\le j_{0,m}$ (Bessel zeros). The meeting surface is $\bigsqcup_mS_m$, each sheet a graph over the orbit space $(r_0,c_0)\in(-1,1)\times\mathbb R$, on which the closure web is the family of lines $r_0=2p/q-1$. | proof (Sturm); the bound holds at all 216 resolved recorded meetings, margin $\ge0.10$ | [structure §4](structure.md#4-the-pitch-is-a-jacobi-field-meetings-are-conjugate-points), [datacheck.py](datacheck.py) → [datacheck.txt](datacheck.txt) (a) |
| 7 | **All closed curves of the family** $\leftrightarrow$ triples $(p/q,c_0,m)$, up to similarity and reflection. | proof (contraction argument, [structure §3](structure.md#3-the-angle-is-the-exponent-of-the-orbit-at-the-origin), Proposition 3′); 63 curves checked to $10^{-11}$ | [closed.py](closed.py) → [closed.txt](closed.txt) |
| 8 | **Contact structure.** At a meeting $d\Theta=\tfrac\pi4J_s\,\eta$ with the algebraic contact form $\eta=dU+2r\,ds$. The web is the set of rationally labelled leaves of the characteristic foliation of the meeting surface; web curves are the 1-jets of the envelopes of the solution graphs with fixed exponent. | proof; numerical to $10^{-6}$–$10^{-9}$ relative at 6 meetings | [structure §5](structure.md#5-contact-structure-envelopes-and-the-differential-of-the-angle-at-a-meeting), [local.py](local.py) → [local.txt](local.txt) |
| 9 | **Connection formula.** $\sin\Theta=\cosh(c_0'/2)\,e^{-\pi c^2/16}$, $c^2=\lim x(U^2+U_x^2)$ the amplitude at $A\to\infty$ on the orbit, $c_0'=c_0-6r_0\log2+2\log[\Gamma(\tfrac{1-r_0}2)/\Gamma(\tfrac{1+r_0}2)]$. | numerical CLAIM; the formula was guessed and fits to $O(1/X)$ at 6 orbits | [structure §6](structure.md#6-the-connection-formula-at-large-a-numerical-claim-the-formula-was-guessed), [connection2.txt](connection2.txt) |
| 10 | **The QS surfaces are not invariant.** None of $F=0$, $D_0=0$, $D_1=0$ ($\Gamma_0,\Gamma_1$) and $F_s=0$ ($\Gamma_3$) is invariant under $V$. | exact over $\mathbb Q$ (pseudo-remainders nonzero) | [qs_vs_p3.py](qs_vs_p3.py) → [qs_vs_p3.txt](qs_vs_p3.txt) |
| 11 | **Recorded meetings in the new coordinates** $(x,U,r_0,c_0,m)$: 216 of the 231 recorded ones ($\Gamma_0$ 4, $\Gamma_1$ 25, $\Gamma_3\alpha$ 12, $\Gamma_3\beta$ 175). Along an arc the sheet index $m$ rises by exactly one from meeting to meeting: $m=2,\dots,23$ on the large-$A$ arc of $\Gamma_1$, $1,\dots,12$ on $\Gamma_3\alpha$, $10,\dots,166$ without a gap on the long arc of $\Gamma_3\beta$. $\Gamma_j$ crosses the meeting surface transversally with $d\Theta/dt\ne0$, and is not Legendrian (7 meetings of $\Gamma_0,\Gamma_1$). | numerical, float64, on other lanes' float data | [meetings.py](meetings.py) → [meetings.txt](meetings.txt), [qs_vs_p3.txt](qs_vs_p3.txt) |
| 12 | **The same statements in the brief's terms.** By the Frenet equations with $k,\tau$ as in the brief: $\theta$ and the separation $d$ of the two normal lines agree with $\Theta$ (up to $\theta\mapsto\pi-\theta$) and $|z|/\omega=2|d|$; $\theta$ is constant along the flow written in $(\rho,\omega,r)$. | numerical to $10^{-12}$ (6 points) and $10^{-14}$ (2 orbits); independent of the one-harmonic frame | [frenet_check.py](frenet_check.py) → [frenet_check.txt](frenet_check.txt) |

The brief's two observations are contained in the one-harmonic frame of [X312 harmonic.md](../X312/harmonic.md), which
predates the brief; in that frame the first-order cross-section is a fixed ellipse (exact, [local.txt](local.txt)).

## 2. What this says about the structure

**The data patterns, explained** (heuristic where marked).

| Pattern in the brief | Explanation |
|---|---|
| $\Gamma_1$, $\Gamma_3\alpha$ at large $A$: $\theta/\pi\to\tfrac12$, alternating sides | Large $A$ is $x\to\infty$, $U\to0$: the orbits through $\Gamma_j$ approach the trivial solution $U\equiv0$ (planar curve, $r_0=0$, $\Theta=\pi/2$). Linearised: $r_0=rJ_0(x)-\tfrac12xUJ_1(x)$ and $J=J_0(x)$, so meetings sit near Bessel zeros and $r_0\approx-b\,J_1(j_{0,m})$ alternates in sign with $m$. Agrees with X312's $a_j=\pi j+3\pi/4$, $\cos\Theta_j=\pm1/(2\sqrt{t_*j})$. |
| $\Gamma_1$ toward $A\to1$: nearly parallel lines | $|r_0|\to1$, the edge of the orbit space, never reached (result 4). In result 9 this is amplitude $c\to\infty$. Heuristic; X312 has the rate. |
| $\Gamma_3\beta$: 175 meetings, folded angle in $[0.009,0.41]$ | $m$ runs from 3 to 166, and the amplitude falls along the long arc ($c^2=8.2,\,3.9,\,2.8$ at $A=3.1,\,7.8,\,14.0$). Result 9 reproduces $\sin\Theta$ there to $10^{-4}$ or better ([datacheck.txt](datacheck.txt) (b), 7 meetings on all three curves). |
| $\Gamma_0$: four meetings | Sheets $m=1,1,2,2$. |

**Why no structure links the QS curves to the web.**
- The QS rows are conditions on the connection form $c(\varphi)=(b\sin\varphi,a\cos\varphi,r)$ in the moving frame:
  algebraic, over $\mathbb Q$. Closure is a condition on its holonomy. The only algebraic object the holonomy side
  provides is the foliation by orbits of $V$, and the QS surfaces are not invariant under it (result 10).
- No leaf $\{\Theta=\text{const}\}$ is an algebraic surface, since a Painlevé III transcendent satisfies no first-order
  algebraic equation (Umemura–Watanabe irreducibility; cited, not checked here). The meeting surface is not
  algebraic either (infinitely many sheets).
- **Closure is unstable.** On each sheet the angle is a coordinate, so every meeting point of $\Gamma_j$ is a limit
  of closed curves of the family, and $d\Theta/dt\neq0$ along $\Gamma_j$ there. An arbitrarily small analytic change of
  the QS curve creates or destroys closure. Hence no argument that survives small perturbations (signs, inequalities,
  topology, dimension counts, asymptotics at an end) can prove closure or non-closure. A proof must use the exact
  arithmetic of $\Gamma_j$.

**The named statement.**

> **(U)** For $j\in\{0,1,3\}$ no real point of $\Gamma_j$ in the domain is a zero of the Jacobi field $J$ of a
> Painlevé III orbit whose exponent $r_0$ is rational.

Closure on strict fourth-order jets holds nowhere iff (U) holds (given M278 Theorem 1(b) and its hypotheses). A
counterexample lives exactly at a point of $\Gamma_j\cap S_m$ with $r_0=2p/q-1$, for some sheet $m\ge1$ and some
$q\ge2$: a point where the projection of $\Gamma_j$ to the $(A,\omega)$-plane meets the $m$-th caustic of the orbits out
of the resonant fixed point $(0,0,2p/q-1)$, with $\alpha/\omega$ equal to minus half the caustic's slope.

**Why (U) is of a known hard type.** Already the linearised model at the large-$A$ end asks whether
$b_*J_1(j_{0,m})\cdot(1+\dots)$ is rational, with $b_*$ algebraic and $j_{0,m}$ a zero of $J_0$. Siegel–Shidlovskii
gives transcendence of Bessel values at algebraic arguments only; at a Bessel zero the argument is transcendental. The
true statement replaces Bessel functions by Painlevé III connection data (result 9: $\Gamma$-values at
$(1\pm r_0)/2$, $\log2$, $\pi$), at points that are themselves transcendental. Heuristic assessment: (U) is true,
because it asks a curve to meet a countable family of curves in 3-space, and unprovable with present methods.

**For the round's aim:** nothing changes. Closure cannot replace level six, as the brief notes said.

## 3. What failed, and scope

- **Deciding closure.** Not achieved for any $q\ge2$ on any $\Gamma_j$. What is shown: the obstruction is arithmetic
  (instability above). What might still work: nothing structural that I can see; a certified scan can exclude
  denominators in a window only, which the brief rules out as a method.
- **$q=2$ by coexistence.** $\Theta=\pi/2$ is one real condition (the orbit is regular at the origin, $r_0=0$): in
  SU(2) a single periodic solution forces all to be periodic, so there is no extra coexistence condition. $q=2$ closed
  curves exist in the family ([closed.txt](closed.txt), nine examples). Whether $\Gamma_j$ meets one is part of (U).
- **An algebraic link.** Tested and absent in the forms tried: invariance of the QS surfaces under $V$ (exact, fails),
  $\Gamma_j$ Legendrian (numerical, fails), stationarity of $\Theta$ along $\Gamma_j$ at meetings (numerical, fails).
  Not tested: Bäcklund/Schlesinger images of $\Gamma_j$.
- **Result 9** is a fitted guess, and the row $r_0=0.95$ of [connection2.txt](connection2.txt) is not converged.
- **Charts.** In the brief's variables $(A,\omega,\alpha)$ an orbit of $V$ reaches $A=\infty$ at finite $s$: it crosses
  $U=0$ (a planar curve with $k_{\min}=0$) into the mirror family. $(p,q,r)$ are the global coordinates
  ([frenet_check.txt](frenet_check.txt) shows one such exit).
- **Float limits.** For $|r_0|>1-10^{-6}$ (15 near-parallel meetings, 14 of $\Gamma_1$ and one of $\Gamma_0$, in
  [meetings.txt](meetings.txt)) $r_0,c_0$ are not resolved; the transcript shows overflow warnings there. The Stokes,
  Mathieu and Smyth-surface remarks in [structure §2](structure.md#2-an-algebraic-vector-field-that-preserves-the-angle)
  are derivations without a computation.
- The meeting points of other lanes were read as floats; nothing here certifies them.

## 4. Runs and requests

No unfinished runs. No cluster request was made.

## 5. Proposed additions to `b99627ae` (CLAIM, for a referee)

1. For $A>1$: $\Theta=\tfrac\pi2(1+r_0)$, $z=\pi J$, with $r_0$, $J$ as in results 3 and 5; closed curves of the conic
   family are the zeros of $J$ on orbits with rational $r_0$.
2. Closure on $\Gamma_0,\Gamma_1,\Gamma_3$ is equivalent to the failure of (U); it is unstable under perturbation of
   the curve.
3. $q=1$ never occurs (second proof).

A referee can re-derive 1 from the two-line system $p_s=(1-r)p$, $q_s=(1+r)q$, $r_s=p^2-q^2$ and the frame
$B'=B\,\widehat{(b\sin\varphi,a\cos\varphi,r)}$ alone.

## 6. Not pursued; what I would do next

- **Referee pass on Theorems 1–7** (2 h, one core): they are short and self-contained.
- **Prove result 9** from the Riemann–Hilbert problem, or match it with Its–Novokshenov and with Its, Miyahara,
  Yattselev (arXiv:2410.22440, real sinh-Gordon Painlevé III $D_6$; conventions not compared). 2–4 h.
- **Existence of closed literal jets** (M278 Proposition 2 is numerical for closure): on the surface $\Sigma$ the
  angle varies along $\Sigma\cap S_m$, so an interval certificate of two meeting points with different $\Theta$ on one
  arc proves closure by the intermediate value theorem. 2 h with X158's closure tool.
- **Identify the sheet index $m$** with the eigenvalue index of X312's Jacobi matrix (jacobi.md §1). 1 h.
- **The image of $\Gamma_j$ in the orbit space** $(r_0,c_0')$: on the large-$A$ ends it spirals into $(0,0)$ along
  two rays of algebraic slope $-\pi r_*/b_*$ (linearised; not checked numerically).

## 7. Reproduction

From the repository root, each through `swarm/sw run M292 swarm/M292/<script>`:
`sym.py` (3 min), `exponent_mp.py` (several min), `isomono.py`, `exponent.py`, `jfield.py`, `closed.py`, `local.py`,
`qs_vs_p3.py`, `frenet_check.py` (seconds each), `meetings.py 400` (3 min), then `datacheck.py`; `connection.py`,
`connection2.py` (1 min each). Each transcript is the `.txt` of the same name. Shared code:
[lib.py](lib.py) (frame), [p3.py](p3.py) (orbits and Jacobi field).
