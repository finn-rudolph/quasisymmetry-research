# M295 result: no closed-form example; which explicit classes are excluded, and what a closed form would need

This file supersedes `result_1.md` (the state at the 12:19 stop). New since then: Theorems K3 and KC (§3) and
finite-harmonic vacuum charts in the harmonic-morphism class (§3).

**Outcome.** I found no closed-form field with properties 1–5, analytic or smooth. The lane delivers the brief's
second option: theorems and exact computations that rule out named explicit classes, each with the point where it
fails. The main ones: (i) in class $\mathcal K$ with at most two line-time harmonics and any current profile,
every type-(R) torus is a torus of revolution (K1, K2); (ii) the same with at most three harmonics (K3), and for any
number of harmonics when the lines of the torus are circles (KC);
(iii) in vacuum fields "wire plus entire harmonic function" no line-time chart with finitely many harmonics exists
except $\nabla\varphi$ (A, A′). No construction that keeps a rotation near $S$ was found or used either (addendum,
last bullet).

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
| K2 | Class $\mathcal K$ with at most two line-time harmonics, any smooth $\lambda$: every type-(R) torus is a torus of revolution with the lines as parallels | analytic and smooth | CLAIM, jet identities exact | §3, `k2_check.py` |
| K3 | The same with at most three line-time harmonics | analytic and smooth | CLAIM, classification by hand (numerically cross-checked); ranks, shape derivative and jet identities exact | §3, `k3_lines.py`, `k3_shape.py`, `k3_circle.py`, `k3_circle2.py` |
| KC | Any number $K$ of line-time harmonics, any smooth $\lambda$: a type-(R) torus whose lines are circles is a torus of revolution | analytic and smooth | CLAIM (induction by hand), exact for $K\le6$ | §3, `circle_general.py` |
| HM | Harmonic-morphism vacuum fields with polynomial data have finite-harmonic line-time charts; for degree 1 there is no (R) line except $\nabla\varphi$ | analytic vacuum | exact for degree 1, CLAIM beyond | §3, `hm_chart.py` |
| KK | Class $\mathcal K$ with harmonics $\le K$: either vacuum with $|c_K\cdot c_K|$ constant and no (R) line at all, or the top coefficient is null everywhere; then $p\,(a+iK\beta)\wedge b=0$ | analytic and smooth | CLAIM, identities exact | §3, `k2_check.py` |
| T | Mirror tower: $1/|B|=w+N_2\tau^2+N_4\tau^4+\dots$ with explicit $N_2,N_4$ | analytic vacuum | exact on 6 random jets + derivation | §4, `tower.py` |
| E1 | No (R) torus for every $h$ of degree $\le2$; each of the three homogeneous cubic modes alone; every two-term mode-2 seed $b\,r^2+c\,r^2(6z^2-r^2)$; two circle-seed rays, at every amplitude | analytic vacuum | exact | §4, `exclude.txt` |
| E2 | General cubic $h$ and three coplanar wires: no (R) torus on 8 random rational slices each | analytic vacuum | exact on slices | §4, `exclude.txt` |
| H | Degree-0 homogeneous potentials (wires through one point, arbitrary holomorphic data): no candidate without symmetry | analytic vacuum | CLAIM | §5 |
| P | Sphere-tangent force-free family with a free profile $\lambda=\pm\Theta'(\rho)$: explicit, nonsymmetric, but no invariant torus unless $\Theta$ is constant | analytic or smooth | identities exact, no-torus CLAIM | §5, `k1_check.py` |

Scripts: `tower.py` → `tower.txt` (ALL OK), `exclude.py <family>` → `exclude.txt`, `k1_check.py` → `k1_check.txt`
(31 lines, all PASS), `k2_check.py` → `k2_check.txt` (22 lines, all PASS), `k3_lines.py <family>` → `k3_lines.txt`
(rank tables of all six families), `k3_shape.py` → `k3_shape.txt` (ALL OK), `k3_circle.py` → `k3_circle.txt`, `k3_circle2.py`
→ `k3_circle2.txt` (ALL OK), `circle_general.py K` → `circle_general.txt` ($K=3,\dots,6$, ALL OK),
`k4_survey.py` → `k4_survey.txt` and `k3_classify_check.py` → `k3_classify_check.txt` (numerical only), `hm_chart.py` → `hm_chart.txt` (degree 1 all PASS; degree 2 stopped at 900 s). Each
except `hm_chart.py` and `k4_survey.py` (about 90 s) runs in under a minute with
`swarm/sw run M295 swarm/M295/<script>`.

