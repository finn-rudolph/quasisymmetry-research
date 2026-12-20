# M295 result: no closed-form example; which explicit classes are excluded, and what a closed form would need

**Outcome.** I found no closed-form field with properties 1–5, analytic or smooth. The lane delivers the brief's
second option: theorems and exact computations that rule out named explicit classes, each with the point where it
fails. No construction that keeps a rotation near $S$ was found or used either (addendum, last bullet).

Evidence levels below: **exact** = finished exact computation in this directory; **CLAIM** = proof by hand in this
file, checked only by me (internally checked where a script covers the algebra); slices are marked as slices and say
nothing about exceptional parameter values. Nothing here is refereed.

| # | Statement | Class | Level | File |
|---|-----------|-------|-------|------|
| A | A closed line of $\nabla(\varphi+h)$, $h$ entire harmonic, that is a trigonometric polynomial in line time has $h$ constant on it | analytic vacuum | CLAIM | §2 |
| A-mirror | Reflection class: if all lines of one invariant torus are trigonometric polynomials, then $B=\nabla\varphi$ | analytic vacuum | CLAIM | §2 |
| A′ | Wire + entire class: a finite-harmonic line-time chart on an open set forces $B=\nabla\varphi$ | analytic vacuum | CLAIM | §2 |
| A″ | Entire fields (any current, any pressure): a trigonometric-polynomial line has $|B|$ constant on it | analytic | CLAIM | §2 |
| K1 | Class $\mathcal K$ (vacuum or force-free, any smooth $\lambda$ on $D$) with one line-time harmonic is $c\nabla\varphi$ or the planar confocal-ellipse field | analytic and smooth | CLAIM, algebra exact | §3, `k1_check.py` |
| KK | Class $\mathcal K$ with harmonics $\le K$: either vacuum with $|c_K\cdot c_K|$ constant and no (R) line at all, or the top coefficient is null everywhere | analytic and smooth | CLAIM | §3 |
| T | Mirror tower: $1/|B|=w+N_2\tau^2+N_4\tau^4+\dots$ with explicit $N_2,N_4$ | analytic vacuum | exact on 6 random jets + derivation | §4, `tower.py` |
| E1 | No (R) torus for every $h$ of degree $\le2$; each of the three homogeneous cubic modes alone; every two-term mode-2 seed $b\,r^2+c\,r^2(6z^2-r^2)$; two circle-seed rays, at every amplitude | analytic vacuum | exact | §4, `exclude.txt` |
| E2 | General cubic $h$ and three coplanar wires: no (R) torus on 8 random rational slices each | analytic vacuum | exact on slices | §4, `exclude.txt` |
| H | Degree-0 homogeneous potentials (wires through one point, arbitrary holomorphic data): no candidate without symmetry | analytic vacuum | CLAIM | §5 |
| P | Sphere-tangent force-free family with a free profile $\lambda=\pm\Theta'(\rho)$: explicit, nonsymmetric, but no invariant torus unless $\Theta$ is constant | analytic or smooth | identities exact, no-torus CLAIM | §5, `k1_check.py` |

Scripts: `tower.py` → `tower.txt` (ALL OK), `exclude.py <family>` → `exclude.txt`, `k1_check.py` → `k1_check.txt`
(31 lines, all PASS). Each runs in under a minute with `swarm/sw run M295 swarm/M295/<script>`.

---

## 1. Setting and two reformulations

Class $\mathcal K$ as in M183 Prop. A: constant pressure, all lines closed, line-time chart $X(y,\tau)$ with
$X_\tau=B/F$, $F=|B|^2$, $B^\flat=d\tau+\beta$, $\iota_B d\mathrm{Vol}=\omega$, $d\beta=\lambda\omega$. In the chart
this is
$$X_i\cdot X_\tau=\beta_i(y)\,|X_\tau|^2\quad(i=1,2),\qquad \det(X_1,X_2,X_\tau)=\mu(y)\,|X_\tau|^2,\qquad F=1/|X_\tau|^2 .\tag{1.1}$$
For a vacuum field $B=\nabla\Phi$, line time is the potential: $d\Phi/d\tau=1$.

