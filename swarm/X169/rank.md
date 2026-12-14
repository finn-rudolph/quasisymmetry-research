# Resonant pairs with arbitrary leading time spectrum

**CLAIM for review.** In the joint analytic branch of [limits.md](limits.md)
assume $\kappa=O(u)$, $\sigma/u\to b>0$. Write $c=\lim \kappa/u$. Sections 3–5 handle $c>0$, §6 handles $c=0$. **No sequence of two
nested resonant section curves is possible.** Thus combining with
limits.md, pairs of either version (I) or (C) force a genuine rotation
of the field preserving both selected tori. Both are transverse QA for
small parameters. This completes the argument for arbitrary leading
spectra and arbitrary section shapes and separations in a compact subdisk
under these branch hypotheses. In particular the analyticity here
includes the small parameter.

The proof uses just two derivatives in space of the second-order
Laplacian identity in [collapse.md](collapse.md), but must constrain
them simultaneously. There are two parts. First two nested analytic
zero sets deforming a harmonic germ require a common factor of order
at least five. Second a nonconstant periodic strain cannot satisfy the
resulting one-dimensional dependence in time.

## 1. Common branches at collapse

Use the mean gauge and the variables of collapse.md. Write
$$
           \mathcal U(u,z,t)=QF/u=f(z,t)+u j(z,t)+O(u^2)
$$
with $z$ a real plane variable identified with a complex number.
Thus each $f(\cdot,t)$ is harmonic, $G=\Delta j$, and at the nonzero
collapse point $a$ we have $G(a,t)=0$. The division by $u$ is analytic
since $QF$ is stationary at order zero, using the regular expression
for $F$ in double §1. We have a sequence $u_i\to0$ with $\mathcal U$
zero for all times on both of two nested Jordan curves shrinking to $a$.

Choose $H=\mathcal U(\cdot,\cdot,t_0)$ for which $H_0=H(0,\cdot)$ has
the least finite vanishing order $d$ at $a$. Such a time exists
by the nonzero derivative of the first time harmonic at zero.
Write $H_1=\partial_u H(0,\cdot)$. Work in real Cartesian coordinates
$x,y$ centred at $a$, choosing the vertical so it is not tangent to
any zero ray of $H_0$. Locally $H_0=0$ consists of $d$ analytic graphs
$y_i(x)$ with distinct real slopes as in limits §5. Complexify $u,x,y$.
We claim that there is a monic polynomial $W(u,x,y)$ in $y$ with real
analytic coefficients in $(u,x)$, such that

* $W(0,x,y)$ is the product of the $y-y_i(x)$ for a subset of $D$ graphs,
* each $\mathcal U$ vanishes at all roots of $W$ for small $u,x$,
* both curves at every sufficiently small $u_i$ are contained in $W=0$,
* $D\ge5$.

Indeed in a small $y$ disk take the monic polynomial $P$ for the $d$
roots of $H$, counting multiplicities. Its coefficients are holomorphic
by the contour power-sum argument of limits §5. Divide each
$\mathcal U(t)$ by $P$, taking the polynomial remainder $R_t(y)$
given by the contour integral on the rim of the disk of
$$
  \mathcal U(u,x,\xi,t)\frac{P(\xi)-P(y)}{(\xi-y)P(\xi)}
                    \frac{d\xi}{2\pi i}.
$$
The omitted arguments are $u,x$. Subtraction from Cauchy's formula
gives a holomorphic multiple of $P$. Take $W$ to be the monic gcd of
$P$ and all these remainders over the field of meromorphic germs
in $u,x$ at zero. A finite subfamily suffices since a successive gcd
can decrease in degree only finitely many times.