**The addendum's primary target** (type (R) in $\mathcal K$, finitely many line-time harmonics, current allowed) is
therefore closed for $K\le3$ with any current profile (K1, K2, K3), closed for every $K$ in vacuum fields of the
form wire + entire (A′) and, by c88d7cfc, in the harmonic-morphism class with rational data (HM), and open for
$K\ge4$ otherwise. There the lines of a nonrevolution (R) torus cannot all be circles (KC), and the constraints of
Lemma KK hold.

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

## 3. Finite line-time harmonics in class $\mathcal K$ with current (Theorems K1, K2, K3, KC, Lemma KK)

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

**Lemma KK (CLAIM; identities exact in `k2_check.py`, parts 1 and 6).** Let
$X=\sum_{|k|\le K}c_k(y)e^{ik\tau}$, $c_{-k}=\bar c_k$, be a class-$\mathcal K$ chart on a connected $D$, $K\ge1$,
and $q=c_K\cdot c_K$ (complex bilinear product). The harmonic $2K$ of the first equation of (1.1) is
$\partial_iq=2iK\beta_iq$. Hence:
- either $q\ne0$ everywhere, and then $|q|$ is constant, $\beta=d(\arg q)/2K$, $d\beta=0$: the field is vacuum;
- or $q\equiv0$: the top coefficient is a null vector, $c_K=u+iv$ with $|u|=|v|$, $u\perp v$.

On a line of type (R), $|X_\tau|^2$ is constant, so its harmonic $2K$, which is $-K^2q$, vanishes. So:
**a finite-harmonic chart with $\lambda\not\equiv0$, or with one (R) line, has a null top coefficient everywhere;
a finite-harmonic vacuum chart with $q\ne0$ has no (R) line at all.**

In the null case write $c_K=f\,n(s)$, $n(s)=(1-s^2,\,i(1+s^2),\,2s)$, so that $s:D\to\mathbb P^1$ is the direction of
the top harmonic, and $dc_K=a\,c_K+b\,m$ with $a=d\log f$, $b=2f\,ds$, $m=n'/2$. With $p=c_K\cdot c_{K-1}$, the
harmonic $3K$ of the volume equation holds identically and, for $K\ge2$, the harmonic $3K-1$ reduces modulo the
harmonic $2K-1$ of the tangential equations to
$$p\;(a+iK\beta)\wedge b=0 .$$
So either $c_K\cdot c_{K-1}\equiv0$, or $(d\log f+iK\beta)\wedge ds=0$ (for instance a fixed direction of the top
harmonic).

**Theorem K2 (CLAIM; every identity used is checked exactly in `k2_check.py`, parts 1–3).** Let
$X=c_0+2\operatorname{Re}(c_1e^{i\tau})+2\operatorname{Re}(c_2e^{2i\tau})$ be an injective class-$\mathcal K$ chart on a
connected $D$, with $\lambda$ any smooth function on $D$. Let $C\subset D$ be a curve of lines with $|B|$ constant on
each line. Then $S_C$ is a surface of revolution and its lines are the parallels. So a chart with at most two
line-time harmonics has no type-(R) torus with property 5, with or without current.

*Proof.*
1. *The lines of $C$ are circles.* On $C$ the harmonics 1 to 4 of $|X_\tau|^2$ vanish:
   $c_2\cdot c_2=c_2\cdot c_1=c_1\cdot c_1=c_2\cdot\bar c_1=0$. Two null vectors of $\mathbb C^3$ that are orthogonal
   are proportional, so if $c_1,c_2\ne0$ then $c_1=\mu c_2$ and $c_2\cdot\bar c_1=\bar\mu|c_2|^2\ne0$. So $c_1=0$
   or $c_2=0$; $c_1=0$ gives period $\pi$ and is excluded by injectivity. Hence on $C$: $c_2=0$,
   $c_1=\tfrac R2(u-iv)$ with $u,v$ orthonormal, the line is a circle of radius $R$ run uniformly, $|B|=1/R$.