**(a) Vacuum is a shape problem.** The harmonic field tangent to a torus $S$ in the solid torus it bounds is unique
up to scale. So "vacuum and QS on $S$" is a condition on $S$ alone. Type (R) on $S$ reads
$G:=\operatorname{Hess}\Phi(\nabla\Phi,\nabla\Phi)=\tfrac12B\cdot\nabla F=0$ on $S$. Since the mean curvature of an
equipotential surface is $-G/|\nabla\Phi|^3$, an (R) torus is a torus of closed lines along which every equipotential
surface has zero mean curvature. On $S$ itself the condition says that $\Phi|_S$ has orthogonal coordinates
$(\sigma,\tau=\Phi)$ with first fundamental form $E(\sigma,\tau)d\sigma^2+d\tau^2/F(\sigma)$: geodesic curvature of a
line times the distance to the neighbouring line is constant along the line. Locally near any analytic $S$ with such
a foliation a vacuum (R) field exists (Cauchy–Kovalevskaya); the whole difficulty is the regular continuation to the
axis, which fixes $\Phi|_S$ through a Neumann problem.

**(b) Reflection class.** $\Phi=\varphi+h$ with $h$ harmonic and odd in $y$. Then $B$ is normal to the plane $y=0$,
every line that links the $z$-axis is closed, and every reflection-symmetric torus around the $z$-axis has all lines
closed. Data: $k(x,z)=h_y(x,0,z)$ on the half-plane $P=\{y=0,x>0\}$, $|B|=g=1/x+k$ there, $w=1/g$. With M183 Lemma
C2 (reflection-closed fields have (T) candidates only for $M=0$) and X149 (no $M=0$ torus in a filled vacuum for
"azimuth plus finitely many corrections"), only type (R) is left in this class. §4 treats it.

---

## 2. Finite line-time harmonics in closed-form vacuum fields (Theorems A, A′, A″)

This is the answer, in vacuum, to the brief's "if it fails" example and to target 1 of the addendum. "Entire" means:
real analytic on $\mathbb R^3$ with a holomorphic extension to $\mathbb C^3$ (polynomials, exponential-trigonometric
and Bessel-type harmonic functions regular on the $z$-axis).

**Theorem A (CLAIM).** Let $B=\nabla(\varphi+h)$, $\varphi$ the azimuth, $h$ entire harmonic. Let $X(\tau)$ be a
closed line in line time, of period $2\pi m$, and suppose $X(\tau)=L(e^{i\tau/m})$ with $L$ a vector of Laurent
polynomials. Then $h\circ X$ is constant and $\varphi\circ X=\tau+\text{const}$.

*Proof.* Put $t=e^{i\tau/m}$, $\xi=(x+iy)\circ L$, $\eta=(x-iy)\circ L$ (Laurent polynomials) and $H=h\circ L$,
holomorphic on $\mathbb C^*$ because $h$ is entire. On $|t|=1$ we have $\varphi+h=\tau+c$ and
$e^{2i\varphi}=\xi/\eta$, so
$$e^{2iH(t)}=c'\,t^{2m}\,\eta(t)/\xi(t)\qquad(|t|=1).$$
Both sides are meromorphic on $\mathbb C^*$, so the identity holds there. The left side has no zeros or poles on
$\mathbb C^*$, so the rational function on the right is a monomial $c''t^{n}$. Then $2iH=\log c''+n\log t$ is
single-valued on $\mathbb C^*$ only for $n=0$. So $H$ is constant. ∎

**Corollary A-mirror (CLAIM).** In the reflection class with $h$ entire: if every line of one invariant torus $S$
around the $z$-axis is a trigonometric polynomial in line time (no common bound on the degree is needed), then
$B=\nabla\varphi$. *Proof.* Each line of $S$ crosses $y=0$, where $h=0$, so $h=0$ on $S$ by Theorem A. $h$ is
harmonic in the solid torus bounded by $S$, so $h\equiv0$. ∎ This covers type (R) and type (T), one torus, no
assumption on the other lines.

