# Two independent first variations of a congruent planar trace

**CLAIM for review.** In [planar-jet.md](planar-jet.md) suppose the span of $(\lambda,b,d)$ has dimension two and the functions $\Phi$ span two dimensions modulo constants. These hypotheses are impossible. This proof includes nonzero pressure gradient. It uses no numerical tests.

## 1. Minimal polynomial family

We retain the notation and geometry of planar-jet §§1–2. We may assume nonsymmetry, or simply exclude the cases already symmetric by X169. Indeed on a rotational transverse trace the generator is necessarily along the angular phase circles, since these are the connected level circles at a regular value of the strength. The action is transitive on each such circle, and in the linear section parameter the generator has constant coefficient by the common spin condition. The orbit planes are transported by that rotation. In this case $h$ is fixed, and (1) of planar-jet gives only one $\Phi$ modulo constants, by the two zeros of $h$. Thus in proving impossibility one may use [X169 algebraic](../X169/algebraic.md), [ellipse](../X169/ellipse.md) and [pivot](../X169/pivot.md) to assume the profile lies on an irreducible plane curve of degree at least three, $h$ varies projectively and $g$ is nonzero somewhere. Below linear forms in the projective plane mean affine functions in the physical plane, homogenized when necessary. In particular no nonzero polynomial of degree at most two vanishes along the profile.

Take a basis $E_i=(\lambda_i,b_i,d_i)$ of the data span. The corresponding independent functions $\phi_i$ modulo constants are fixed by
$$
      \phi_i'=-W(\lambda_i+b_i\cdot V+d_i p_*^2).
$$
They can be taken as linear combinations of physical $\Phi$. They are meromorphic on the real circle and are rational on the algebraic profile by (1) of planar-jet. Here $Z=d\theta/d\log r$ and $V$ are rational by implicit differentiation. After gauge, on an open range of parameter directions we have
$$
    \Phi=a(\phi_1+t\phi_2),\quad (\lambda,b,d)=a(E_1+t E_2),\quad
    Z=(a h)(\phi_1+t\phi_2)+G .                                  \tag{1}
$$
The directions vary through an interval by connectedness and nonvanishing of physical data. No claim is made that the scale $a$ is prescribed.

Let $\mathcal A$ be the three-dimensional space of affine functions restricted to the curve. For generic $t$ the map from $\mathcal A$ sending $L$ to $L(\phi_1+t\phi_2)$ modulo $\mathcal A$ is injective. Otherwise for infinitely many physical directions $(\phi_1+t\phi_2)$ is a ratio $K_t/H_t$ of affine functions. Its poles include both a maximum and a minimum of the nonconstant $r$, by (1). Thus all $H_t$ are proportional to one $H$. Write $H(\phi_1+t\phi_2)=K_1+tK_2$. The forms $H,K_1,K_2$ are independent. But $HZ=(ah)(K_1+tK_2)+HG$ is a fixed quadratic polynomial by the degree bound. Its restriction to the projective line $H=0$ is nonzero since $h$ never vanishes at those two extrema. It would have infinitely many distinct linear factors, a contradiction.

The multiplication map is a linear pencil of matrices over the reals, working in the finite span of the functions involved. By (1), the system with target $Z$ modulo $\mathcal A$ is solvable for generic $t$ as a rational identity, by vanishing of the augmented minors on the interval. Use homogeneous parameters $[u:v]$ with $t=v/u$. Then there is a polynomial identity
$$
        P(u,v) Z = A(u,v)(u\phi_1+v\phi_2)+G_*(u,v),               \tag{2}
$$
where $A$ has affine coefficients and degree $m\le2$, $P$ is scalar of degree $m+1$, and $G_*$ has affine coefficients and degree $m+1$. Indeed Cramer's rule with three independent rows gives degrees two and three before cancellation. Take a representation of least $m$. The $m+1$ coefficients of $A$ are independent. Restricting the domain to their span of dimension $j$ would give the same solvable system by (2), and Cramer's rule there gives $m\le j-1$. Here and below divisions and degree statements for the parameter refer to binary forms. In particular a generic physical $h$ is projectively $A(1,t)$.

If $m=0$, (2) at the root of $P$ makes $A$ times a nonconstant combination of $\phi_i$ affine. But $A$ is proportional to a physical $h$ and the combination is regular at its two distinct zeros. The affine product must be proportional to $A$, impossible. We treat $m=2$ here and $m=1$ in [planar-pencil.md](planar-pencil.md).

## 2. Three independent coefficients force a cubic

Suppose $m=2$. In homogeneous point coordinates $q$ the three coefficients of $A$ are a basis. For every $q$ on the profile the four cubic forms in the parameter
$$
                  P,\quad u A,\quad v A,\quad G_*
$$
are dependent. Their determinant is a cubic in $q$, and is not the zero polynomial. In fact if identically zero, over the plane function field $P,u A,v A$ are independent since $A$ is a general quadratic up to scale. Solving would give a rational homogeneous function $Z_*$ of degree one with $P Z_*-G_*$ divisible by $A$, agreeing with $Z$ on a generic arc. Each divisor of poles of $Z_*$ would be contained in the locus $A\mid P$, since a nonvanishing three-row minor supplies a regular expression. This locus is finite: the coefficients of $A$ are coordinates and a fixed nonzero cubic has finitely many quadratic factors up to scale. A rational homogeneous function in the plane cannot have a reduced nonconstant denominator with only finitely many projective zeros. Thus $Z_*$ is linear, contradicting the real poles of $Z$.