The coefficients of $W$ are holomorphic. Away from zeros of a common
denominator they are bounded by symmetric functions of a subset of
the bounded roots of $P$. To remove the denominator, use complex
linear coordinates in the two parameters in which the denominator
has a nonzero restriction to one coordinate line. Take a small
circle in that line missing its zeros and then parallel circles
for the other coordinate sufficiently small. The bounded slice
functions extend across the finitely many interior singularities
and Cauchy's formula on these circles gives the joint extension.
The real structure follows by uniqueness. Ordinary monic division
now gives $W\mid P,R_t$ holomorphically. Shrink to a common parameter
neighborhood, using compact time and the explicit monic remainders
(which vanish as germs for each $t$). This gives the first two
properties. Express $W$ by a polynomial combination of $P$ and a
finite subfamily of remainders after multiplication by one nonzero
holomorphic denominator. For all sufficiently small $u_i$ the
denominator does not vanish identically in $x$, by the identity
theorem applied to a nonzero Taylor coefficient in $x$. Thus $W$
vanishes on both curves outside isolated exceptional $x$, hence
everywhere by continuity. No vertical arc can lie in $P=0$.

To see the last property, choose a point $a_i$ inside the inner
curve. Any real line through it meets the curves at least four
times, twice on each ray counting both curves. Along a fixed
direction missing the limiting tangent lines, the restriction of
$W(0,\cdot)$ along the line through $a$ has zero of order $D$.
On a sufficiently small fixed complex disk in the line parameter
there are exactly $D$ zeros counted with multiplicity for the
perturbed lines through $a_i$, by uniform convergence on the rim.
Hence $D\ge4$. If $D=4$, all these intersections are simple,
and $W(u_i,a_i)$ is nonzero and has the same sign as $W$ at the
positive end of the chosen diameter. Use two such fixed directions
for which the leading homogeneous product of the four distinct real
linear forms has opposite signs. The positive ends keep those signs
for small enough fixed radii and large $i$, a contradiction.

## 2. Time rank of spatial derivatives

In particular $d\ge5$. For each $t$ subtract a real multiple
$\lambda(t)H$ from $\mathcal U(t)$ to cancel the degree-$d$ part
at $u=0$. This can be done because homogeneous harmonic polynomials
of degree $d$ vanishing on one fixed line span only one dimension.
The resulting harmonic germ $h=f(\cdot,t)-\lambda(t)H_0$ either
vanishes identically or has order $m>d$ with $m-d\ge D$. Indeed
the two sets of homogeneous harmonic zero lines for orders $m,d$
have at least $D$ lines in common. Differences of their angles
are integer multiples of $\pi$ after multiplication by $m-d$,
so there are at most $m-d$ common lines.

At fixed sufficiently small real $x\ne0$ each of the $D$ selected
graphs extends to small $u$ by the implicit function theorem for
$W$ at that $x$. Differentiate the two vanishing identities on it
in $u$ at zero. On the original graph this yields
$$
 j(\cdot,t)-\lambda(t) H_1=H_1\,\frac{\partial_y h}{\partial_y H_0}
                           =O(|x|^D) .
$$
The denominator has order $d-1$ there by the distinct slopes. If
the function on the left had a nonzero homogeneous leading term of
degree $< D$, that term would vanish along $D$ distinct lines.
This is impossible. Consequently, as functions of time, all
spatial derivatives of $G$ through order $D-3\ge2$ at $a$ are
multiples of the *same real function* $\lambda(t)$.

## 3. Strain equations at the point

Let $\mathcal D=z\partial_z$, $\overline{\mathcal D}=\bar z\partial_{\bar z}$,
$T=\partial_t$, $\mathcal A=T^2-2iT-2$.
Use the holomorphic strain $E$ in collapse §2. Through two spatial
derivatives at $a$,
$$
  G=-16Q\left[|TE|^2-\frac{c}{8}
                       (z^2E+\bar z^2\bar E)\right],
  \qquad \mathcal D E=\mathcal A E .
$$
Indeed the second identity holds up to the term $f_{zz}$ by spin (2).
In the first identity, the reductions of collapse (3) to (4) use
$f$ and its derivatives only through order two, all other operations
there being products, smooth coefficients and time operators. Thus
the identities of jets follow from vanishing of $f$ through order four.

