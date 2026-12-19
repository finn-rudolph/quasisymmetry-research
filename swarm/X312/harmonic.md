# Can an algebraic first integral close the P5 conics?

**X312 • CLAIM, internally checked.** A negative test for one way around the final equations of [the cost map](math_cost_map.md). It generalizes [M185's two specializations](../M185/REVIEW.md#verdicts), which were off the P5 completion locus. [Exact identities](harmonic.py), [output](harmonic.txt). This addresses **only** the first-integral approach. [Spatial closure at nonzero slope](../../knowledge/graph/b99627ae.md) remains open.

## Statement

Let an arclength curve $\gamma$ have curvature $k>0$ and torsion $\tau$ on an interval, with
$$
 k^2=K=A+\sqrt{A^2-1}\cos 2\theta,\qquad
 \tau=\alpha-\omega/K,\qquad
 \theta=\omega(l-l_0),\qquad \omega\ne0,\quad A>1 .
$$
Here $A,\omega,\alpha$ are arbitrary **real constants**. This includes both speeds in [the P5 list](conics.md) and all pressure and wave choices on these geometries. Let $q=e^{i\theta}$. In the ordered Frenet frame $N,L,T$ the components of a constant spatial vector **cannot** all be algebraic in $q$, unless the vector is zero. In particular there is no nonzero vector with components $f(k)+k'g(k)$ for Laurent polynomials of any degrees. Nor can an algebraic choice of origin make the position algebraic in this frame.

Here is a stronger version. On any nonempty open subarc the **only polynomial identities** in the frame and $\gamma$, with coefficients algebraic in $q$, are identities of an arbitrary positively oriented orthonormal frame and arbitrary position. The assertion includes identities valid for one fixed initial frame and position. Both the Frenet frame and the first-column frame in [conics.md](conics.md) are algebraic changes of basis from the frame below. For the latter one must impose its known Gram matrix in place of orthonormality.

This is useful for deciding which questions to ask. [The vector of the rank-one wave](waves.md) would be a short route if it carried over. It cannot do so in this class. Conversely a rotation or translation after a **period** can vanish without a single algebraic identity along the intervening arc. No irrationality, nonclosure, or nonexistence of a formula for the pitch as a function of parameters follows.

## One harmonic

Write $a=\sqrt{A+\sqrt{A^2-1}}$, $b=1/a$, $v=a\cos\theta$, $w=b\sin\theta$. Then $v^2+w^2=K$, $vw'-wv'=\omega$. Put
$$
      E_1=(vN+wL)/k,\qquad E_2=(-wN+vL)/k,\qquad E_3=T .
$$
The extra normal spin is $\omega/K$, so the total is constant. In particular $E_1'=-vT+\alpha E_2$, $E_2'=wT-\alpha E_1$, $T'=vE_1-wE_2$. With $R$ this orthogonal frame and $e_3$ the third coordinate vector, set
$$
 g=\begin{pmatrix} R&\gamma\\0&1\end{pmatrix},\qquad
 g'=g C,\quad C=(c,e_3),\quad c=(w,v,\alpha).
$$
A pair $(u,t)$ denotes the rigid-motion matrix with rotation block $x\mapsto u\times x$, translation $t$ and bottom row zero. Thus
$$
 C=q C_++C_0+q^{-1} C_-,\quad
 C_\pm=(u_\pm,0),\quad u_\pm=(\mp ib/2,a/2,0),\quad C_0=(\alpha e_3,e_3).
$$
The dot product is bilinear over $\mathbb C$. Both $u_\pm^2=(a^2-b^2)/4$ are nonzero. The distinction $A>1$ matters here.

**Direct test for a fixed direction.** Components $z$ solve $i\omega q\,\partial_q z=-c\times z$. At an ordinary point of $q\ne0,\infty$ an algebraic solution cannot have a pole (compare orders). For a pole at infinity let the highest power of $q$ be $s>0$ on a sheet, allowing a rational exponent. The coefficient $z_s$ is parallel to $u_+$. Project the next equation
$$
 i\omega s z_s=-u_+\times z_{s-1}-\alpha e_3\times z_s
$$
onto $u_+$. Its right side is zero and its left side is nonzero. At zero use the lowest exponent and $u_-$. All entries are pole-free on the compact algebraic curve, hence constant. They must be parallel to both $u_+$ and $u_-$, so vanish. For $R^\top(\gamma-o)$ the equation has the extra constant $e_3$, invisible at both pole tests. A constant solution would have to vanish and then fails the constant equation. This proves the basic obstruction using only the two highest terms.

## All polynomial tests

The following argument is optional for the cost map. It explains why first taking quadratic or higher moments of the moving position cannot evade the same obstruction.

Write $\rho$ for a finite-dimensional representation of the rigid-motion Lie algebra on a complex vector space, in which $\rho(C_\pm)$ are diagonalizable. We will use the actions on polynomials of bounded degree, their rotation-invariant subspaces with translations acting trivially, and maps between such spaces. Diagonalizability in these cases follows from that of the basic rotation blocks (eigenvalues $0,\pm i\sqrt{u_\pm^2}$). It passes to tensor powers with the induced Lie action by adding eigenvalues, and to invariant subspaces, quotients and duals.

**Lemma.** Every rational solution $v(q)$ of
$$
            i\omega q\,\partial_q v+\rho(C)v=0
$$
is a constant invariant vector. Indeed
$$
 C_0=[C_\pm,(\alpha h_\pm,h_\pm)],\qquad
 h_\pm=(e_3\times u_\pm)/(u_\pm\cdot u_\pm).
$$
So $\rho(C_0)$ takes the kernel of $\rho(C_\pm)$ into its image. At a pole at infinity the top coefficient belongs to the kernel by the highest equation and to the image by the next one. These spaces meet trivially. The same holds at zero, and ordinary points have no poles. The constant vector is killed by all three coefficients. The two endpoints generate all rotations since their axes are independent in the horizontal plane and their bracket is vertical. Subtract the vertical rotation from $C_0$ and commute with rotations to get all translations. This proves the lemma.

Fix any total degree $d$ and let $P$ consist of complex polynomials of degree at most $d$ in $(R,x)$, restricted to real rotations and real positions. The Lie action used here differentiates $f(g\exp(tC))$ at $t=0$ in the variable $g$. Rotation acts by right multiplication on $R$. Translation differentiates in $x$ with coefficient $R t$ and lowers the degree in $x$. Both preserve total degree. Let $P_{\le j}$ be the subspace with degree in $x$ at most $j$ and $H_j$ its homogeneous degree-$j$ quotient. On $H_j$ translations act by zero. The rotations preserve a positive Hermitian form, for example use the ordinary tensor inner product on the ambient representative polynomials and take the orthogonal quotient by those restricting to zero.

Over $\mathbb C(q)$ take the subspace $W\subset P\otimes\mathbb C(q)$ of polynomials vanishing on the actual lifted curve $g(l)$. It is stable under $\nabla=i\omega q\partial_q+\rho(C)$ by the chain rule. If nonzero, choose the **least** $j$ with $W_j=W\cap P_{\le j}\ne0$ after scalar extension. Its top image $U\subset H_j\otimes\mathbb C(q)$ is isomorphic to $W_j$ and stable under the induced $\nabla$.

1. **$U$ is constant and rotation invariant.** On a real subarc avoiding the poles and rank drops of a rational basis of $U$, orthogonal projection onto it has rational entries in $q$ because $\bar q=1/q$. Along that arc transport in $H_j$ is unitary. A stable subbundle has a stable orthogonal complement by differentiating the inner product. Thus its projection satisfies the lemma for the commutator action on $\operatorname{End}(H_j)$, first on the arc and then as a rational identity. This proves the assertion.
2. **$W_j$ is also constant and invariant.** Let $L(q):U\to P_{\le j}$ be the inverse top-component lift onto $W_j$. This rational map satisfies
$$
 i\omega q\,\partial_q L+\rho_P(C)L-L\rho_U(C)=0.
$$
Indeed the expression belongs to $W_j$ on each constant input and has zero top component. Apply the lemma to $\operatorname{Hom}(U,P_{\le j})$. The constant lift intertwines all rigid motions infinitesimally. In particular its image is killed by translations, because they act trivially on $U$. At every fixed $R$, directions $Rt$ span the position space. Thus the image is independent of position, forcing $j=0$.
3. At $j=0$ a constant rotation-invariant subspace of polynomials vanishing on the trajectory is zero. At a fixed time, right rotations of the frame range over every rotation. The subspace is invariant under these rotations by exponentiating its infinitesimal action.

This contradiction proves $W=0$ in every degree. Finally any nonzero relation with algebraic coefficients gives a rational one by multiplying its conjugates in a common finite normal extension. The product is nonzero as a polynomial function on rigid motions. Indeed on a smaller regular subarc one can specialize all the coefficients at a point where none of the finitely many conjugate polynomials becomes identically zero. Nonzero real analytic functions with complex values on the connected rigid-motion group have nonzero product. The specialized product is therefore nonzero. This also covers changes of frame with algebraic coefficients and all algebraic combinations of the intrinsic data and their derivatives.

## Reproduction

From the repository root run

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/harmonic.py
~~~

The script checks the change of frame, the three coefficient matrices and the two commutator identities. The pole and subspace arguments are written proofs, pending independent review.

