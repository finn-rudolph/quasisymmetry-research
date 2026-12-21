# A second orbit test for a rotational scalar trace

**CLAIM. Theorem R.** Let $S$ be a regular torus of revolution with rotational strength in an analytic filling in which all lines close. No requirement of QS, rotational spacing, or symmetry of any other supplied level. Let $R$ be its unit angular rotation field. Unless $[R,B]=0$ throughout the connected analytic domain, pressure is nonconstant and the following **two** orbit tests and **two** period conditions hold.

The tangent trace is rotational by [Q §1](trace.md) applied to rotations. It must have nonzero meridional speed everywhere. Otherwise by closedness of the orbits the meridional speed vanishes identically, and then $B=\ell\nabla\phi$ on $S$ by closedness of the tangent covector. Its primitive period varies there, impossible by [G §1](commuting.md). At constant pressure [Q](trace.md) already gives the rotation. Use an outward-increasing regular label $x$, zero on $S$, write $P=p'(x)$ and denote the primitive period in magnetic time by $T(x)$. Write $m\ge1$ for the order of $p-p(0)$.

On $S$ let $\xi$ be the minimizing transported covector from Q (3), and write
$$
              \xi^\sharp=h B+w R,\qquad
              B\chi=w,\qquad \overline\chi=0 .
$$
Here a bar denotes the mean in magnetic time over an orbit. The primitive exists since $\bar w=0$ by minimization. Both $h,w$ and the zero-mean primitive $\chi$ are rotational. Choose **any rotational** positive spacing $f_*$ satisfying $\operatorname{div}_S(f_*B)=0$, for example $1/(rv)$ with $v$ the positive meridional speed. With the convention of [Proposition 15](trace-geometry.md) set $G_*=f_*\,\mathrm{II}(B,\xi^\sharp)$. Then
$$
             \boxed{\quad\overline{G_*}=0,\qquad
                         \overline{\chi G_*}=0.\quad}               \tag{1}