Set $\gamma=c|a|^4/8>0$, $L=a^2 E(a,t)/\gamma$ and $v=L'$ where
a prime now means $T$. Then $v$ is periodic of mean zero with nonzero
first harmonic by collapse (4). Write $R=v\bar v$. The value, first
derivative $\mathcal D$ and mixed derivative
$\mathcal D\overline{\mathcal D}$ of $G$, scaled by
$-|a|^4/(16\gamma^2)$ after differentiation, give
$$
 \begin{split}
       &R'=v+\bar v,\\
       &Z=(\mathcal A v)\bar v-(v'-2iv),\qquad W_2=|\mathcal A v|^2,\\
       &Q\Re Z,\quad Q\Im Z,\quad Q W_2
                      \quad\text{span at most one real dimension.}       \tag{1}
 \end{split}
$$
Here $\mathcal D(z^2 E)=z^2(\mathcal A+2)E$ at the point.
The remainder of the proof excludes (1) for every analytic
nonconstant periodic $v$ of mean zero.

## 4. The rank condition puts the solution on an algebraic curve

On any open interval with $v\ne0$ we have
$$
             v'=1+i h v,\qquad \bar v'=1-i h\bar v
$$
for a real function $h$ by the first equation of (1). For the following
algebra write $w=\bar v$, $x=1/v$, $y=1/w$ (unrelated to the earlier
spatial coordinates). Put
$$
 P=h^2-2h+2,\qquad
 \mu=P R-2(h-2)\Im v,\qquad C=hR-2\Im v .
$$
Direct substitution gives
$$
 Z=-1-\mu+i h'R,\qquad h'R=C',\qquad
 \frac{\mathcal A v}{v}=-P+i h'+i(h-2)x .
$$
Here $C=\Im(v'w)-\Im v$ extends periodically across all zeros.
Thus $\Im Z$ has mean zero. It cannot be constant, since that would
force $h$ constant on one interval, then $v'=1+i h v$ everywhere
by analyticity, impossible on integrating. Equation (1) gives real
constants $A,\delta,K,p$ with
$$
 \mu+\delta R h'=A,\qquad W_2=K+p R h'.
$$
We have $A+1>0$ and $K>0$, since
$A+1=-\langle\Re Z\rangle=\sum_n((n-1)^2+1)|v_n|^2$
and $\mathcal A$ has no periodic kernel. Angle brackets denote time
mean. These facts hold even if $h$ has poles at zeros of $v$.

Take a complex time germ on the interval. With $H=h'$ the algebraic
equations are
$$
 \begin{split}
 x'&=-x^2-i h x,\qquad y'=-y^2+i h y,\\
 \delta H&=A xy-P+i(h-2)(x-y),\\
 0&=(-P+iH+i(h-2)x)(-P-iH-i(h-2)y)-K xy-p H .                    \tag{2}
 \end{split}
$$
We show $x,y,h$ have transcendence degree one over $\mathbb C$.
They cannot all be constant. If their transcendence degree were
two, the ideal of polynomial relations would be generated by a
single irreducible polynomial. Indeed choose two independent
coordinates, take the primitive minimal relation of the third over
their rational function field and apply Gauss's lemma. We exclude
that possibility explicitly.

### Case $\delta\ne0$

Substitute the polynomial $H$ from (2) into the last equation,
obtaining $F(x,y,h)=0$ of degree four. Write $H_2$ for the degree-two
part of $H$. The top form of $F$ is $L\widetilde L$ with
$$
 L=-h^2+iH_2+i h x,\qquad
 \delta L=iAxy+r h x+h y+i r h^2,\qquad r=-1+i\delta ,
$$
where the tilde interchanges $x,y$ and conjugates constants.
If one irreducible relation generated the ideal, it would divide $F$
and its own derivative under (2). Its top form would therefore divide
$L\widetilde L$ and be invariant under the homogeneous quadratic vector
field with components $-x^2-i h x,-y^2+i h y,H_2$ (invariance means
dividing its derivative). Every irreducible factor of this top form
is then invariant, by the product rule in characteristic zero.

Here are all possibilities for an invariant factor of $L$.
Off $h=0$ write $X=x/h,\ Y=y/h$. On $L=0$ we have
$H_2=-i h^2-hx$. Thus under the homogeneous field
$$
                X'=0,\qquad Y'=hY(X+2i-Y)
                     \quad\text{on }L=0 .
$$
A vertical component $X=\mathrm{const}$ of
$iAXY+rX+Y+i r=0$ would require $X=-i$ and $A=-1$, excluded.
Every other component there is generically a graph $Y=Y(X)$.
Invariance requires $Y=0$ or $Y=X+2i$ identically. The first is
impossible since $r\ne0$. The second would require $A=0$ from
the quadratic coefficient and $r+1=0$ from the linear coefficient,
contradicting $\delta\ne0$. The same applies to $\widetilde L$.

The only remaining possible top form is a power of $h$ when $A=0$.
Each of $L,\widetilde L$ has exactly one factor $h$ in this case.
The original relation, up to scale, must be $h+c_0$ or
$h^2+c_1 h+c_2 x+c_3 y+c_0$. At fixed $h\ne2$ the coefficients
of $x^2,y^2$ in the quadratic $F$ in $x,y$ are nonzero, as seen
by inserting $H=(-P+i(h-2)(x-y))/\delta$. At $h=2$ its quadratic
part in $x,y$ is $-Kxy\ne0$. Thus there is no factor depending
only on $h$. A factor as above with $(c_2,c_3)\ne(0,0)$ would
give the fixed linear factor $c_2x+c_3y$ of the quadratic part
for every $h$. At $h=2$ this must be proportional to $x$ or $y$,
each impossible at $h\ne2$. This completes the case.

### Case $\delta=0$

Now $\mu$ is constant. Direct differentiation using
$(\Im v)'=h\Re v$ gives
$$
 0=2\big((h-1)R-\Im v\big)h'+4\Re v,\qquad
 H=-\frac{x+y}{h-1-i(x-y)/2} .
$$
The denominator cannot vanish identically, since then $\Re v=0$
and $(\Im v)'=0$. The surface
$$
                     P-i(h-2)(x-y)-Axy=0
$$
is irreducible. For $A\ne0$ this is a primitive bilinear polynomial
with determinant $-A P-(h-2)^2$ not identically zero. For $A=0$
it is primitive linear since $P(2)\ne0$.
The last equation of (2) after the displayed rational substitution
does not hold on that surface. For $A\ne0$ take $h=2$, $xy=2/A$.
Then $H$ varies on this hyperbola and the last equation is
$4+H^2-2K/A-pH=0$. For $A=0$ fix generic $h$ and vary $x+y$
with $x-y=P/(i(h-2))$. The quadratic coefficient in $x+y$ is
$$
 \left(\frac{h-2}{2}
       -\frac{1}{h-1-P/(2(h-2))}\right)^2-\frac K4
$$
and is not identically zero in $h$. Thus the two relations also
exclude transcendence degree two when $\delta=0$. This proves the
algebraic dependence asserted in this section.

## 5. Contradiction at a pole of the algebraic solution

Since $v$ is nonconstant, both $w$ and $h$ are algebraic functions
of $v$ by §4. On the complex time germ put
$$
 \widetilde Z=(w''+2i w'-2w)v-(w'+2i w).
$$
The affine line condition says
$$
      Z=\xi\widetilde Z+\text{constant},\qquad
      \xi=(\delta+i)/(\delta-i),\quad |\xi|=1,\quad \xi\ne1 .       \tag{3}
$$
Also $(vw)'=v+w$.

For clarity continue in the variable $v$, choosing an ordinary
initial point with $v'\ne0$. Outside the finitely many zeros of
leading coefficients and discriminants of minimal polynomials
there is analytic continuation of $w,h$ along any path by simple
roots. Continue to a punctured neighborhood of infinity. Around
infinity the branches have finite permutation, so after setting
$v=\rho^{-d}$ for a positive integer $d$ they are single-valued
on a punctured disk. They are meromorphic at zero by the polynomial
growth bound for roots of polynomials with rational coefficients.
The differential
$$
                   \omega=\frac{dv}{1+i h v}
$$
is meromorphic there, and the primes denote differentiation by
$\omega$ (divide the ordinary differential by $\omega$). This
agrees with time differentiation on the initial germ, so (3) and
$(vw)'=v+w$ continue as meromorphic identities. No reality property
of the continued $w,h$ is assumed.

If $\omega$ has a pole, differentiation does not increase the pole
order of any function and preserves vanishing. Hence $w$ cannot
vanish there by $(vw)'=v+w$. If $w$ also has a pole, $\omega$ must
have pole order greater than one, since for a simple pole $(vw)'$
would have the full pole order of the product. Then differentiation
strictly lowers pole order and $Z,\widetilde Z$ are both asymptotic
to $-2vw$, contradicting (3). If $w\to w_0\ne0$ finite, then
$v'/v\to\ell=1/w_0$ and $v''/v\to\ell^2$ by the same product
identity and differentiation of the quotient. Thus
$$
       Z/v\to(\ell^2-2i\ell-2)w_0-(\ell-2i)=-2w_0,
       \qquad \widetilde Z/v\to-2w_0 ,
$$
again impossible.

Otherwise integrate $\omega$ locally with value zero at $\rho=0$.
This gives a time coordinate $\tau$ which is a positive integral
power of a local uniformizer. On a sector take leading powers
$v\sim V\tau^p,\ w\sim W\tau^q$ with $p<0$ and $V W\ne0$, using
the convergent Laurent series in the uniformizer. If $p+q\ne0$,
the identity $(vw)'=v+w$ forces $q>p$ by order, then $q=1$ and
$W=1/(p+1)$. Now
$$
         Z\sim\frac{-2p}{p+1}V\tau^{p-1},\qquad
         \widetilde Z=o(\tau^{p-1}),
$$
contradicting (3). If $p+q=0$, the derivative of the product has
order strictly greater than $-1$, so $-1<p<0$ and $0<q<1$.
The coefficients of $\tau^{-2}$ in $Z,\widetilde Z$ are respectively
$p(p-1)VW$ and $q(q-1)VW$, of different magnitudes. This also
contradicts (3). All possibilities are exhausted, proving the
resonant-pair exclusion.

The obstruction uses the mean-zero periodic strain and its nonzero
forced first harmonic. Spatial analyticity of a single equilibrium
does not give a joint analytic spin family. The common-factor step
as written also exploits analyticity in the parameter.

## 6. When $\kappa/u\to0$

In fact the same **no resonant pair** conclusion holds for $c=0$.
The final pole argument is replaced by a higher spatial jet at the
common harmonic rays. The computations (2)–(4) of collapse.md hold
unchanged with $c=0$.

By the value equation $G(a,t)=0$, $\nu=TE(a,t)$ has constant modulus,
nonzero by $E_1(a)=-b/(2a)$. Thus $\nu'=i h\nu$ with real periodic
$h$. By the first derivative of $G$ as in §3, the real and imaginary
parts of
$$
             Q[(\mathcal A\nu)\bar\nu]
                 =|\nu|^2 Q[-h^2+2h-2+i h']
$$
span at most one dimension. If $h$ is nonconstant this would make
$h^2-2h+2$ an affine function of $h'$. This is impossible, either
by continuity when the slope is zero, or by uniqueness for the
autonomous scalar ODE at a maximum. Hence $h$ is constant and by
the forced first harmonic, and zero mean of $E$, we obtain
$$
                         E(a,t)=-\frac{b}{2a}e^{it}.
$$

Use a fixed conformal coordinate $q$ at $a$ with $H_0=\Re q^d$.
Write its $D$ common lines as $q=\rho e^{i\theta_j}$, so
$e^{id\theta_j}=i s_j$ with $s_j=\pm1$. The degree-$d$ piece of
$f$ is $\lambda(t)\Re q^d$ for the same $\lambda$ as §2, real and
of mean zero with $\lambda(t_0)=1$.

To compute one further jet, keep the discarded $f$ terms in the
quadratic formula of collapse §2. With $c=0$ the full identity is
$$
 G=-16 Q |TE|^2+
       8 T^{-1}Q\big[(T f_{zz})\bar E+(T f_{\bar z\bar z}) E\big].
                                                                    \tag{4}
$$
Indeed in the product multiplier replace
$z\partial_z E_n$ by $(-n^2+2n-2)E_n+f_{n,zz}$, and likewise for
$\bar E$. Since $f$ vanishes through degree $d-1$, this first-order
equation at $a\ne0$ gives
$$
               E(z,t)=-\frac{b}{2z}e^{it}+O(|z-a|^{d-1})
$$
by taking Taylor coefficients successively, also after time
differentiation. Thus the first term of (4) vanishes through degree
$d-2$. In the $q$ coordinate $\Delta_q j=|dz/dq|^2 G$ vanishes through
degree $d-3$ and its term at $d-2$ is
$$
         C q^{d-2}\,T^{-1}Q(e^{-it}\lambda')
                              +\text{complex conjugate},           \tag{5}
$$
with $C\ne0$ since $b>0$ and $dq/dz\ne0$. In particular $j$ is
harmonic through degree $d-1$. At degree $d$ it is a harmonic term
plus
$$
              A(t)q^{d-1}\bar q+\overline{A(t)}\,q\bar q^{d-1},
        \qquad A(t)=\frac{C}{4(d-1)}T^{-1}Q(e^{-it}\lambda').
$$

We now show that $A(t)=\lambda(t)A(t_0)$ even when $D<d$.
On each common line the differentiated identity in §2 reads
$$
 j(t)-\lambda(t)H_1
      =H_1\,\frac{\partial_\theta(f(t)-\lambda(t)H_0)}
                      {\partial_\theta H_0}
$$
since the gradients are proportional on that line. Take the
coefficient of $\rho^d$ on each line and divide by $s_j$.
The right side is independent of $j$. Indeed any contributing
homogeneous harmonic of $f-\lambda H_0$ has degree $m>d$ and
vanishes on every chosen line. Thus $e^{im\theta_j}$ is a fixed
unit times a sign $\epsilon_j$. Its angular derivative there
has that sign times a common scalar. The factor from $H_1$
has degree $2d-m$ between $0$ and $d-1$, so is harmonic, and
$e^{i(2d-m)\theta_j}=-e^{-im\theta_j}$ shows it has the same
sign factor. The denominator and the additional division use
$s_j^2=1$. This proves the independence.

On the left the harmonic part also gives a common scalar after
the division. The two mixed terms give a linear combination of
$e^{2i\theta_j},e^{-2i\theta_j}$. It can be constant at $D\ge5$
distinct points of the unit circle only with both coefficients
zero, by multiplication by $e^{2i\theta_j}$. This proves the
asserted proportionality. By (5) we now have
$$
                 (e^{-it}-c_*)\lambda'(t)=\text{constant}
$$
for some complex $c_*$. At a maximum of the real periodic
$\lambda$ the constant is zero. Hence $\lambda$ is constant,
contradicting its mean zero and its value at $t_0$.

Combining §§1–6 removes any lower bound on $\kappa/u$ in the
joint analytic branch theorem. The assumptions $\kappa=O(u)$
and $\sigma/u\to b>0$ of spin.md suffice.