2. *First-order data on $C$.* Let $s$ run along $C$ and $n$ across, $e_3=u\times v$. The tangential equations of
   (1.1) on $C$ give: $\partial_sc_0=\ell e_3$ (the centre moves normally to the plane of the circle);
   $\partial_sc_1=\alpha_sc_1+\gamma_se_3$, $\partial_nc_1=\alpha c_1+\gamma e_3$; $\partial_sc_2=0$ and
   $\partial_nc_2=\nu c_1$ (because $c_2\cdot c_2\equiv0$ on $D$ by Lemma KK); and, with
   $B_0=\partial_nc_0\cdot(u+iv)$, $b_3=\partial_nc_0\cdot e_3$, the relation $R\nu=\bar B_0$.
3. *Volume equation on $C$.* $\det(X_s,X_n,X_\tau)=\mu R^2$ with
   $$\det/R=\big(\ell+2\operatorname{Re}(\gamma_se^{i\tau})\big)\big(R\operatorname{Re}\alpha+2\operatorname{Re}(B_0e^{-i\tau})\big)
   -R\operatorname{Re}\alpha_s\,\big(b_3+2\operatorname{Re}(\gamma e^{i\tau})\big).$$
   Harmonic 2: $\gamma_s\bar B_0=0$. Harmonic 1: $\ell\bar B_0+R\operatorname{Re}\alpha\,\gamma_s-R\operatorname{Re}\alpha_s\,\gamma=0$.
   Mean: $\mu=\ell\operatorname{Re}\alpha-b_3\operatorname{Re}\alpha_s+2\operatorname{Re}(\gamma_sB_0)/R$.
4. *$\gamma_s=0$ on $C$.* Where $B_0\ne0$ this is harmonic 2. On an open arc with $B_0=0$ we have $\nu=0$, so
   $c_2=O(n^2)$, and harmonic 1 of the tangential equation in the direction $s$ gives $\partial_sc_0\cdot c_1=O(n^2)$.
   Differentiating in $n$: $\partial_n\partial_sc_0\cdot c_1=-\ell\gamma$. On the other hand
   $\partial_s\partial_nc_0\cdot c_1=\partial_s(b_3e_3)\cdot c_1=-b_3\gamma_s$. So $\ell\gamma=b_3\gamma_s$, and $\ell$
   times harmonic 1 becomes $\gamma_s(\ell\operatorname{Re}\alpha-b_3\operatorname{Re}\alpha_s)=\gamma_s\mu=0$. Since
   $\mu\ne0$ for a chart, $\gamma_s=0$ there. By continuity $\gamma_s=0$ on all of $C$.
5. $\gamma_s=-c_1\cdot\partial_se_3$, so $e_3$ is constant along $C$: the centres lie on one straight line and the
   circles in the planes normal to it. ∎

The proof uses no analyticity. It does not say that the field is symmetric, only that the torus is of revolution,
which is what property 5 forbids.

**Theorem K3 (CLAIM; every rank, shape and jet identity used is exact in `k3_lines.py`, `k3_shape.py`,
`k3_circle.py`, `k3_circle2.py`).** Let $X$ be an injective class-$\mathcal K$ chart with at most three line-time
harmonics on a connected $D$, $\lambda$ any smooth function on $D$, and $C\subset D$ a closed curve of lines with
$|B|$ constant on each line. Then $S_C$ is a surface of revolution and its lines are the parallels.