**Theorem A′ (CLAIM), no mirror.** $B=\nabla(\varphi+h)$, $h$ entire harmonic. If all lines through an open set are
closed trigonometric polynomials in line time, then $B=\nabla\varphi$. *Proof.* By Theorem A, $B\cdot\nabla h=0$ on
the open set, so everywhere off the axis: $\nabla\varphi\cdot\nabla h=-|\nabla h|^2$, that is
$h_\varphi=-r^2|\nabla h|^2\le0$. On every circle around the $z$-axis $\oint h_\varphi\,d\varphi=0$, so
$\nabla h\equiv0$. ∎ So the class "wire plus entire harmonic" has no finite-harmonic line-time chart at all except
the wire field.

**Theorem A″ (CLAIM), any current and pressure.** Let the components of $B$ extend to entire functions on
$\mathbb C^3$ (for example $\nabla h$, or any solution of $\operatorname{curl}B=\lambda B$ with constant $\lambda$ on
all of $\mathbb R^3$). If a closed line is a trigonometric polynomial in line time, $X=L(e^{i\tau/m})$, then $|B|$
is constant on it. *Proof.* $F(L(t))\cdot(-t^2L'(t)\cdot L'(t)/m^2)=1$ on $|t|=1$, hence on $\mathbb C^*$, and
$F\circ L$ is holomorphic there. So the Laurent polynomial $t^2L'\cdot L'$ has no zero on $\mathbb C^*$, is a
monomial, and is real and positive on the unit circle, so it is constant. ∎
Consequences: in an entire field a finite-harmonic chart on an open set gives $B\cdot\nabla|B|=0$ there. Type (T)
is then impossible, and in vacuum the field is symmetric by edee85c6. For entire Beltrami fields with $\lambda\neq0$
the conclusion "$|B|$ is a first integral" stands; I did not settle whether it forces a symmetry.

**Where the proofs stop.** They use that $h$, or the field, is holomorphic along the whole complexified line. With
further singularities (several wires, the harmonic-morphism rational class, potentials with branch sets) $F\circ L$
can have poles where the complexified line meets the complex singular set, and the argument only bounds their
number by the degree of $t^2L'\cdot L'$. So a finite-harmonic vacuum example must have complex singularities, beyond
one wire, that the complexified lines of $S$ meet. One wire is not enough (Theorems A, A′).

---

## 3. Finite line-time harmonics in class $\mathcal K$ with current (Theorem K1, Lemma KK)

Here nothing is assumed about the ambient field: only (1.1) with $\lambda$ any smooth function on $D$. So the
statements hold for analytic and for smooth fields.

**Theorem K1 (CLAIM; every Fourier identity used is checked exactly in `k1_check.py`, 11 lines PASS).** Let
$X=x_0(y)+a(y)\cos\tau+b(y)\sin\tau$ be a class-$\mathcal K$ chart on a connected open $D$ (rank 3). Then $B$ is
$c\nabla\varphi$ (coaxial circles) or the planar field with confocal ellipses as lines. Both are symmetric.

*Proof sketch.* Write $|X_\tau|^2=A+C\cos2\tau+S\sin2\tau$ with $A=(|a|^2+|b|^2)/2$, $C=(|b|^2-|a|^2)/2$,
$S=-a\cdot b$.
1. First harmonics of the first equation of (1.1): $a\cdot\partial_ix_0=b\cdot\partial_ix_0=0$. So $x_0$ has rank
   $\le1$: the centres lie on a curve and each line is an ellipse in the normal plane of that curve. (If $x_0$ is
   constant, $\det(X_1,X_2,X_\tau)$ has odd harmonics only and $|X_\tau|^2$ even ones: degenerate.)
2. Second harmonics: $\partial_iS=-2\beta_iC$, $\partial_iC=2\beta_iS$. So $e^2=C^2+S^2$ is constant. If $e\ne0$,
   $\beta=-d\chi/2$ with $C+iS=e\,e^{i\chi}$, so $d\beta=0$ and the field is vacuum. If $e=0$ all lines are circles
   run at constant speed.
3. Volume equation with the centre curve of curvature $(\kappa_a,\kappa_b)$ in a Bishop frame:
   $\det=(1-\kappa\cdot w)\,(D_0+D_c\cos2\tau+D_s\sin2\tau)$, $w=a\cos\tau+b\sin\tau$ in the frame. The third
   harmonics vanish iff $(\kappa_a^2+\kappa_b^2)(D_c^2+D_s^2)=0$, and with $D_c=D_s=0$ the first harmonics are
   $-\kappa D_0$, which must vanish while $|X_\tau|^2$ has no first harmonic. So the centre curve is straight.
