# A disk with one fewer derivative than the primitive

**Referee extension, CLAIM.** This gives a second proof of the disk input at the M184 counts. The extra conclusion is regularity on a whole disk. The proof of the submitted expansion result in [the review](../REVIEW.md) is independent of this extension.

Use [X162 geometry §4](../../X162/geometry.md#L124). Assume the Euclidean angular filling near the core with the free period action already extended, $A_0>0$ after orientation, and definite canonical primitive. For an integer $m\ge2$ suppose $B,K$ are at least $C^m$ and $\Psi$ is $C^{m+1}$. Then one can take the normalized Cartesian flux embedding $X$ in $C^m$ jointly with longitude, with speed lift $\omega$ in $C^{m-1}$. The disk lifts of strength, pressure, $G$ and $I$ are $C^m$ if $p\in C^m$. All inverse coordinate maps of the disk are $C^m$. No estimate here puts the same number of derivatives on profiles in squared radius.

## 1. Make only the Taylor polynomial quadratic first

On a plane section with linear coordinates choose the sign $\epsilon$ and an oriented linear scaling so that $P=\epsilon(\Psi-\Psi_0)$ has quadratic part $|v|^2/2$. At each degree $d=3,\ldots,m+1$ use the current homogeneous degree-$d$ error $P_d$ and substitute $v=a-\nabla P_d(a)/d$. The change in the quadratic term at degree $d$ is $-P_d$ by Euler's identity. The square of the correction has degree $2d-2>d$, and the lower degrees do not change. Composing the finite list of polynomial changes leaves
$$
 P=|a|^2/2+E(a),\qquad \partial^i E=o(h^{m+1-i})\quad(0\le i\le m+1),\qquad h=|a|.
$$
These are ordinary Taylor remainders for the derivatives. Now on $h>0$ set
$$
 z=a\sqrt{1+2E(a)/h^2}.
$$
For $i\le m+1$, $\partial^i(E/h^2)=o(h^{m-1-i})$ by Leibniz. The same bound holds for the square root minus one, since each additional factor in the chain rule gains $m-1>0$ powers. Thus $\partial^i(z-a)=o(h^{m-i})$ through $i=m+1$. Filling the center gives a $C^m$ chart, with invertible derivative and $\partial^{m+1}z=o(1/h)$ off the center. Here and below, if derivatives through order $k$ on the punctured disk have continuous limits, the extension is $C^k$ by integrating each preceding derivative along a radius starting at positive radius and passing to zero.

The inverse section point $v(z)$ is $C^m$, $C^{m+1}$ off the center, with $\partial^{m+1}v=o(1/|z|)$. Differentiate the inverse identity off zero. Apart from the top derivative of the inverse times the invertible linearization, only the top derivative of the forward map can be unbounded. The radii are comparable, and the polynomial substitutions are smooth.

## 2. Retain the last derivative where it is multiplied by a displacement

For a scalar or matrix $a$ in this paragraph use the condition
$$
 a\in C^{m-1},\qquad a|_{z\ne0}\in C^m,\qquad |z|\,|\partial^m a(z)|\to0. \tag{*}
$$
It is preserved under smooth functions, including reciprocal and positive square root away from zero values, by the chain rule. Rotation averages and the weighted rotation integral for the angular primitive preserve it by differentiation on annuli. The same holds for the integral of $a(\sqrt t\,z)$ over $0\le t\le1$. At the top derivative the integrand is bounded by
$$
 |z|^{-1}t^{(m-1)/2}\sup_{0<|w|\le |z|}|w|\,|\partial^m a(w)|.
$$
This gives both differentiation on annuli by domination and the required limit. Lower derivatives pass through all the integrals on the full disk. Crucially, if $b\in C^m$ and $b(0)=0$, then $ab\in C^m$. In the order-$m$ product rule the term with all derivatives on $a$ tends to zero and every other term has a continuous limit. The extension argument above applies.

Let $n_0$ be the constant oriented plane normal in orthonormal plane coordinates and $Y=B/F$. In the $K$ flow product the section density and longitude speed are
$$
 j=(FK\cdot n_0)(v(z))\det Dv(z),\qquad q=\frac{Y\cdot n_0}{K\cdot n_0}(v(z)).
$$
Choose the orientation for $j>0$ and shrink for $q>0$. Invariance of $F\Omega$ and $Y$ gives longitude independence. The inverse estimate gives (*) for $j$, and $q$ is $C^m$. Write $J=\langle j\rangle$ and let $\mathcal P$ denote the mean-zero angular primitive on centered functions, given by the weighted rotation integral in X162.

* $f=\mathcal P(j/J-1)$ satisfies (*), hence $z\mapsto\operatorname{Rot}_{f(z)}z$ is $C^m$. Its derivative at zero is a rotation, and its angular derivative on each circle is $j/J>0$. Use the $C^m$ inverse. The radial $J$ is unchanged and the re-expressed $q$ is $C^m$.
* The area is now $J\,dt\wedge d\theta$ with $t=|z|^2/2$. Contraction with the projected $Y$ gives $-\epsilon\,dt$, so $\nu=\epsilon/J$. The longitude correction $\nu^{-1}\mathcal P(\langle q\rangle-q)$ is $C^m$ since its second factor is $C^m$ and vanishes at zero. This changes the longitude speed to $q_0=\langle q\rangle$.
* $\psi(t)=\int_0^t J q_0\,dt$ gives toroidal flux divided by $2\pi$. The disk multiplier $\sqrt{\psi(t)/t}$ satisfies (*) by the scaling integral, so its product with $z$ is $C^m$. Its derivative as a disk change at zero is a positive scalar times identity, giving the $C^m$ inverse.

The flow of $K$ from $v(z)$ evaluated at the shifted time is jointly $C^m$. Composing the inverse changes and scaling longitude by the constant $g$ yields $X$ of this class. The lift $\omega=\nu/(gq_0)$ is $C^{m-1}$ and nonzero near the core. In the formula $I=(1/q_0-A)/(\nu/q_0)$ the $C^m$ numerator vanishes at the center. Apply (*) before the flux rescaling to obtain $I\in C^m$. The other lifts follow by composition, and the joint identities are exactly [X162 lines 136–142](../../X162/geometry.md#L136). Polynomial changes of origin in flux are smooth Cartesian changes. This supplies the ordinary disk hypothesis of [X165 disk §§3–4](../../X165/disk_regularity.md#L42) at $m=4,5$.

In particular this construction avoids any need to infer radial differentiability from the continuity of an angular density at the low endpoint $r=3$, $m=2$. The original Hessian-integral chart by itself only supplies a continuous density there.