*Proof.* Write $d_k=ikc_k$ for the coefficients of $X_\tau$, $n_\pm=(1,\mp i,0)$.
1. *Closed constant-speed curves with three harmonics.* A line of $C$ with top harmonic $\le2$ is a circle (K2,
   step 1). If the top harmonic is 3, the harmonics $6,\dots,1$ of $|X_\tau|^2$ give
   $d_3\cdot d_3=0$, $d_3\cdot d_2=0$, $2d_3\cdot d_1+d_2\cdot d_2=0$, $d_1\cdot d_2=0$,
   $2d_3\cdot\bar d_1+d_1\cdot d_1=0$, $d_3\cdot\bar d_2+d_2\cdot\bar d_1=0$.
   Normalise $d_3=n_+$ by a similarity and a shift of $\tau$; then $d_2=\mu n_++\gamma e_3$,
   $d_1=An_++Bn_-+De_3$, and a further shift of $\tau$ with a compensating rotation about $e_3$ makes $\gamma\ge0$.
   The equations become $B=-\gamma^2/4$, $\gamma D=\mu\gamma^2/2$, $4\bar A+4AB+D^2=0$,
   $2\bar\mu+2\mu\bar A+\gamma\bar D=0$, and the cases $\gamma=0$ or not, $\mu=0$ or not, give exactly six
   one-parameter families F1, F2, F3a, F3b, F3c, F3d (listed in `k3_lines.py`, which checks their constant speed).
   Numerical cross-check of completeness (`k3_classify_check.py` → `k3_classify_check.txt`): 200 random points of the
   variety, found by least squares, all lie in one of the six families (60, 42, 43, 25, 11, 19 points), with the
   kernel dimensions of step 2 (2 for F1, F3a, 1 otherwise).
   For instance F1 is $d_2=0$, $d_1=\tfrac{p^2}4n_++ipe_3$; the curve
   $(\tfrac16\sin3\tau+\tfrac12\sin\tau,\,-\tfrac16\cos3\tau-\tfrac12\cos\tau,\,-\cos\tau)$ of `k2_check.py` part 5 is
   F1 at $p=2$ up to scale and reflection.
2. *The variation along $C$.* $X_s$ satisfies (i) $X_s\cdot X_\tau$ constant in $\tau$ and (ii)
   $X_{s\tau}\cdot X_\tau$ constant in $\tau$, because $\beta_s$ and $|X_\tau|^2$ depend only on $s$ on $C$; and
   $X_s\wedge X_\tau\ne0$ because the chart has rank 3. For F2 and F3b at every $p\ne0$, and for F3c and F3d at
   every $p\in(0,2)$, the solutions of (i), (ii) are the multiples of $X_\tau$ (20 × 20 minors $-2^{24}p$ and
   $2^{19}p(p^2+2)$; for F3c, F3d each of two 20 × 20 minors has no zero on the parameter curve
   $m^2p^2=16-p^4$, $0<p<2$, for either sign of $m$; $p=2$ is F3b). So such lines cannot lie on $C$. For F1 and F3a at every $p>0$ the solutions form
   $\operatorname{span}(X_\tau,W_2)$ (19 × 19 minors $-64i\,p^9(p^2+4)^2$ and $-p^9(p^2+4)^6/512$).
3. *Shape monotonicity.* $I=|d_3|^2/|d_1|^2$ is invariant under similarities and shifts of $\tau$, smooth along
   $C$, and zero exactly on circles. Where a line of $C$ is F1 or F3a, $X_s=\alpha W_2+cX_\tau$ with $\alpha\ne0$, so
   $dI/ds=\alpha\,\partial_{W_2}I$, and $\partial_{W_2}I=512(p^2+4)/(p^4(p^2+8)^2)$ on F1 and $-256/p^6$ on F3a,
   never zero. At a maximum of $I$ on the closed curve $C$ therefore $I=0$, so $I\equiv0$: every line of $C$ is a
   circle run uniformly, and $c_2=c_3=0$ on $C$.
4. *Circle case, first order* (`k3_circle.py`). As in K2, $\partial_sc_0=\ell e_3$ and
   $\partial_sc_1=\alpha_sc_1+\gamma_se_3$, $\alpha_s=a+ib$. With $b_k=\partial_nc_k$ on $C$, the tangential
   equations and the nullity of $c_3$ (Lemma KK) give $b_3=\nu_3n_+$, $b_1=An_++\nu_3n_-+De_3$,
   $b_2=\tfrac12\bar B_0n_++\varepsilon_2e_3$, $B_0=b_0\cdot(e_1+ie_2)$, $b_3^{\,0}:=b_0\cdot e_3$. The volume equation
   on $C$ has harmonics 5 and 4 identically zero, and
   $$\gamma_s\nu_3=0,\qquad \bar B_0\gamma_s-aR\varepsilon_2+2\ell\nu_3=0,\qquad
   2\operatorname{Re}(A)\gamma_s+\ell\bar B_0-aRD+2\bar\gamma_s\nu_3=0,$$
   $$\mu R=2\operatorname{Re}(A)\ell+2\operatorname{Re}(B_0\gamma_s)-aRb_3^{\,0}\qquad\text{(harmonics 3, 2, 1, mean).}$$
   Unlike $K=2$, the out-of-plane bending $\varepsilon_2$ of the neighbouring lines is not forced to vanish, and
   these equations have solutions with $\gamma_s\ne0$: first order does not decide.
