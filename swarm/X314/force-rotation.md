# Rotational total pressure with constant pressure

**CLAIM.** Assume the setting of [Proposition 3](rational-rotation.md), with $\ell\ne0$, and pressure constant in the filling. Then $F=|B|^2$ is rotational and $J=\lambda(s) B$ with $\lambda$ a smooth flux function on regular collars, since $B\lambda=0$ and irrational tori are dense.

**Theorem I.** One transverse angular QS torus forces $[R,B]=0$ and preserves the entire given filling by rotation. The same holds for resonance if $\lambda L'=0$ there. In particular with one nonclosed trajectory somewhere, the conclusion holds for **all vacuum** fillings having rotational strength and any angular torus, since a vacuum closed magnetic line cannot be a meridian (its magnetic circulation is positive). This does not assume rotation of the domain.

The proof below also gives a transverse result if $p'$ vanishes only at the selected torus, provided $J=\lambda B$ with constant $\lambda\ne0$ on this torus. It does not need $\lambda$ on other tori in that case.

## 1. Nonzero current on a transverse torus

By Proposition 3 some orbit has $D=0$. On $S$,
$$
                  D=L'\nabla s+\lambda B\times R .                  \tag{1}
$$
If $L'=0$ and $\lambda\ne0$, this orbit has $R$ parallel to $B$ and constant radius $r$ with $F=\ell^2/r^2$ throughout, contradicting transversality. Take $\lambda L'\ne0$. At an exceptional orbit $Y=\beta R$, $\beta=A/\ell\ne0$, by Proposition 3. Thus $\lambda+hL'\beta=0$ on $S$, with $h$ as in [Lemma 2](point-fold.md).

Fix such an orbit. At some time on it $\dot Q\ne0$ and the meridional velocity $u$ has nonzero component tangent to a $Q$-level. Indeed $u$ never vanishes here. Otherwise, by time analyticity $\nabla Q$ would be parallel to $u$ throughout the orbit, with a smooth proportionality factor. The vertical velocity would solve $\ddot z=a(t)\dot z$. Periodicity of $z$ forces constant height, impossible for an everywhere regular closed meridional projection in a horizontal line.

Near this time $t_0$ and point $y_0$, parametrize $q(t_0,y)$ on the regular $Q$-contour by arclength $\alpha(y)$. The position there determines $u$ smoothly, since its magnitude and component along $\nabla Q$ are prescribed by the common history of $F$, and the other component keeps its sign. Also $A=u\cdot q_y+\ell\phi_y$, so $\phi(t_0,y)-\beta y$ is a smooth function of $\alpha$. Indeed integrate $-u\cdot dq/\ell$ along the contour. By Newton uniqueness for this same local germ of $Q$,
$$
          X(t,y)=\operatorname{Rot}_{\beta y}\widetilde X(t,\alpha(y)).
$$
Set $W=\operatorname{Rot}_{\beta y}\partial_\alpha\widetilde X$, $C=R\cdot W$, $G=W^2$, $U=-\det(B,W,R)$. These three scalars depend only on $t,\alpha$. At $t_0$ we have $G>0$. Now $Y=\beta R+\alpha' W$, so (1) of Lemma 2 gives, wherever $\alpha'\ne0$,
$$
                  \dot U=hL' F(\beta C+\alpha' G).
$$
Evaluating at $t_0$ gives $\alpha'=f(\alpha)$ for a smooth function $f$ on that contour. A nonconstant interval cannot end at $\alpha'=0$, by continuity and uniqueness for this scalar autonomous equation. Thus $\alpha'=0$ in a neighborhood of $y_0$, since $\alpha'(y_0)=0$. This proves that the family of exceptional orbits is open and closed. By Proposition 3 we are done.

## 2. Vanishing current on $S$

Equation (1) and Proposition 3 give $L'=0$ and $D=0$ everywhere on $S$. We have $B(Rs)=0$ there. If $R$ is tangent throughout, the trace and torus are rotational. For transversality the meridional speed cannot vanish, since an azimuthal orbit on a rotational trace has constant $F$. Thus A, Lemma 1 applies. For resonance use [X170, revolution §2](../X170/revolution.md) after its intrinsic argument. In either case A §6 gives the claimed preservation.

Suppose $U=Rs$ is nonzero somewhere. First take transversality. If both $L'$ and $\lambda$ are flat functions at this label then $D$ is flat in space and analyticity concludes. Otherwise let $a,b$ be their coefficients at the first joint nonzero order, of degree at least one. Divergence of (1) at one order lower gives on $S$
$$
             a|\nabla s|^2+b(B\times R)\cdot\nabla s=0 .
