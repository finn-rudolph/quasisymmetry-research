# Exact return and averaged force miss the first sinusoid

**X312 • CLAIM, internally checked.** A control for a potential simplification of 17–18, 24–28. See [the circulation calculation](returnarea.md) and [X162's physical criterion](../X162/criterion.md). The example **fails the pointwise equilibrium equation** in transverse degree two. It is not a counterexample to the pressure theorem. Its purpose is to distinguish a common return, including its whole differential, from pointwise force balance.

## What holds

For each integer $n\ge1$ there are smooth data on an embedded open solid torus with the following properties. Spatial length and field strength are normalized at the axis.

* The axis is a noncircular strictly convex planar curve of length $2\pi$. The field $B$ is nonvanishing and divergence-free, and **every magnetic orbit has least time period $2\pi$**. In particular its return and all derivatives are exact. A commuting volume-preserving free circle action $K$ has $B\times K=n\nabla\psi$ on the whole solid, with $\psi$ a definite label. The pressure is a smooth function of $\psi$ of positive slope. The regular levels are nested tori carrying nonconstant strength.
* With $\Phi_t$ the actual magnetic flow and $\alpha=B^\flat$, the covector force error satisfies the exact identity
$$
          \int_0^{2\pi}\Phi_t^*(\iota_B d\alpha-dp_{\rm phys})\,dt=0.        \tag{1}
$$
In particular the differential of magnetic circulation has the correct pressure relation on all nearby fibers.
* In smooth disk coordinates $l,u,v$ the action is $\partial_l$, $\psi=(u^2+v^2)/2$, and the flux identity and constant speed $n$ are exact. The angular strength and pairing hypotheses hold to **all Taylor orders** at the core with $b_*=1+u$. The radial source has the correct mean in the force equation. No exact joint Boozer charts on the real tori are claimed.
* At the axis $\chi=B\cdot(\nabla |B|^2\times\nabla\lambda)=-2\sin(nl)$, where $\lambda=B\cdot\operatorname{curl} B/|B|^2$. The circulation ratio $\Lambda=\oint(\operatorname{curl} B)\cdot dX/\oint B\cdot dX$ has the nonzero differential predicted by this first wave. This also realizes singularity of the first two-by-two matrix in [the averaged equations](returnarea.md#3-the-operator-on-the-transported-term).

The construction uses three separate facts. The first is a positive eigenfunction for the twist of a **closed** axis. The second is the missing mean when angular curl is inverted. The last is a change of magnetic labels, flat at the core.

## 1. A closed axis at the exceptional value

Take $0\le c\le24/25$, arclength $l$ and
$$
       k=1-c\cos(2nl),\qquad \tau=0,\qquad K_0=k^2 .
$$
The plane tangent turns through $\pi/n$ on each interval of length $\pi/n$. The rotated displacements add to zero, and this positively curved curve of total turning $2\pi$ is embedded and strictly convex. For example, projection onto a fixed normal has precisely one maximum and one minimum by strict increase of tangent angle. Every point is the unique maximum in its own outward normal direction.

Choose the positive periodic principal eigenfunction $y$ and the constant $C$ in
$$
        y''=n^2 K_0^{-1}(C-K_0-K_0^{-1})\,y.
$$
Equivalently maximize
$$
 \frac{\int[(1+K_0^{-2})y^2-(y'/n)^2]\,dl}{\int K_0^{-1}y^2\,dl}.
$$
With denominator one the maximizing sequence is bounded in $H^1$, hence has a uniformly convergent subsequence. Lower semicontinuity of the Dirichlet term gives a maximizer. Replace it by its absolute value. The equation and uniqueness at a double zero give strict positivity, and constancy of the Wronskian or integration of the ratio gives uniqueness with this normalization. The same compactness argument, now using the equation for derivatives, gives continuous dependence in $C^1$ on $c$. The eigenfunction is even and of period $\pi/n$. Set
$$
 I_2=nC/2,\qquad \sigma=y'/(ny),\qquad p=(\log k)'-n\sigma .
$$
Here $p$ names the jet of 19. This gives exactly the Riccati equation
$K_0\sigma'+n(K_0^{-1}+K_0(1+\sigma^2))=2I_2$. In particular $p$ is odd.

At $c=0$ we have $p=0$. At the other endpoint, testing the quotient on a constant and using Cauchy–Schwarz gives
$$
         C\ge\langle K_0^{-1}\rangle=(1-c^2)^{-3/2}>5 .
$$
On $[0,\pi/(2n)]$, $K_0$ increases from below one to less than four. Therefore $K_0+1/K_0$ first decreases to two and then stays below five on its increasing side. Since $y'$ vanishes at both ends, $y''$ must have negative sign then positive sign, with a single switch. Hence $y'\le0$ on this half period. By reflection,
$$
 \left\langle p\sin(2nl)\right\rangle
 \ \ge\ \left\langle (\log k)'\sin(2nl)\right\rangle
 =\frac{2nc}{1+\sqrt{1-c^2}}=\frac32 n .
$$
The two elementary means here follow from $\langle(1-c\cos t)^{-1}\rangle=(1-c^2)^{-1/2}$ by differentiation and division. Fix an interior $c$ with
$$
                       \langle p\sin(2nl)\rangle=n .                      \tag{2}
$$

## 2. First wave and local failure

Use the disk of [19](../../lean-pressure/statements/PressureRows.md). Let $R=u\partial_v-v\partial_u$, $\mathcal L=\partial_l+nR$, and $\theta$ be disk angle. Set
$$
 \mathcal P=(1-2\psi)^{3/2},\qquad b_*=1+u,\qquad
 S_*=\mathcal P/b_*^2,\qquad p_* =p_0-\mathcal P .
$$
Then $\langle S_*\rangle_\theta=1$. This normalization will give **equal return times**. Write $I=I_2(u^2+v^2)+\cdots$, $G=\mathcal P-nI$ and
$$
    \alpha_*=\mathcal P\,dl+I(d\theta-n\,dl)+\beta\,d\psi,\qquad
    \beta_{\rm part}=\frac{p_{*,\psi}}n R^{-1}(S_*-1).
$$
Take the zero-mean primitive. Initially try the transported first wave
$$
            H_1=a(l)u+b(l)v,\qquad a=-\sin(nl),\quad b=\cos(nl).
$$
Do the order-two solves with $\beta_1=[\beta_{\rm part}]_1+H_1$. Write $Q$ for the remaining $Q_2$, with $Q^\circ$ its value for the zero wave. By [19](../../lean-pressure/statements/PressureRows.md#reconstruction-and-equations),
$$
          Q=Q^\circ+\tfrac23(pa+nb).
$$
Here $Q^\circ$ has period $\pi/n$ by the choice of poloidal data and axis, whereas the added term reverses sign after $\pi/n$ and is nonzero at zero. Thus $Q$ does not vanish identically. But (2) and oddness give
$$
            \langle Q\cos(nl)\rangle=\langle Q\sin(nl)\rangle=0 .
$$
This is exactly the vanishing of the two first averaged residuals in [equation (2) of the circulation calculation](returnarea.md#2-at-any-first-unresolved-degree). In particular the averaged tests are compatible with a nonzero transported first wave on a real closed axis.

Now **drop pointwise transport** and change the actual radial coefficient to
$$
              \beta_1=[\beta_{\rm part}]_1+H_1-3Qv/n .                    \tag{3}
$$
This does not change the order-two displacement. It cancels the unsolved curl $3Q u/n$ by the added angular derivative, with the pivot column still zero. Its additional term has zero magnetic-line mean, by the two averages just computed. This is how the defect evades the circulation test.

At every later degree we will realize the pairing jets of $\alpha_*$. At the core $\lambda=2I_2$ and
$$
     [\lambda]_1=2p_{*,\psi}(0)u/n-RH_1+3Q u/n .
$$
Indeed $\lambda$ is the coefficient of $\alpha_*\wedge d\alpha_*$ divided by $\mathcal P$ in the given coordinates. For the linear term in the radial coefficient its increment is minus the angular derivative, whether transported or not. Since $d|B|^2=2du$ and the axial volume is $du\wedge dv\wedge dl$, this gives $\chi=2a$. In line labels $(U,V)^\top=T_{-nl}(u,v)^\top$ one has $H_1=V$, $RH_1=U$, and $\Lambda$ has linear term $-U$ by averaging. This agrees with the differential predicted by the first pair.

On the other hand
$$
 \iota_{\mathcal L}d\alpha_* - S_* dp_*
     = \mathcal L(\beta-\beta_{\rm part})\,d\psi .
$$
Its quadratic part is $-3(Q'v+n Q u)d\psi/n\ne0$. All higher corrections preserve this failure. Force balance holds through degree one.

## 3. All angular jets and exact volume

Here are details to avoid assuming that an arbitrarily chosen radial coefficient can be realized. At shape degree $m=j+1\ge3$, the first three solves of 19 use only previous radial coefficients, the fixed volume and lower profiles. The current $I$ coefficient of degree $j+2$, if present, first affects the disk curl at this step. The unknown $\beta_j$ contributes $R\beta_j$ to the curl before division by $m+1$. The free binormal displacement $f(l)u^{j+1}\mathbf L$ contributes
$$
  (j+1)k\{(f'+(2n\sigma-(\log k)')f)u^j-jn f u^{j-1}v\}.
$$
These statements follow directly from the four pivots of 19, valid at arbitrary degree for smooth formal sources. In particular the determinant and longitudinal solves need neither of the new source coefficients.

For odd $j$ the circular mean of any such curl is zero, so take $f=0$. For even $j$ let $I$ acquire a coefficient $i_j$ at $(u^2+v^2)^{(j+2)/2}$. Its contribution on the unit circle is $-(j+2)i_j$. The mean equation therefore has the form
$$
 f'+(2n\sigma-(\log k)')f
      =\frac{(j+2)i_j-A(l)}{(j+1)k\langle\cos^j\theta\rangle},
$$
where $A$ is known. The integrating factor $y^2/k$ is positive and periodic. The integral of the right side times that factor has nonzero slope in $i_j$. Choose $i_j$ to make it zero and integrate for a periodic $f$. In both parities the remaining curl is centered, so invert $R$ to solve for a centered $\beta_j$. The homogeneous disk covector with zero curl left at a given degree is exact, and the next Euler solve cancels it. This constructs all the pairing, strength and determinant identities as formal Taylor identities, with smooth periodic coefficients. No force identity has been used in this step.

Realize the formal displacement by a smooth periodic map on a tube, by the Taylor extension theorem with parameters. Equivalently multiply each homogeneous coefficient by a radial cutoff equal to one near zero, shrinking its support so the degree-$m$ term has norm at most $2^{-m}$ in all derivatives through order $m-1$. The first columns and embedded core give an embedding after shrinking, by local invertibility and compactness. Its determinant $S_0$ differs from $S_*$ by a function flat on the core. Compose in the second coordinate with $v_0(l,u,v)$ defined by
$$
          \int_0^{v_0} S_0(l,u,t)\,dt=\int_0^v S_*(u,t)\,dt.
$$
It is the identity to all orders. Now use $B=\mathcal L/S_*$ in the resulting coordinates. This has the exact prescribed flux, is divergence-free, and has common least magnetic time $2\pi$ since $n$ is a nonzero integer and $S_*$ has unit mean. All jets of the magnetic covector and strength are the ones constructed. In particular the strength varies on every sufficiently small label circle, uniformly by the first derivative.

## 4. Exact average force without disturbing any jets

There is a useful final distinction between a formal averaging argument and (1). In magnetic time, set
$$
         P(z)=\frac{1}{2\pi}\int_0^{2\pi}|B|^2(\Phi_t(X(0,z)))\,dt
$$
in the fixed line labels $z=(U,V)$. This equals magnetic circulation divided by $2\pi$ and is $\mathcal P(\psi)$ up to a flat function. Choose $p_{\rm phys}=p_0-P$ along each orbit. Then by Cartan's formula
$\iota_B d\alpha=\mathcal L_B\alpha-d|B|^2$, and integrating the Lie derivative over the common period gives zero. This proves (1) exactly.

It remains to ensure pressure is a true flux function and the commuting action still preserves volume. In coordinates $(t,z)$ of magnetic time and initial labels the volume is $dt\wedge dU\wedge dV$. We can straighten $P$ by an area-preserving label change equal to the identity to all orders. For details let $r_*=\mathcal P^{-1}(P)$ in the **$\psi$ variable**. It is $\psi$ plus a flat function. Solve $r_*=s$ in polar area coordinates $(\psi,\phi)$, obtaining $\psi=\psi(s,\phi)=s+\text{flat}$. Radial differentiation in this variable costs at most fixed inverse powers of radius and preserves flat errors. Write
$$
       A(s)=\langle\psi(s,\phi)\rangle_\phi,\qquad
       \psi'=A(s),\qquad
       \phi'=\int_0^\phi \psi_s(s,\theta)/A'(s)\,d\theta .
$$
Then $d\psi'\wedge d\phi'=d\psi\wedge d\phi$, and the map in Cartesian coordinates is the identity plus a smooth flat function. Indeed derivatives of each error in polar coordinates are smaller than every power, also after the fixed powers lost in returning to Cartesian coordinates. Thus $P=\mathcal P(A^{-1}(\psi'))$ exactly. Restrict to a small round disk of the new labels $z'$ and keep magnetic time.

Finally recover the angle $l'$ by
$$
             t=\int_0^{l'} S_*(T_{na}z')\,da,
             \qquad (u',v')^\top=T_{nl'}z' .
$$
The unit mean makes this a smooth global angular coordinate. Compared to the original coordinates the change is flat. The volume is $S_*\,du'\wedge dv'\wedge dl'$ since both rotations and the preceding label change have determinant one. In these coordinates the commuting action is generated by $\partial_{l'}$, $B=(\partial_{l'}+nR)/S_*$ and $B\times\partial_{l'}=n\nabla\psi'$. This gives the asserted exact symmetries of the flow, volume, pressure and levels. The strength and pairing statements retain their **Taylor** scope. They need no claim about vanishing of flat errors off the core.

This control requires no numerical choice of $c$ or finite Fourier approximation. The identities involving the first two shapes and the free term used in §3 are checked in [returnarea.py](returnarea.py) with [output](returnarea.txt) and [frame.py](frame.py). The existence arguments above are analytic and geometric, pending independent review.