5. *Circle case, the tangential equation at order $n$* (`k3_circle2.py`). On the open set $U_1=\{\gamma_s\ne0\}$
   of $C$ we have $\nu_3=0$, so $c_3=O(n^2)$ there. Differentiate $X_s\cdot X_\tau=\beta_s|X_\tau|^2$ once in $n$
   and use the $s$-derivatives of the identities $b_2\cdot c_1=0$, $b_1\cdot c_1=0$, $b_0\cdot c_1=b_2\cdot\bar c_1$,
   which hold along $C$, and $\beta_s=b$. No second normal derivatives enter. Harmonics 3 and 1 are
   $$i\gamma_s\varepsilon_2=0,\qquad i\big(aR\bar B_0+\ell D-\gamma_sb_3^{\,0}+3\bar\gamma_s\varepsilon_2\big)=0 .$$
   So $\varepsilon_2=0$ on $U_1$, then $B_0=0$ by the second equation of step 4, and then $\ell$ times the third
   equation of step 4 plus $aR$ times the last equation is the identity $\gamma_s\,\mu R=0$. Since $\mu\ne0$ for a
   chart, $U_1$ is empty.
6. $\gamma_s=0$ on $C$: the planes of the circles are parallel and the centres move along the common normal. So
   the circles are coaxial and $S_C$ is a surface of revolution. ∎

No analyticity is used, and $\lambda$ is arbitrary. Everything is local along $C$ except the maximum in step 3,
which uses that $C$ is closed. The same steps 4–6 with $\varepsilon_2=0$ forced by nullity reprove K2.

**Theorem KC (CLAIM: induction by hand; every step exact for $K=3,\dots,6$ in `circle_general.py`).** Let $X$ be
a class-$\mathcal K$ chart with at most $K$ line-time harmonics, $\lambda$ any smooth function, and $C$ a closed
curve of lines that are circles run uniformly. Then $S_C$ is a surface of revolution and its lines are the
parallels.

*Proof.* Notation of K3 steps 4–5, with $b_k=x_kn_++y_kn_-+z_ke_3$ for $1\le k\le K$ and
$b_0=\tfrac12B_0n_++\tfrac12\bar B_0n_-+b_3^{\,0}e_3$. The tangential equations at $C$ (harmonics $1,\dots,K+1$ of
$X_n\cdot X_\tau$) say $y_{m-1}=x_{m+1}$, with $y_0:=\bar B_0/2$ and $x_j=0$ for $j>K$; nullity of $c_K$
gives $z_K=0$. On $U_1=\{\gamma_s\ne0\}$, by descending induction on $k=K,\dots,2$, with $b_j=0$ for $j>k$ and
$z_k=0$ already known on $U_1$:
- the volume equation, harmonic $k$, is $2\gamma_sx_k=0$, so $x_k=0$ and $b_k=0$ on $U_1$ (for $k=2$ this is
  $B_0=0$);
- for $k\ge3$, the tangential equation in the direction $s$ at order $n$, harmonic $k$, is
  $(k-2)\,i\gamma_sz_{k-1}=0$, using $\partial_sb_j=0$ for $j\ge k$ and the $s$-derivative of $c_1\cdot b_{k-1}=0$.
  So $z_{k-1}=0$.

At the end $b_j=0$ for $j\ge2$ and $B_0=0$ on $U_1$; harmonic 1 of the order-$n$ tangential equation is
$i(\ell z_1-\gamma_sb_3^{\,0})=0$, and $\ell\cdot(\text{volume harmonic 1})+aR\,(\ell z_1-\gamma_sb_3^{\,0})$ is the
identity $\gamma_s\cdot\mu R=0$. So $U_1=\emptyset$, and step 6 of K3 concludes. ∎