Consequently the profile is an irreducible cubic over $\mathbb C$ containing a simple real analytic oval in the affine plane. It must be smooth over $\mathbb C$. Indeed at most one singular point is possible since the line through two would have intersection multiplicity at least four. Thus any singular point is real. In this case projection from it parametrizes the cubic by a real projective line. Explicitly, with that point $[0:0:1]$, the equation is $zF_2(x,y)+F_3(x,y)=0$, with relatively prime binary forms, giving the parametrization $[xF_2:yF_2:-F_3]$. A smooth analytic embedded oval lifts continuously to the real projective line, taking its limiting tangent direction at the singular point if encountered. The lift is injective and hence surjective, impossible since the cubic has a real point on the original line at infinity. This also handles a singular point at infinity.

We bound the total pole order of $Z$ at **finite** points by three. At a pole of order $l$ divide (2) by $Z$ and use a local parameter $z$. The quotient $(u\phi_1+v\phi_2)/Z$ is regular there with nonzero limiting binary linear form. Indeed $A$ is nonzero as a binary quadratic there, and $G_*/Z=O(z^l)$. The limiting linear form is a factor of $P$ and determines the point uniquely via the coefficients of $A$. If $l>1$, its projective derivative is nonzero. Otherwise $A$ also has zero projective derivative by (2) after division, contrary to smoothness and the coordinate property. Evaluating at the moving root of that linear form shows that $P$ vanishes there to order at least $l$ in $z$. Thus the corresponding root has multiplicity at least $l$ in $P$. Summing gives the asserted bound.

## 3. The cubic needs at least four poles

On the complex cubic put $z=x+i y,\ w=x-i y$ in the affine chart. Thus $r^2=zw$ and
$$
 d\theta=(d\log z-d\log w)/(2i),\qquad
 d\log r=(d\log z+d\log w)/2,\qquad
 V\cdot dq=0,\quad V\cdot q=1 .
$$
Here $r$ need not be single valued. The equation for a physical $\Phi$ reads
$$
   d\Phi=-(1+Z^2)(\lambda+b\cdot V)\,d\theta
                     -d\,r^2 Z^2\,d\theta .                       \tag{3}
$$
In (3) $d$ multiplying $r^2$ denotes the constant pressure coefficient. In particular if $B_z=b_x+i b_y,\ B_w=b_x-i b_y$, then
$$
 (b\cdot V)d\theta=
       (-B_z\,d\log w/z+B_w\,d\log z/w)/(2i).
$$
These are meromorphic identities by agreement on the real arc. A generic physical $h$ avoids any specified finite set of points, including its projective linear form at infinity. Also $b$ is generically nonzero since $h$ has nonzero constant part generically and the two linear rows are independent.

First, the number of zeros of $d\log r$ counting multiplicities equals its number of poles. For a smooth plane cubic with affine equation $F=0$, the differential $dx/F_y=-dy/F_x$ is regular without zeros, including at infinity. In the chart $x=1/u,y=v/u$ the first expression is $-du/\partial_v(u^3 F(1/u,v/u))$, using the complementary expression if the denominator vanishes. The other chart follows by interchange. Divide by this differential and use equal total zero and pole orders for a meromorphic function on a compact complex curve, equivalently integrating its logarithmic derivative about all zeros and poles. Each zero of $d\log r$ at a finite point with $zw\ne0$ yields a pole of $Z$ of the same order, since $d\theta$ and $d\log r$ cannot both vanish there on a smooth plane curve.

If the cubic goes through the two circular points at infinity ($z$ or $w$ zero as homogeneous coordinates), the line at infinity meets it simply there and at a third real point. At one circular point $z$ has a simple pole, $w$ is finite, and the conjugate case interchanges them. In fact $w$ is nonzero there. Suppose it has a zero of order $n\ge1$. For $n>1$, $Z$ tends to a finite nonzero value with $1+Z^2\ne0$ in the limit. The term $B_w\,d\log z/w$ gives a pole of order $n+1$ in (3) while $\Phi=(Z-G)/h$ is regular. For $n=1$, write $d\log r$ of order $l-1$ with $l\ge1$, so $Z$ has pole order $l$. The same term now gives pole order $2l+2$ on the right, strictly greater than all other terms there and than the derivative of $(Z-G)/h$ on the left. Both cases are impossible. Thus $r^2$ has poles at all three infinite points and at least one finite zero. The logarithmic derivative has at least four poles and no zeros at infinity.

If the circular points are absent, all infinite points are poles of $r^2$. The two affine lines $z=0,w=0$ each meet the curve three times counting multiplicity. Neither has a triple intersection. At the real origin both intersections, if present, are simple by smoothness and conjugacy. At $z=0,w\ne0$ of order $n\ge 2$ for $z$, smoothness makes $dw$ nonzero. Now $Z$ tends to a finite limit and $1+Z^2$ has a simple zero, by
$$
       1+Z^2=\frac{4(d\log z)(d\log w)}{(d\log z+d\log w)^2}.
$$
The term with $B_z/z$ in (3) has order $1-n$, while the other terms are regular and so is $\Phi$ since $h$ avoids the point. In particular order three is impossible. The other line is identical by conjugacy. Thus there are at least three distinct affine zeros of $r^2$ and at least one pole at infinity. Again $d\log r$ has at least four poles and no zeros at infinity.

In either case $d\log r$ has at least four zeros, all finite off $zw=0$. This contradicts §2. The remaining pencil case is treated separately.
