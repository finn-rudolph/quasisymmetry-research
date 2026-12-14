# A one-line Hessian obstruction and a mechanical integrability test

**CLAIM, internal proof.** Write $Q=p+|B|^2/2$ for total pressure and $\mathcal H=\nabla^2 Q$ in physical Cartesian coordinates. No finite Fourier hypothesis is made. These results exploit the dynamics of actual magnetic lines in the filling. The Jacobi equation here is a second-variation equation, unrelated to the name of the ellipsoidal vacuum family in [gardner.md](gardner.md).

**Theorem 1.** Let a regular magnetic torus of smooth MHD have a straight direction in a smooth nested collar. Suppose $J=0$ along just **one** magnetic trajectory on the torus. If $\mathcal H$ has a common real eigenvector along this trajectory, the transform must be rational and its shear must vanish.

In particular in vacuum **separation of total pressure in one Cartesian direction on a neighbourhood of the selected surface precludes shear** and excludes irrational transform there. No QS assumption, pressure profile away from the line, or symmetry of the geometry is required. This strengthens [mechanical.md](mechanical.md) in vacuum and covers both transverse and resonant traces at arbitrary winding. It even suffices that the mixed Hessian components vanish on the orbit. On an entire separated vacuum collar the vertical potential must be constant and all trajectories horizontal.

## 1. Factorization on one trajectory

Use magnetic time and let $A=\nabla B$, so $A w=\nabla_w B$. Differentiating the mechanical equation $\dot B=\nabla Q$ gives
$$
              \dot A+A^2=\mathcal H,\qquad \ddot B=\mathcal H B .
$$
On the given line $A$ is symmetric since $J=0$. For any bounded vector field $Y$ on the line with bounded derivative,
$$
 |\dot Y-A Y|^2
      =|\dot Y|^2+Y\cdot\mathcal H Y-\frac{d}{dt}(Y\cdot A Y).
                                                                  \tag{1}
$$
All uses of averages below can be on the closed line or on its closure with the invariant measure. For an irrational straight direction the smooth positive time change of linear flow has an invariant probability of full support, proportional to the inverse time-change density. One may integrate functions of surface points directly since all identities along the dense line extend to the torus in the applications.

For a fixed unit vector $e$ put $v=e\cdot B,\ Y=v e$. Then
$$
  \boxed{\displaystyle
      \left\langle |\dot Y-A Y|^2\right\rangle
                =-\left\langle v\, e\cdot\mathcal H (B-v e)\right\rangle .} \tag{2}
$$
This follows by integrating (1) by parts, using $\ddot B=\mathcal H B$. The left side is strictly positive if $v$ is not identically zero. Indeed $v$ has zero mean as the derivative of height. It must then have a zero on the compact orbit closure. If the left side vanished, $\dot v=(e\cdot A e)v$ everywhere there. A zero would give an entire orbit of zeros, dense in the closure in the irrational case, impossible. Thus for every such direction the mixed term on the right of (2) with the minus sign removed has strictly **negative** mean. A pointwise nonnegative sign suffices for the same obstruction as exact separation whenever height is nonconstant.

With a common eigenvector $e$, (2) forces $v=0$ on the orbit. The orbit lies in a plane, which cannot contain a compact immersed torus. Hence the transform is rational. The common eigenvector condition applies also when $v=0$ and does more than mere planarity in the next step.

## 2. Why the planar return cannot have shear

On the closed line choose the periodic orthonormal frame $(T,N,e)$ with $T=B/b,\ b=|B|$, and $N$ the oriented in-plane normal to the unit tangent. Put $d=e\cdot A e$ and $w=A e-d e$. Then $w\cdot T=0$ since $A$ is symmetric and $e\cdot\dot B=0$. Thus $w=h N$ for a scalar $h$. The equation for $\dot A$ and the eigenvector hypothesis give
$$
                \dot h=-(N\cdot A N+d)h=(\dot b/b)h ,
$$
using $\operatorname{tr} A=0$ and $T\cdot A T=\dot b/b$. Therefore $h$ has one strict sign or is identically zero.

The variational equation $\dot Y=A Y$ on the quotient by the flow, in the periodic frame $N,e$, has matrix
$$
                 \begin{pmatrix}
                    -d-\dot b/b & h\\ h & d
                 \end{pmatrix}.
$$
There is no added normal-plane connection term since $e$ is constant and $\dot N$ is tangential. The moving tangential component cancels by the variational solution $B$. The one-turn matrix is conjugate to the derivative of the first return on a transverse disk, since variation of return time adds only the flow direction. Its determinant is one by the trace integral. In straight angles of the collar, the return through one primitive circuit at this rational torus has both eigenvalues one, and is the identity to linear order exactly when the shear vanishes. Indeed in an integral basis with direction $\partial_t+q(s)\partial_x$, $q=0$ on the leaf, the section return is $(s,x)\mapsto(s,x+2\pi q(s))$.

If $h$ has strict sign, change the second coordinate's sign if necessary to have $h>0$. The one-turn matrix then has strictly positive entries. For instance remove the diagonal terms by positive factors and integrate the remaining cooperative two-component system from each positive basis ray. With determinant one its trace is strictly greater than two by the positive off-diagonal product, a contradiction. Thus $h=0$, the matrix is diagonal, and its two eigenvalues force identity. This proves Theorem 1. The same argument excludes a nonconstant separated vertical potential on an entire vacuum collar: the calculation (2) would make $B\cdot e=0$ everywhere, so in an open set the field lines lie in parallel planes. In that case the theorem still allows zero shear and rational planar lines. The distinction about the collar is made precise in §3.