4. Straight centre line, lines in parallel planes: $B_z=0$ and the field is planar. $e=0$ gives uniform coaxial
   circles, $B=c\nabla\varphi$. $e\ne0$ gives $x+iy=P_0e^{if}+Q_0e^{-if}$ with $f$ the complex potential: confocal
   ellipses. ∎

**Lemma KK (CLAIM).** Let $X=\sum_{|k|\le K}c_k(y)e^{ik\tau}$, $c_{-k}=\bar c_k$, be a class-$\mathcal K$ chart on a
connected $D$, $K\ge1$, and $q=c_K\cdot c_K$ (complex bilinear product). The harmonic $2K$ of the first equation of
(1.1) is $\partial_iq=2iK\beta_iq$. Hence:
- either $q\ne0$ everywhere, and then $|q|$ is constant, $\beta=d(\arg q)/2K$, $d\beta=0$: the field is vacuum;
- or $q\equiv0$: the top coefficient is a null vector, $c_K=u+iv$ with $|u|=|v|$, $u\perp v$.

On a line of type (R), $|X_\tau|^2$ is constant, so its harmonic $2K$, which is $-K^2q$, vanishes. So:
**a finite-harmonic chart with $\lambda\not\equiv0$, or with one (R) line, has a null top coefficient everywhere;
a finite-harmonic vacuum chart with $q\ne0$ has no (R) line at all.**

I did not classify $K\ge2$ with null top coefficient. That is the open part of target 1 of the addendum for fields
with current. For vacuum fields in the wire + entire class it is closed by Theorem A′, and for all entire fields it
is reduced to $B\cdot\nabla|B|=0$ by Theorem A″.

---

## 4. The reflection class: an explicit tower of conditions and exact exclusions

**Tower (hand derivation; exact check in `tower.py`, 6 random rational jets, both formulas match).** Along the line
through $(x,0,z)\in P$, in line time $\tau=\Phi$,
$$\frac1{|B|}=N(\tau)=w+N_2\tau^2+N_4\tau^4+\dots,\qquad N_2=-\tfrac12w^2\Delta w,\qquad
N_4=\tfrac14\big(w^2K_3+w^3(\Delta w)^2\big),$$
$$3K_3=\tfrac12\Delta(w^2\Delta w)-\operatorname{Hess}w(\nabla w,\nabla w)+\tfrac12|\nabla w|^2\Delta w
-\tfrac12w\,\nabla w\cdot\nabla\Delta w-2w\,|\operatorname{Hess}w|^2,$$
with the flat operators of the $(x,z)$ plane. Derivation: the equipotential foliation of flat space with lapse
$N=1/|\nabla\Phi|$ obeys $\gamma_\tau=2NA$, $A_\tau=-\nabla^2N+NA\cdot A$, $N_\tau=N^2\operatorname{tr}A$ (the last
is $\Delta\Phi=0$), with data $\gamma=\delta$, $A=0$, $N=w$ on the mirror plane.

A type (R) torus is $S_C$ for a closed curve $C\subset P$ with $N_2=N_4=\dots=0$ on $C$. The first two conditions:
$$C\subset Z_1=\{\Delta w=0\}\quad\text{and}\quad C\subset Z_2=\{K_3=0\}.$$
With $w=x/(1+xk)$ the numerator of $\Delta w$ is $n_1=-\Delta(x^2k)-x^3k\Delta k+2x^3|\nabla k|^2$ (up to a positive
factor; `exclude.py` computes it without this formula). To first order in $k$, for $h=h_n(r,z)\sin n\varphi$, it is
$-(n/x)(n^2+x\partial_x)h_n$, the first-order condition of X141.

