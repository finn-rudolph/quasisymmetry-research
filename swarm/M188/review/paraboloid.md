# A mirror criterion for the paraboloidal tube

**Referee extension, CLAIM for a fresh check.** This replaces the five-line diagnostic in M188 result 1 by an argument about the axis and a transverse derivative. It also checks field asymmetry without assuming a Killing field would preserve the chosen tube.

Use the real undeformed paraboloidal chart of [X146 §1](../../X146/sections.md) with $0<k<1$, $u_0>|v_0|$, $\kappa=2N_f K'/\pi$, $N_f\ge1$, and any sufficiently small closed solid $V$ cut out by the displayed label about the displayed axis. I obtain
$$
\text{a plane reflection reversing }B\text{ and preserving }V
\quad\Longleftrightarrow\quad \delta+N_f K'/2\in K'\mathbb Z .
$$
There is no nonzero local Euclidean Killing field preserving $B$ in the connected tube. In particular $N_f=2$, $\delta=K'/4$ has identity return by [a712a9f3](../../../knowledge/graph/a712a9f3.md), has no reversing mirror of the solid, and still has no angular QS torus in the scope of [b640a3af](../../../knowledge/graph/b640a3af.md).

## Reflection

In the rotated axes of X146 and with $s=\zeta-\pi/4$ the axis is
$$
 C(s)=(a\cos s,b\sin s,c+\tfrac12\cos 2s),\qquad
 a=\sinh u_0-\sinh v_0>0,\quad b=\sinh u_0+\sinh v_0>0,\quad c=\sinh u_0\sinh v_0.
$$
The same formula with $u,v$ in place of $u_0,v_0$ gives the whole chart. By [Lemma 2](../proof.md#2-reversing-isometries) a reversing mirror of the solid fixes a whole section pointwise, so it takes **each** field line onto itself, reversing orientation. In particular $RC(s)=C(\xi(s))$ with degree $-1$. The first two components give $e^{i\xi(s)}$ as a Laurent polynomial in $e^{is}$ of modulus one. A nonzero gap between highest and lowest exponents would give a nonzero extreme Fourier coefficient of its squared modulus. Thus $\xi=d-s$. There is no second harmonic in the first two components, so the orthogonal part of $R$ preserves the vertical line direction. On the horizontal plane the linear part has determinant $-1$ by the ellipse parametrization. Hence the vertical coordinate is preserved up to a translation, which must vanish by averaging. Comparing third coordinates gives $d=0\bmod\pi$.

The two possibilities are exactly the coordinate reflections in vertical planes, acting by $s\mapsto-s$ or $s\mapsto\pi-s$ at fixed $u,v$. At their fixed sections $\zeta=\pi/4\bmod\pi/2$, the field must be normal. In particular $\Phi_u$ vanishes throughout an open section patch. From [the profile formula](../../X146/sections.md) this component is
$$
 p'(x)\,\operatorname{sn}(\tau|1-k^2)\operatorname{cn}(\tau|1-k^2)/d_p,
 \quad \tau=\kappa\zeta+\delta,\quad p=\operatorname{cd}(x|k^2).
$$
The derivative $p'$ is not identically zero. Thus $\tau=0\bmod K'$, giving the criterion. Conversely at that alignment the two transverse covector entries are odd about the section and the longitudinal one is even. The label is even as well. Hence the indicated reflection reverses $B$ and preserves the tube.

## Continuous symmetry of the field

For a Euclidean Killing field $K_0=v+\omega\times x$, $[K_0,B]=0$ gives $d(K_0\cdot B)=0$ by the Killing equation and closedness. By analyticity $K_0\cdot B=d_0$ is constant up to and on the axis. There $B=A C'/|C'|^2$, with
$$
 A=1/\Lambda+\Lambda/k,\qquad \Lambda=\operatorname{dn}(\kappa\zeta+\delta|1-k^2).
$$
This follows by taking $p=1,q=1/k$ in X146. The identity
$$
 A\,(v\cdot C'+\omega\cdot(C\times C'))=d_0|C'|^2
$$
extends meromorphically in $s$ (continue the square bilinearly). The nonconstant elliptic $A$ has [poles](https://dlmf.nist.gov/22.4) at infinitely many distinct values modulo real $2\pi$, by its imaginary period. The trigonometric polynomial in parentheses must vanish at all these poles. It therefore vanishes identically and $d_0=0$. The third harmonics of the first two entries of $C\times C'$ are $b\cos(3s)/4$ and $a\sin(3s)/4$, respectively. They force $\omega_1=\omega_2=0$. The third entry is $ab$, so the mean kills $\omega_3$. Finally the three components of $C'$ are linearly independent, forcing $v=0$.

Only the necessity for general phases and the Killing check are additional arguments. The aligned mirror, return values, and QS exclusions already follow from X146. No classification outside these tubes is intended.