## 3. Vertical energy

If $Q=F(x,y)-V(z)$ on a neighbourhood, Theorem 1 in vacuum forces **only horizontal straight-time trajectories** in the sense $B_z=0$, which permits a height-independent planar vacuum field. The vertical equation then gives $V'=0$ on the interval of heights and curl zero gives $\partial_z B=0$. Thus a separated vacuum collar with **nonconstant $V$** is impossible. A planar vacuum collar with constant $V$ is allowed and has no shear, for example the azimuthal vacuum. The theorem needs separation on just one orbit for the zero-shear conclusion.

A related signed bound applies with current. Write $B=(u,v)$ as planar and vertical components and $d=\partial_z v$. For a separating potential,
$$
            \dot d=-V''-d^2-\partial_z u\cdot\nabla_{xy}v,\qquad
            \ddot v=-V'' v .
$$
Multiply by $v^2$ in the first identity and integrate by parts using the second. On a recurrent torus with nonconstant height,
$$
             0=\left\langle(\dot v-d v)^2
                             +v^2\,\partial_z u\cdot\nabla_{xy}v\right\rangle ,
                                                                  \tag{3}
$$
and the first mean is strictly positive as in §1. Thus a nonnegative inner product in the second term is impossible. In particular on the sheared collar of mechanical.md let $E=V+v^2/2$, $p=P(E)$, and
$$
       L=E+P(E),\qquad A_0=\operatorname{curl}(v e_3),\qquad
       J+P'(E) A_0=h B .
$$
These follow from $A_0\times B=-\nabla E$ and the regular energy label there. The horizontal curl equations give
$$
             \partial_z u=-h\, i u+L'(E)\nabla_{xy} v,
$$
where $i$ denotes positive quarter turn. By divergence $h$ is constant on a sheared interval's individual irrational tori, hence on every torus by density. Thus $h=0$ on the selected leaf is incompatible with $1+P'(E)\ge0$. The vacuum result is a special case of the sign contradiction whenever there is vertical motion.

## 4. Phase-space formulation for all pressures

The factorization has a wider interpretation that does not require $J=0$. In Cartesian canonical coordinates $(q,\xi)$ consider
$$
               \mathscr H(q,\xi)=B(q)\cdot\xi+\tfrac12|\xi|^2 .
$$
Its zero section $\xi=0$ carries the magnetic flow. In vacuum translation of momentum by the closed form $B^\flat$ is canonical, so this is the usual natural Hamiltonian $|p_{\rm mech}|^2/2-|B|^2/2$ in $p_{\rm mech}=\xi+B$. With current this is the Hamiltonian of the Lagrangian $|\dot q-B(q)|^2/2$.

**Proposition 2.** On a sheared torus as in the brief, the differentials along the zero section of smooth local first integrals of $\mathscr H$ defined in a neighbourhood of that torus span rank at most two at each point. On a **resonant QS torus** with nonzero shear the bound is one. Thus regular three-integral mechanical integrability at the selected torus is impossible. Only the bracket to first order along the zero section is needed.

Indeed for any such integral $G$, its Hamiltonian vector field evaluated on the zero section gives a bounded variation $(Y,\eta)=(G_\xi,-G_q)$ along every magnetic orbit with
$$
                 \dot Y=A Y+\eta,\qquad \dot\eta=-A^{\mathsf T}\eta .
$$
This is obtained by differentiating the commuting flows or by the first derivatives of their Poisson bracket. Now $(Y\cdot\eta)^{\cdot}=|\eta|^2$. Recurrence forces $\eta=0$ throughout the torus. Consequently $[B,Y]=0$ there. Any such bounded variation is tangent under shear: in straight coordinates the radial component is constant along the line and a nonzero value would produce linear drift in the angular direction modulo the field direction, from the derivative of the pitch. Explicitly for $B=a(s,y)(\partial_{y_2}+\iota(s)\partial_{y_1})$,
$$
             \dot Y^s=0,\qquad (Y^1-\iota Y^2)^{\cdot}
                                   =a\,\iota' Y^s .
$$
The speed $a$ has one strict sign. This proves the rank-two assertion since $G_q=0$.

At resonance use the integral basis of [return.md](return.md). The flow on the torus is $B=F(x)\partial_t/g$ with $F=|B|^2$ nonconstant, and $Y$ is tangent. Commutation gives $Y^x$ constant on a line and $F'Y^x=0$ by periodicity of $Y^t$. At nonzero shear the rational surface and the periodic line data are analytic in analytic local sections as in [resonant.md, §1](resonant.md), so $F'$ is nonzero on a dense set of labels. Thus $Y^x=0$ everywhere by continuity and the rank bound is one.

This is a phase-space restriction on extra mechanical integrals, not a new integral supplied by angular QS. A line label for the magnetic flow alone need not extend off the zero section as a first integral of $\mathscr H$. The hypotheses of Theorem 1, (3) and Proposition 2 are different.