$$
In a collar form $\Theta$ on each orbit separately by Q (3) on the corresponding surface. Necessarily
$$
       \boxed{\displaystyle
                  \frac{T'(x)}{P(x)}-\Theta=O(x^2).}                \tag{2}
$$
The quotient extends smoothly to zero. The first test and equality of the constant terms already follow from Proposition 15 and Q. In particular any failure in (1) on the physical trace alone forces a global rotation of the field. The first-order contact in (2) is additional information even for up-down symmetric data for which the second test in (1) is automatic.

## 1. Coordinates and leading coefficients

Take the label $x$ analytic. This is possible since the pressure variation has finite order $m$ in a regular label, and after division by $x_{\rm old}^m$ the remaining factor is smooth and nowhere zero nearby. The signed real root of $\pm(p-p(0))$ with outward sign is analytic. Indeed a derivative of order $m-1$ in a transverse direction gives an analytic regular defining function locally, so the pressure is divisible by its $m$-th power with analytic nonzero quotient. A smooth regular relabeling preserves (2).

In fixed coordinates $(x,y,\tau)$ on a possible finite cover of the collar, arrange
$$
        B=T(x)^{-1}\partial_\tau,\quad X=\partial_x,\quad
        Y=\partial_y,\quad Y|_{S}=R,\quad
        dV=H(x,y)\,dx\,dy\,d\tau ,
$$
using a positive volume density. The $\tau$ period is 1 and $y$ is periodic of period $2\pi$. On $S$ use the commuting flows of $B$ and $R$ from one point. They give a finite cover by independence. Extend the initial $y$ circle smoothly to nearby levels and flow by $\tau T(x)$. This gives the required local diffeomorphism and covers by compactness, since the maps stay immersions. Solenoidality makes $H$ independent of $\tau$. Decompose $X=f n+V$ into normal and tangent parts. On $S$ write $f=a(y) f_*$ by the divergence equation. In particular $H(0,y)$ is a constant multiple of $a(y)>0$.

Put
$$
  u=R x,\qquad b=[R,B],\qquad q=R Q=P u+B\cdot b,\qquad Q=p+|B|^2/2 .
$$
If the field does not commute with the rotation take $b=x^k C+O(x^{k+1})$ with $k\ge1$ least and $C$ nonzero somewhere. Divergence makes $C$ tangent. Since $R$ is Killing,
$$
       \nabla q=\nabla_B b+\nabla_b B,\qquad b^x=-B u .
$$
Thus $q=O(x^{k+1})$ as it vanishes on $S$, and $C^\flat|_{TS}$ is transported by $B$ exactly as in Q (1). In the coordinate frame write
$$
       b=b^x X+b^Y Y+b^B B .
$$
The bracket gives $\overline{b^Y}=0$ and $\overline{b^B}=-(T'/T)\bar u$ at every $x,y$. The transported covector of $C$ has constant components along $B,Y$ on each orbit. The mean-zero $Y$ component of the **vector** $C$ therefore forces
$$
       C=(B\cdot C)\xi^\sharp
$$
by the minimization in Q (3), including when $B\cdot C=0$. Hence $P u$ has exact order $k$ and
$$
 P=P_* x^{m-1}+O(x^m),\qquad u=x^d U(y)+O(x^{d+1}),\qquad
 d=k-m+1\ge1,\qquad C=-P_* U\,\xi^\sharp .                        \tag{3}
$$
Here $P_*\ne0$, $B u=O(x^{k+1})$, and $U$ is nonzero on a dense set by analyticity of $R x$ in physical space. The leading coefficient can be computed intrinsically by restricting $u/x^d$ to $S$. Also $U$ vanishes somewhere. For instance the enclosed flux of $R$ is zero, giving $\int U(y) H(0,y)\,dy=0$ by the divergence theorem and taking the leading coefficient. The means of $b^B$ above give $T'=O(x^{m-1})$ and $T'/P=\Theta$ at zero.

## 2. A projected identity throughout the collar

Here $Y$ is the extended frame, and the functions $h,w,\chi$ are recomputed by the same minimization in the frame $B,Y$ on each level. Let $G=f\,\mathrm{II}(B,\xi^\sharp)$ there. Thus $G|_S=a G_*$. Write $\dot z=B z$ on scalars or frame coefficients, and use $\dot{}^{-1}$ for its zero-mean periodic inverse on mean-zero data. We claim
$$
        -\frac{T'-\Theta P}{T}\bar u
             =\overline{h q-\chi\,Yq-2G(u-\bar u)} .               \tag{4}
$$
To check the terms, put $\beta=B^\flat$ and $L=d\beta(X,Y)$. The form has
$$
      d\beta(X,B)=-P,\qquad d\beta(B,Y)=0,\qquad \dot L=0 .
$$
The last identity follows by exterior differentiation, using $[X,B]=-(T'/T)B$ and $[Y,B]=0$. The linearized acceleration equation is $\mathcal L_B b^\flat=dq-\iota_b d\beta$, hence
$$
       (b\cdot Y)^{\displaystyle\cdot}=Y q+L\dot u .
$$
In particular $\overline{Yq}=0$. Pair the actual tangent part of $b$ with $\xi$. With $c=\xi(Y)$, constant along the line, this gives
$$
     b^B+c b^Y=h(q-Pu)+w(b\cdot Y)+\dot u\,\xi(V).
$$
Averaging, the term with $w$ contributes $-\overline{\chi Yq}+L\overline{w u}$. Integration by parts in the last term uses
$$
         (\xi(V))^{\displaystyle\cdot}
            =T'/T+2G-P h+L w .                                    \tag{5}
$$
Indeed $[f n,B]=-(T'/T) B+[B,V]$ is tangent and its metric dual on the tangent plane is $2f\,\mathrm{II}(B,\cdot)+d\beta(X,\cdot)|_{TS_x}$, by the definition of $d\beta$ and $B\cdot f n=0$. This gives (5) since $\xi$ is transported. Use only $u-\bar u$ when integrating by parts, and $\bar h=\Theta/T,\ \bar w=0$. Cancellation gives (4).

## 3. The next order

By Proposition 15, $\overline{G_*}=0$. The gradient equation at degree $k$, paired with $X$ on $S$, has only the normal term since its tangential projection is zero. It gives
$$
      q_{k+1}=-\frac{2P_*}{k+1} U a G_* .
$$
For the same degree of $u-\bar u$ use $\operatorname{div}b=0$, i.e.
$$
         H^{-1}\partial_x(H\dot u)=\dot b^B+H^{-1}\partial_y(H b^Y).
$$
Using (3) and integrating the coefficient of degree $k$ along the orbit gives
$$
       [x^{k+1}](u-\bar u)
          =-\frac{P_*}{k+1}
             \left[ U(h-\bar h)+\frac{(aU)_y}{a}\chi \right]_{x=0}.
$$
There are no lower terms since $\dot u=O(x^{k+1})$. As the quantities with a star and $h,\chi$ on $S$ are independent of $y$, substitution in (4) cancels both $h G_*$ terms. The two $\chi G_*$ terms add. With $D(y)=[x^m](T'-\Theta P)$ the result is
$$
         -\frac{D(y)}{T(0)} U(y)
              =\frac{4P_*}{k+1}\,(a U)_y\,\overline{\chi G_*}.      \tag{6}
$$
If the constant mean on the right were nonzero, this would be a regular homogeneous first-order scalar equation for $a U$ with a zero. This contradicts (3). Thus the second mean vanishes, and $D=0$ by density, proving (1) and (2).

For a pair of angular tori of independent helicities this applies as soon as one is QA on a torus of revolution, by [X170 transverse](../X170/transverse.md) and [intrinsic](../X170/intrinsic.md). If a commuting rotation follows, it preserves both selected tori by [E §§1, 5](lines.md), and the entire supplied filling at nonconstant pressure. Neither surface in the unrestricted problem need have rotational scalar data.
