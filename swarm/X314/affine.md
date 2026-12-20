# Affine symmetries of force-free line foliations

**CLAIM.** In the constant-pressure setting of [lines.md](lines.md), if the values of $B$ span three-space and $K(x)=Mx+a$ locally satisfies $[K,B]\wedge B=0$, then $M+M^T$ is scalar. More generally the proof uses a connected analytic domain with a compact invariant subdomain of positive volume and all trajectories bounded and recurrent. Recurrence here means return arbitrarily close to the initial point in forward time. This holds in the filling by the straight angles on each torus and the closed axis. No QS assumption is used in this lemma.

## 1. The time reparametrization is constant in space

The affine vector field and the line commutator identity continue to the whole domain. For its flow $\varphi_t$, let $L_t=e^{tM}$, $H_t=L_t^T L_t$. Then $\varphi_t^* B=f B$ for small times, with $B f=0$ since the affine Jacobian is constant in space. Write $\alpha_H=(HB)^\flat$ for a constant matrix $H$, and define
$$
      V_t=B^T H_t B,\qquad \eta_t=i_B d\alpha_{H_t}.
$$
Force balance $i_B d\alpha_I=0$ pulled back by $\varphi_t$ gives
$$
                 \eta_t=V_t\,d\log f .                            \tag{1}
$$
In the parameter ring $\mathcal R$ of [conformal §1](conformal.md) the two known quantities have Laurent polynomial coefficients. Thus at each point $d\log f$ is represented by rational functions of the parameters.

Along any single magnetic trajectory, the polynomials $V_t(x)$ have no common nonunit factor as $x$ varies along that trajectory. Indeed a common factor has a complex zero in the affine and multiplicative parameter space by the weak Nullstellensatz. At that specialization $H_t$ is still a complex symmetric invertible matrix. Then the velocity directions of the entire trajectory lie on its nonsingular complex projective conic. There are infinitely many such real directions because continuous motion with finitely many projective directions would be straight and unbounded. Thus the conic coincides with its conjugate by irreducibility and finite intersection of distinct conics. It is defined by a real nonsingular indefinite quadratic form, after scalar multiplication. In principal axes of such a form, the projection onto the axis with lone eigenvalue sign is bounded below in absolute value by a positive constant times the speed. It has fixed sign. This is incompatible with recurrence (or boundedness with speed bounded away from zero).

But $d\log f$ is invariant under the magnetic flow. Its values at points along one trajectory are carried to each other by invertible matrices independent of the affine motion parameter. These are rational identities by injectivity of the parameter ring. They only need the small time interval on which the affine comparison is defined along the finite magnetic segment in question. Thus any denominator in a reduced component at one point divides $V_t$ at **every** point on that trajectory, by (1). Consequently $d\log f$ has entries in $\mathcal R$.

For generic spatial $x$, every parameter monomial with nonzero coefficient matrix in $H_t$ occurs in $V_t(x)$. Otherwise by real analyticity $B^T H_* B=0$ identically for a nonzero complex symmetric matrix $H_*$. Nonsingularity was just excluded. A singular ternary quadratic factors over $\mathbb C$ into linear forms, one of which must then vanish on the entire field by analyticity. A nonzero real or imaginary part contradicts the span hypothesis. At such a generic point the support of each component of $\eta_t$ is contained in the support of $V_t$. Comparing largest and smallest exponents in each variable in (1) shows $d\log f$ to be independent of the parameters. It vanishes at $t=0$. Hence $[K,B]=u B$ with spatially constant $u$ on the connected domain, by differentiating at zero and using continuity. In particular $f=e^{ut}$ where the flow remains in the domain, and
$$
                     i_B d\alpha_{H_t}=0                           \tag{2}
$$
for all real $t$ by the polynomial identity.

## 2. A compact matrix group