$$
Thus $b\ne0$. The projection onto the tangent plane satisfies
$$
      R_T=\frac{\ell-m A}{F}B+mY,\qquad m=-ha/b
$$
with $m$ constant. Some whole orbit has $U=0$ by zero flux and $BU=0$. At a regular time there $R$ is tangent and annihilates $Q$, so $\ell=m A$. Therefore $R_T=mY$ throughout the torus.

Now $[R_T,B]=0$ and $\mathcal L_{R_T}(B^\flat|_S)=0$ by closedness and $B\cdot R_T=\ell$. This says $(\mathcal L_{R_T}g_S)(B,\cdot)=0$ for the induced metric. As the ambient $R$ is Killing, for $R=R_T+\xi n$ with $n$ the surface unit normal this gives $\xi\,\mathrm{II}(B,\cdot)=0$ by tangential differentiation. On an orbit with $U\ne0$ it follows that $n$ is a constant Cartesian vector. But $R\cdot n$ would then be a nonvanishing function $r(-n_x\sin\phi+n_y\cos\phi)$ on a full azimuthal turn, impossible.

## 3. Resonance with $D=0$ throughout $S$

Still suppose $U\ne0$ somewhere, $L'=\lambda=0$ on $S$. On the patch of transversality of $R$ to $S$, extend the field on $S$ by rotation to an open three-dimensional patch. Its full first derivative agrees with that of $B$ along $S$ since $D=0$. The extension is therefore curl free and divergence free. Write $u$ for its meridional velocity and $\ell$ for its constant momentum. We have $u\ne0$ by transversality and $|u|^2+\ell^2/r^2=2(Q-p)$ by rotationality, constant on projected trajectories. Hence there is a local stream function $\psi$ with
$$
  (\psi_r,\psi_z)=r(-u_z,u_r),\qquad \Delta\psi-\psi_r/r=0,\qquad
                   |\nabla\psi|^2=r^2 H(\psi)-\ell^2 .               \tag{2}
$$
Here $u_z$ denotes the vertical component. $H$ cannot be constant on an open patch by analyticity of $Q$ and nonconstancy on $S$. Work with $H'\ne0$ and $\psi_z\ne0$, possible since $\psi_z=0$ on an open patch would force $u_r=0$ there and a magnetic line of constant radius and nonzero constant vertical velocity, by curl freeness and time analyticity.

Put $v=|u|$, $T=u/v$, $N=\nabla\psi/(rv)$ and $T_l=\kappa N$ in arclength. The meridional Newton equation reads
$$
        v^2\kappa=\tfrac12 H' r v+\ell^2 N_r/r^3.
$$
Since $v_l=\ell^2 r_l/(v r^3)$ and $(N_r)_l=-\kappa r_l$, one gets $(v N_r)_l=-H' r r_l/2$. Integrating along the level,
$$
              \psi_r=r A(\psi)-H'(\psi)r^3/4 .
$$
Differentiating the squared gradient in (2) in $r$ then gives a polynomial in $r$ at fixed $\psi$,
$$
 (r^2 H-\ell^2)(A'-H''r^2/4)
    +(A-H' r^2/4)(A-5H' r^2/4)-H=0.
$$
The fourth power forces $4HH''=5H'^2$, so $H=k/x^4$ with $x=\psi-\psi_0$, $k>0$. The second power gives $A'+6 A/x=-5\ell^2/x^2$, hence $A=-\ell^2/x+d/x^6$. The constant coefficient requires $H=A^2-\ell^2 A'=4d\ell^2/x^7+d^2/x^{12}$, a contradiction.

## 4. Resonance with $L'=0$, $\lambda\ne0$

A zero of $D$ implies $R$ parallel to $B$, and the whole orbit is azimuthal by (1). Such an orbit exists by Proposition 3. There $\nabla Q=-\ell^2 e_r/r^3$. Near the complete orbit $Q$ is thus a common meridional germ with nonzero radial derivative. Nearby magnetic lines on $S$ stay in this neighborhood since the resonant Boozer fibration is by closed circles. Their projections lie on regular levels of $Q$ that are graphs over height. At a height extremum the meridional velocity vanishes, and hence $D=0$. These orbits are also azimuthal. This gives an open band of complete parallels to which [X170, revolution §2](../X170/revolution.md) applies. This finishes Theorem I.