**Two-jet test.** For polynomial or rational $k$, $n_1$ and $n_2$ (numerator of $K_3$) are polynomials in $(x,z)$. A
closed curve in $Z_1\cap Z_2$ forces a common factor of $n_1,n_2$ of positive degree in $z$ (a factor in $x$ alone
gives vertical lines). For a one-parameter family the resultant $\operatorname{Res}_z(n_1,n_2)\in\mathbb Q[b][x]$
must then vanish identically in $x$ at that parameter value, so the real roots of the gcd of its $x$-coefficients
are the only possible exceptions. This is rigorous for every parameter value (a degree drop at a special value
makes the specialised resultant vanish, so no exception is missed).

**Results (`exclude.txt`).**

| Family | $h$ | Result | Scope |
|---|---|---|---|
| `quad` | every $h$ of degree $\le2$: $k=b_0+b_1x+b_2z$ ($b_0$ removed by a shift in $z$) | $Z_1$ is a graph $z=x\,(b_1^2x^2-3b_1+b_2^2x^2)/b_2$: no closed curve. $b_2=0$ is the $z$-independent field | all parameters, exact |
| `cubic1` | $b\,r^3\sin3\varphi$ | $z$-independent; $n_1$ has no $z$ | all $b$ |
| `cubic1` | $b\,z\,r^2\sin2\varphi$ | $\deg n_1,n_2=4,10$; $\operatorname{Res}_z$ of degree 28; coefficient gcd $\propto b^{10}$ | all $b\ne0$ |
| `cubic1` | $b\,r\sin\varphi\,(4z^2-r^2)$ | degrees $5,11$; $\operatorname{Res}_z$ of degree 40; gcd $\propto b^{10}$ | all $b\ne0$ |
| `x141ray` | $[\,b\,r^2\pm r^2(6z^2-r^2)]\sin2\varphi$; by scaling this is every $c_1r^2+c_2r^2(6z^2-r^2)$, $c_2\ne0$ | degrees $6,14$; $\operatorname{Res}_z$ of degree 72; coefficient gcd a nonzero constant | all real $b$, both signs |
| `x141poly` | the same family along five rays through 0 | gcd $\propto b^{20}$ on each ray | consistent with `x141ray` |
| `circle` | $c\,[y\,k_0-y^3/6]$, $k_0=-x/3+z^2/2+\text{const}$, chosen so that the first-order curve is exactly the circle $(x-1)^2+z^2=a^2$, $a=1/3,1/2$ | $Z_1$ has an oval for small $c$; $\operatorname{Res}_z$ of degree 36, coefficient gcd $c^8$ | all $c\ne0$, two values of $a$ |
| `cubic` | general cubic, 5 parameters | gcd$(n_1,n_2)$ of degree 0 | 8 random rational slices only |
| `wires3` | three coplanar straight wires, $g=1/x+I_2/\ell_2+I_3/\ell_3$ | gcd$(n_1,n_2)=1$ | 8 random rational slices only |

The `circle` family shows that the test is not vacuous: the first condition has a closed solution curve and the
second one removes it at every amplitude.

**Lemma B (CLAIM), structure for polynomial $h$.** If $h$ is a polynomial and $S$ is an (R) torus, then $S$ lies in
the algebraic surface $\{r^6G=0\}$ and each line lies in an algebraic curve $A_c=S\cap\{F=c\}$. $x\pm iy$ are Darboux
polynomials of $r^2\nabla\Phi$, so a complexified line never meets the planes $x\pm iy=0$ at an affine point; on
$A_c$, $d\Phi$ is holomorphic and nonvanishing on the affine part with
$(d\Phi)^2=c\,(dx^2+dy^2+dz^2)|_{A_c}$, and at every place at infinity the pole order of $h$ is at most that of the
coordinates. I could not turn this into an exclusion of all polynomial $h$.