The script prints each step: for $K=6$, volume harmonics $2\gamma_sx_k$ ($k=6,\dots,2$) and tangential harmonics
$4i\gamma_sz_5$, $3i\gamma_sz_4$, $2i\gamma_sz_3$, $i\gamma_sz_2$. By hand the general step is the same
computation: only $b_{k-2},\dots,b_{k+2}$ enter harmonic $k$, and the coefficients are $2$ and $(k-2)i$ for every
$k$.

So for every $K$ the only way to a nonrevolution type-(R) torus with finitely many line-time harmonics is through
non-circular lines of constant speed whose shape varies along $C$ in a way the conditions (i), (ii) of K3 allow. For
$K=3$ such variations exist (F1, F3a) but change a shape invariant monotonically, which a closed $C$ forbids.

**Which fields have finite-harmonic charts.**
- *Planar fields:* $x+iy=g(re^{i\tau})$, $g$ a polynomial of degree $K$ (`k2_check.py` part 4 for
  $g=t+\epsilon t^2$). Here $|X_\tau|^2=r^2|g'(re^{i\tau})|^2$, which is constant on a line only if $g'$ is a
  monomial (compare the extreme harmonics), i.e. for the wire field: no (R) line otherwise.
- *Harmonic morphisms (vacuum).* Let $t(x)$ solve $\zeta-t^2\bar\zeta+2tz=t\,h(t)$, $\zeta=x+iy$, and
  $\Phi=\arg t$. With $t=re^{i\tau}$ the lines are $\zeta=t(u+i\eta)$, $z=\tfrac12(\operatorname{Re}h-(1-r^2)u)$,
  $\eta=\operatorname{Im}h/(1+r^2)$, $u_\tau=[4r^2\operatorname{Im}h/(1+r^2)+(1-r^2)(\operatorname{Re}h)_\tau]/(1+r^2)^2$,
  labels $(r,u_0)$. For a polynomial $h$ of degree $d$ with $h(0)$ real these are trigonometric polynomials of degree
  $d+1$, with $\beta=0$ and top coefficient $\propto n_+$, null as Lemma KK requires (CLAIM for $d\ge2$). For
  $h=h_0+h_1t$ it is exact (`hm_chart.py`, `hm_chart.txt`): the implicit equation holds,
  $X_r\cdot X_\tau=X_{u_0}\cdot X_\tau=0$, $\mu=(1+r^2)/(2r)$, and the harmonic 2 of $|X_\tau|^2$ is
  $-4h_1^2r^6/(1+r^2)^6$, so there is no (R) line unless $h_1=0$, the azimuthal field. The run for $d=2$ stopped
  at the 900 s limit after checking only the implicit equation. These are the harmonic-morphism fields that
  c88d7cfc excludes for rational data. So finite-harmonic vacuum charts are not only the wire field, and Theorem A′
  cannot be extended to all vacuum fields.
- *A general fact (CLAIM):* at a root $t_0(y)$ of $X_\tau\cdot X_\tau$ in the complexified line, where $|B|$ has a
  pole, the tangential equations give $X_i\cdot X_\tau=0$, so the roots sweep isotropic surfaces of $\mathbb C^3$.
  For the wire these are the planes $x\pm iy=0$, for the planar family the isotropic planes through the branch lines
  of $g^{-1}$.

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
an invariant torus consists of closed regular level curves for an interval of $\rho$; such a curve has
nonzero flux of $\nabla\operatorname{Re}(\cdot)$ through it (the normal derivative has one sign), so it encloses
logarithmic singular rays of $G$ with total residue $\kappa\ne0$, and single-valuedness along it needs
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
2. **With current, three harmonics are never enough, and more harmonics need a circular top harmonic.** K1, K2,
   K3, KC and KK hold for every smooth $\lambda$ on $D$, so the free function of two variables that the addendum points
   to does not help for $K\le3$. The mechanism is the same each time: constant speed on an (R) line leaves only a
   few rigid line shapes; along the candidate curve the shape cannot move (K3 step 3), so the lines are circles; and
   the tangential and volume equations at the curve, to first order in the normal direction, stop the planes of the
   circles from turning; this last part works for every $K$ (KC). For $K\ge4$ the problem is open with the
   constraints $c_K\cdot c_K=0$ and $p\,(a+iK\beta)\wedge b=0$. A closed-form (R) example in $\mathcal K$ with
   finitely many harmonics therefore needs at least four, and non-circular lines of constant speed whose shape
   varies along $C$ in a way the conditions (i), (ii) of K3 allow, and returns to itself around $C$. At three
   harmonics only the shape-changing variations of F1 and F3a exist, and they change the shape monotonically.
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
  - K1, K2, K3, KC and KK hold for arbitrary smooth $\lambda$ on $D$ (they never use $d\beta=\lambda\omega$ except
    to read off $\lambda$), and the proofs of K2, K3 and KC use no analyticity.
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
- Type (R) with $K\ge4$ harmonics in $\mathcal K$: not done (Lemma KK only). A classification of all
  finite-harmonic charts, without a candidate curve, is not done even for $K=2$.