Choose a compact subsolid $V$ bounded by a supplied torus. Its velocity Gram matrix $\int_V B B^T$ is positive definite by analyticity and the span hypothesis. For small $t$,
$$
          \int_V e^{ut} |L_t B|^2\,dx=\int_V F\,dx .                 \tag{3}
$$
Indeed the left side integrates $(\varphi_t^*\alpha_I)(B)$. Its derivative is the integral of $B$ applied to $\varphi_t^*(\alpha_I(K))$ since the pulled-back contraction $i_K d\alpha_I$ annihilates $B$. Integrate by divergence and tangency. The identity (3) continues as an exponential polynomial in $t$, without any global invariance of $V$ under the affine motion. For the more general statement one may use any compact invariant subdomain of positive volume, using invariance of its volume measure under $B$ in this calculation.

Thus $e^{t(M+uI/2)}$ is bounded for all positive and negative real $t$. Its generator is diagonalizable with purely imaginary eigenvalues by the Jordan normal form. Unless that generator is zero, a real linear coordinate change makes it a nonzero rotation in the horizontal plane. The original Euclidean metric in this frame is some constant positive definite matrix $G$.

## 3. Metric coefficients of a rotation

In these linear coordinates (2) holds for each matrix $R_t^T G R_t$ with $R_t$ an ordinary horizontal rotation. Here the equation means that the one-form with those matrix coefficients applied to the coordinate vector of $B$ has exterior derivative annihilating $B$. This notation is valid also after a non-orthogonal linear change since it is a covariant equality. Divergence in the new coordinates is still zero by the constant Jacobian. By scaling the vertical and horizontal coordinates separately we can make the average matrix the identity. Thus we have ordinary Euclidean force-free equations in these coordinates, as well as (2) for each Fourier coefficient matrix separately.

**Mixed terms.** If the cross terms between horizontal and vertical directions are nonzero, the first Fourier modes give (2) for both symmetric cross matrices. Write $B=(u_1,u_2,w)$, $D=B\cdot\nabla$ in these coordinates. For $i=1,2$ this gives
$$
            (D w) e_i+(D u_i)e_3=\nabla(w u_i).
$$
Hence $D w$ is locally a function of height alone, since $\partial_1(wu_1)=\partial_2(wu_2)=D w$ and both off-diagonal derivatives vanish. Adding the two equalities and using divergence gives
$$
                       D w=-2 w\,\partial_3 w.
$$
This makes $w$ zero on every trajectory. At a point of zero vertical velocity, the second-order equation for height with acceleration a function of height has the constant solution by the last equality. Equivalently, the last equality alone is a homogeneous first-order linear equation along each trajectory. A nonzero $w$ would have fixed strict sign on the line, contradicting recurrence of the height. This contradicts the span hypothesis.

**Horizontal anisotropy.** If the horizontal block is not scalar, the second Fourier modes give (2) for the complex symmetric matrix $v v^T$, $v=(1,i,0)$. Thus $U=u_1+i u_2$ satisfies
$$
                         (D U)v=U\nabla U .
$$
It follows that the horizontal components are independent of height, first where $U\ne0$ and then everywhere. Divergence makes $w$ locally affine in height. Ordinary force balance in the averaged metric gives
$$
         w\nabla_{\!h} w=(\partial_1 u_2-\partial_2 u_1)(-u_2,u_1),
$$
where the derivative on the left is horizontal. The right side is height independent. On any open box where the height slope of $w$ is nonzero, compare quadratic and linear coefficients in height to conclude that both the slope and intercept are horizontally constant. Thus $w$ would be an affine function of height alone throughout the connected domain by analyticity, impossible for bounded recurrent motion unless $w$ vanishes. If the slope is zero everywhere, taking the horizontal pairing gives $w\,D w=0$, so $w$ is constant along each orbit and again zero. Both possibilities contradict the span hypothesis.

Consequently $G$ is rotation invariant. The group with generator $M+u I/2$ preserves the original Euclidean metric, which says exactly that $M+M^T=-u I$. This proves the claim.