**Two smaller exact statements (CLAIM).**
- *Planar rigidity.* For a $z$-independent vacuum field $\Phi=\operatorname{Im}f(\zeta)$, a closed line with $|B|$
  constant that encloses only the wire forces $f=\log(c\zeta+d)$: $\operatorname{Re}(f+\log f')$ is harmonic inside
  and constant on the line.
- *Harmonic $w$.* $w$ harmonic makes $Z_1$ everything, with second condition $-|f''|^2\operatorname{Re}(f'^2/f''+4f)$
  for $w=\operatorname{Re}f$; but regularity of $h$ across $x=0$ forces $w=x$.

---

## 5. Other explicit classes

**H. Degree-0 homogeneous potentials (CLAIM).** $\Phi=\operatorname{Re}f(\xi)$ or $\operatorname{Im}f(\xi)$,
$\xi=(x+iy)/(\rho+z)$, any holomorphic $f$ (wires along rays through one point). $B$ is tangent to spheres and
scaling maps lines to lines with $F\mapsto s^{-2}F$.
- (T): all lines of a candidate share the range of $F$, so $\rho$ is a function of the line on the unit sphere;
  the candidate curve is a graph over an interval of stream-function values and cannot close.
- (R): the scaled copies of a candidate curve sweep an open set of line space (the curve is not scale invariant),
  so $B\cdot\nabla F=0$ on an open set and the field is symmetric by edee85c6.
This extends the homogeneous subcase of c88d7cfc / fed719ab to arbitrary holomorphic data.

**P. A sphere-tangent force-free family with a free profile (identities exact, `k1_check.py`, 18 lines PASS on
three choices of $G$, two points, generic 3-jet of $\Theta$).**
$$B=\nabla\psi\times x,\qquad \psi=\frac{\operatorname{Re}\big(e^{-i\Theta(\rho)}G(\xi)\big)}{\rho},$$
$G$ holomorphic, $\Theta$ arbitrary: $\operatorname{div}B=0$, $\operatorname{curl}B=\lambda B$ with
$\lambda=\pm\Theta'(\rho)$. This is an explicit nonsymmetric force-free family with nonconstant $\lambda$ and a free
(possibly flat) profile. It gives no example (CLAIM): lines are the level curves of $\operatorname{Re}(e^{-i\Theta(\rho)}G)$ on the spheres;
an invariant torus consists of closed regular level curves for an interval of $\rho$; such a curve encloses
logarithmic singular rays of $G$ with total residue $\kappa\ne0$ and needs
$\operatorname{Im}(e^{-i\Theta(\rho)}\kappa)=0$. So $\Theta$ is constant on that interval, and there the field is the
homogeneous vacuum field of H.

**Conformal Killing fields (exact, `k1_check.py`, 2 lines).** For every conformal Killing field $\xi_c$ of
$\mathbb R^3$, $B=\xi_c/|\xi_c|^2$ has $(\operatorname{curl}B)\times B=0$ and
$\operatorname{div}B=(\operatorname{div}\xi_c/3)/|\xi_c|^2$. So it is an equilibrium only for Killing $\xi_c$. In the
round-$S^3$ model ($F\propto(1+|x|^2)^{-2}$, great-circle congruences) the Jacobi determinant of the congruence has
harmonics $\{0,2\}$ and $\sqrt F$ has $\{0,1\}$ along a line: no solution (CLAIM).

---

## 6. What this says about the structure, and what a closed form would need

1. **Finite line-time spectrum of the lines is the wrong ansatz in vacuum.** In the wire + entire class it forces
   $\nabla\varphi$ (A′), on a single torus of the reflection class too (A-mirror), and in every entire field it
   forces $|B|$ constant on the lines (A″). So a closed-form vacuum example has lines with infinite line-time
   spectrum, or complex singularities met by the complexified lines of $S$. This sharpens the brief's suggestion
   "an infinite line-time spectrum of $F$" to: an infinite spectrum of the *positions*, even on (R) lines where
   $F$ has one harmonic.
2. **With current, one harmonic is never enough, and more harmonics need a circular top harmonic.** K1 and KK hold
   for every smooth $\lambda$ on $D$, so the free function of two variables that the addendum points to does not
   help at $K=1$. For $K\ge2$ the problem is open with the constraint $c_K\cdot c_K=0$.
3. **In the reflection class the (R) problem is overdetermined curve by curve.** A closed form needs a common
   component of infinitely many explicit curves $Z_1,Z_2,\dots$; for polynomial and rational data the first two
   already have no common component in every family tried, at every amplitude where the computation is complete.
   Lemma B says such a torus would be algebraic with lines on which $h$ grows at most linearly.
4. **The single-torus vacuum problem is a determined shape problem** (§1a): one equation $G|_S=0$ for one
   unknown function, the shape. To first order around $\nabla\varphi$ it seems to have many solutions: for a closed
   curve $C\subset P$ the condition $(n^2+x\partial_x)h_n=0$ on $C$ is an oblique-derivative problem whose direction
   field has winding number 0, so its index should be 2 (heuristic, not checked). Whether a first-order solution
   continues is decided by the higher conditions; in the `circle` family it does not. A closed form is a solution
   of the nonlinear problem and I see no explicit class closed under it.

## 7. Analytic and smooth, separately

- **Analytic class.** All of §§2, 4, 5 are statements about analytic fields. §3 applies as well.
- **Smooth class.** I found no smooth closed-form example. Which obstruction would a free profile remove? None of
  those found:
  - K1 and KK hold for arbitrary smooth $\lambda$ on $D$ (they never use $d\beta=\lambda\omega$ except to read off
    $\lambda$).
  - The obstructions of §§2 and 4 are local at $S$ in a vacuum region. A flat $\lambda$ or $p$ that is active only
    away from $S$ leaves the field analytic and vacuum near $S$, and the shape problem of §1a near $S$ is unchanged;
    only the continuation to the axis becomes free. That would help if a closed-form *local* nonsymmetric (R) or (T)
    torus were known. None is, and Theorem A-mirror and the tower are exactly statements about that local piece.
  - In $\mathcal K$ a flat join to an azimuthal field is trivial by X167 REVIEW item 10 (Theorem 3 of
    `swarm/X167/ends.md`: if the joining field is parallel to the rotation and every line closes on the other side,
    then $B=C\nabla\varphi$ on a collar). So the gluing mechanism of X167 cannot be combined with $\mathcal K$.
  - Family P is an exact family with a free profile, the ingredient the addendum asks for, but it has no tori.
- **Rotation kept near $S$.** Not constructed. In $\mathcal K$ with $B=c\nabla\varphi$ near $S$ every $S_C$ is a torus
  of revolution; a nonrevolution $S_C$ needs an axisymmetric zero-shear field with nonplanar closed lines and a
  $\psi$-independent line-time profile of $F$, for which I have no closed form.

## 8. What failed, with scope

- Direct search for an example in the reflection class with polynomial $h$ up to degree 4 (mode 2) and cubic
  multi-mode: excluded as in §4. Not covered: polynomial $h$ of higher degree or with more than two terms beyond
  the slices; rational $h$ beyond three coplanar wires on slices; transcendental $h$ (Bessel type) only through
  Theorem A-mirror, which needs trigonometric-polynomial lines.
- Classification of finite-harmonic charts for $K\ge2$: not done (Lemma KK only).
- The transverse windows of X170 ($J=1$ form (2) of rational.md; $J>1$ static top harmonic) and transcendental
  generators: not attempted. In the reflection class (T) is already closed by Lemma C2 and X149.
- Dead ends, each with its reason: $B=B_{\rm sym}+$ a correction vanishing on $S$ (unique continuation in vacuum and
  constant-$\lambda$ classes); congruences of circles (the torus is a normal-circle surface, no handle on the
  filling); Kelvin transforms and complex shifts of the wire (harmonic morphism class or loss of reality);
  coplanar straight wires that are parallel (planar) or concurrent (class H); $B'=g(y)B_0$ in $\mathcal K$ (forces
  $g$ constant); conformal circle fields (§5).

## 9. Runs and requests

No run is unfinished. No cluster request was made.

## 10. Not pursued; what to try next

1. $K=2$ in $\mathcal K$ with null top coefficient: the harmonics $2K-1,\dots$ of (1.1) and the top harmonics
   $3K,3K-1$ of the volume equation are explicit; the $K=1$ proof suggests the centre-curve argument generalises.
2. A theorem for all polynomial $h$ from Lemma B: count the places at infinity of $A_c$ against the linear growth
   of $h$.
3. All-parameter elimination for the general cubic and the three-wire family (the slice computations take
   seconds; the parametric eliminant is a cluster-size job only if done naively).
4. Entire Beltrami fields with $B\cdot\nabla|B|=0$: does it force symmetry? With Theorem A″ this would close the
   finite-harmonic question for all closed-form fields without singularities.
5. The $J=1$ form (2) torus of X170 as a transverse target outside the reflection class.