- The harmonic-morphism check for $h$ of degree 2 (`hm_chart.py`, second case) did not finish in 900 s; the
  general-degree statement in §3 is a CLAIM.
- The transverse windows of X170 ($J=1$ form (2) of rational.md; $J>1$ static top harmonic) and transcendental
  generators: not attempted. In the reflection class (T) is already closed by Lemma C2 and X149.
- Dead ends, each with its reason: $B=B_{\rm sym}+$ a correction vanishing on $S$ (unique continuation in vacuum and
  constant-$\lambda$ classes); congruences of circles (the torus is a normal-circle surface; with finitely many
  harmonics KC makes it a torus of revolution, in general I have no handle on the filling); Kelvin transforms and complex shifts of the wire (harmonic morphism class or loss of reality);
  coplanar straight wires that are parallel (planar) or concurrent (class H); $B'=g(y)B_0$ in $\mathcal K$ (forces
  $g$ constant); conformal circle fields (§5).

## 9. Runs and requests

No run is in progress. One run ended without its answer: the degree-2 case of `hm_chart.py` stopped at its
900 s limit (`hm_chart.txt` records it); the degree-1 case is complete. No cluster request was made.

## 10. Not pursued; what to try next

1. $K=4$ in $\mathcal K$, type (R), by the K3 route. The circle case is done for every $K$ (KC). What is left is the
   line shapes: classify the closed constant-speed curves with top harmonic 4 (a three-parameter family of shapes
   by the count 18 − 14 − 1), find the subvariety where (i), (ii) of K3 step 2 have solutions besides $X_\tau$, and
   look for a shape invariant that is monotone along those variations. If there is a closed loop of shapes along
   which the variations are allowed, it is a candidate for a nonrevolution (R) torus, and the next test is the
   order-$n$ system of KC at non-circular lines. A first numerical look (`k4_survey.py` → `k4_survey.txt`,
   floating point, numerical evidence only): at 20 random points of the constant-speed variety with top harmonic 4
   the solutions of (i), (ii) are the multiples of $X_\tau$ (second-smallest singular value 0.013 to 0.35); 1 of 10
   minimisations of the second-smallest singular value over the variety reached a curve with a second variation
   ($|d_1|,\dots,|d_4|\approx0.514,\,0.094,\,0.0027,\,1.414$, singular value $9\cdot10^{-11}$). So, as at $K=3$,
   the lines that can sit on an (R) curve form a thin special set, and finding it exactly is the next step.
   Coordinates for the shape variety at any $K$ (idea, not carried out): the unit tangent $X_\tau/R$ of a
   constant-speed trigonometric-polynomial curve is a trigonometric polynomial on $S^2$ with mean zero, and its
   spinor (Hopf) lift is a Laurent-polynomial vector of unit length on $|t|=1$, which factors into elementary
   degree-one unitary factors. X170 `rational.md` uses the same lift ($v_*$) for generator orbits.
2. A theorem for all polynomial $h$ from Lemma B: count the places at infinity of $A_c$ against the linear growth
   of $h$.
3. All-parameter elimination for the general cubic and the three-wire family (the slice computations take
   seconds; the parametric eliminant is a cluster-size job only if done naively).
4. Entire Beltrami fields with $B\cdot\nabla|B|=0$: does it force symmetry? With Theorem A″ this would close the
   finite-harmonic question for all closed-form fields without singularities.
5. The $J=1$ form (2) torus of X170 as a transverse target outside the reflection class.
