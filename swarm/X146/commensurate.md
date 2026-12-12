# Aligned ellipsoids with commensurate periods

X146, internal proof (CLAIM). Use [sections](sections.md) and [periods](periods.md), in particular the two identities (2)–(3). The remaining parameters are
$$
 N_f=1,\qquad \delta=K'/2\bmod K',\qquad
 b_g=2\kappa K_g/K\in\mathbb Q_{>0}.
$$
The argument below uses complex periods to detect that a real family of closed lines cannot consist of algebraic lines in the elliptic coordinates. The identity of real return alone does not imply algebraicity.

## 1. Why a QS torus would give algebraic lines

Use the three independent complex coordinates $a,d,z$ from periods §1. The rational period ratios allow a product of three compact elliptic curves on which $H=k^2s^2$, the field coefficients, $F$, and all their physical derivatives are meromorphic. Indeed the profiles use half-sums and half-differences of $a,d,z$ and their constant translates, with periods $4K,2iK'$. The metric periods in each coordinate are $8\kappa K_g=4K b_g$ and $8i\kappa K_t=4iK'$. Take common multiples including the factors of two as needed. Addition formulas, or the algebraicity of homomorphisms of elliptic curves, give rational expressions on that product. No globally single-valued choice of $s$ is needed.

A necessary condition for either angular case is
$$
 \mathcal D=dF\wedge d(YF)\wedge d(Y^2F)=0
$$
on the torus, because all three functions restricted to it have a common nonzero tangent annihilator. Here $Y=B/F$. This meromorphic three-form is **not identically zero** in the ambient product, as follows.

At $\tau=0$, $YF=0$ on the whole section, and $Y$ is transverse. Thus it suffices that $Y^2F$ be generically nonzero and functionally independent of $F$ on the section. Continue towards $R=R_*$ with $\lambda(R_*)=\mu$ at the fixed reflection. Take $R_*=K_g$ for $\mu=1$, $K_g+iK_t$ for $\mu=m_g$. The zero of $l=(\lambda-\mu)/2$ is double and $n=(\mu-\nu)/2$ stays nonzero for generic $S$. The limiting $A_*(S)$ is not identically zero. In fact $x+y=4\kappa(R_*-R_0)$ is real modulo $2iK'$. Thus varying $y$ on the real axis to a pole of $q$ leaves $p$ finite. For generic $S$, as $R\to R_*$,
$$
 F=\frac{A^2}{ln},\qquad
 \frac{Y^2 F}{F^2}\ \longrightarrow\
 -\frac{l_{\zeta\zeta}\,n}{A_*(S)^4}.
$$
To verify the second formula, $Y^2F$ is the second $\zeta$ derivative of $F$ along the field line divided by $A^2$ at reflection, as $F$ has zero first derivative there. The term from $D_{\zeta\zeta}/D$ gives the displayed limit. All other terms after division by $F^2$ vanish, since the spatial logarithmic derivatives of $D$ have at most simple poles and $P$ stays nonzero generically. Also $l_{\zeta\zeta}\ne0$ is constant on the section. To see the limit is nonconstant, observe that $n$ has a double zero in complex $S$ at $\nu=\mu$ (the shifted $\lambda$ representation or the Jacobi quartic), impossible for a multiple of a fourth power. Since $F$ has a double pole transverse to that divisor, $dF\wedge d(Y^2F/F^2)$ is nonzero generically by its leading coefficient. This proves the assertion about $\mathcal D$.

The case of $s$ constant on the candidate torus was excluded in sections §3. Indeed alignment already excludes $C\ne0$, while the $C=0$ test at a real section only needs constancy of $F$ on the section circle, independent of the choice of label. Now suppose $s$ varies. Its $H$ image contains an interval in $(\alpha,\beta)$. Except at finitely many $H$ the common locus of $\mathcal D=0$ and the specified $H$ has dimension at most one because the divisor has finitely many components. Work first away from poles and indeterminacy, then take closure. Each analytic magnetic line germ in it thus lies on an algebraic curve, and is Zariski dense on its irreducible component. The coordinate $z$ is nonconstant by $B^\zeta>0$.

Pass to the compact normalization, taking a finite cover if necessary. For $j=a,d,z$ we have maps to the compact curves
$$
 C_j(H):\quad y_j^2=H-Q(j)
$$
over the corresponding elliptic coordinate. Use the signs from (2), so $\omega_j=dj/y_j$. These signs are available from $s_d,s_a,b/s_x$ by taking the square root for $s$ locally, or by continuation on a finite cover. At turns the forms extend as explained in periods §1. The relations (2)–(3) on the line germ thus hold as meromorphic differential identities on the compact curve. In particular no coordinate can be constant, since $\omega_z$ is nonzero and the three weights are distinct on the original real line. The $z$ projection is onto $C_z(H)$, as the latter is connected (simple branch points).

## 2. The metric poles have incompatible values of $Q$

The poles of each metric function are double with no simple term. Those of $\lambda$ in $a$ have imaginary parts in $4K'\mathbb Z$, and those of $\nu$ in $d$ in $2K'+4K'\mathbb Z$. Thus their $Q$ values lie in $[\alpha,\beta]$. Here $\nu(S)=\lambda(S+iK_t)$. In contrast, the poles of $\mu$ in $z$ are
$$
 z_0=2K+4\kappa(2j+1)K_g+iK'\pmod{2iK'}
$$
with actual imaginary spacing $4iK'$ (the phase may translate the row by $2iK'$). On this line $Q$ is nonpositive or infinite because $w=K+z/2+iK'/2$ is real modulo $iK'$, and the logarithmic derivative of $\mathrm{sn}$ is real up to sign there. The only finite critical value on the row is zero.

Suppose some such pole has $q_0=Q(z_0)\ne0$. If finite, the residue of $\mu\,dz/y_z$ there is a nonzero constant times $(H-q_0)^{-3/2}$, by differentiating $1/y_z$ since $Q'(z_0)\ne0$. If infinite, $Q$ has a double pole and the residue is a nonzero constant independent of $H$. Pullback multiplies residues by positive integer ramification indices. Meanwhile the only possible nonzero residues from the other two summands of (3) are constant multiples of $(H-q_j)^{-3/2}$ with $q_j\in[\alpha,\beta]$, after excluding finitely many collisions in $H$. To rule out cancellation for a continuum of $H$, note there are only countably many choices of points over metric poles, signs and integer indices, so one identity would hold analytically for an interval. Continue to $q_0$ in the finite case or to infinity in the infinite case to contradict it. This leaves only $Q(z_0)=0$ at every $\mu$ pole, equivalently $b_g$ an odd integer.

## 3. The double zero case

Take a $\mu$ pole $z_0$ and $z_1=z_0+2iK'$. Both are double zeros of $Q$, but $\mu$ is regular at $z_1$ since its imaginary period is $4iK'$ with one pole row per period. Both points remain distinct on the common cover.

For clarity, a period consequence of (3) holds for *any* cycle on $C_z(H)$ avoiding poles. Some positive integer times its $\mu\,\omega_z$ period is the negative sum of a $\lambda\,\omega_a$ period and a $\nu\,\omega_d$ period on their respective punctured curves. In fact represent a loop away from the finite branch locus and images of all poles on the common source, perturbing in the punctured base. Lift a multiple to a closed loop by finiteness of the covering, then project to the other curves. This applies in particular to the loop used below.

These identities can be tested by continuation in $H$, with no regular dependence of the common source assumed. Outside finitely many critical values and collisions with marked poles, the three double covers vary by moving simple branch points on fixed elliptic bases. Paths avoiding this finite set transport punctured homology classes, by moving small disks with the branch points and lifting. Their periods continue holomorphically by integration along locally transported loops (one may keep their projections away from branch points locally). Choose any cycle defined for small positive $H$ and transport it to a subinterval of the real candidate interval via a fixed path. The possible integer multiples and other two homology classes are countable. Thus one period identity must hold on an interval by analyticity, and it continues back to small positive $H$ along the chosen path. All classes there are fixed under continuous transport.

As $H\downarrow0$ every transported period for $\lambda\,\omega_a,\nu\,\omega_d$ is $O(1+|\log H|)$. The only degenerations are pairs of branch points near double zeros of $Q$, where the metric factors in question are regular. In local coordinate $\xi$ with $Q=\xi^2$ the forms are bounded analytic numerators times $d\xi/\sqrt{H-\xi^2}$. To see the bound for all cycles, surround these zeros by disjoint disks. Outside the disks take fixed paths avoiding the fixed poles, with bounded integrals. Inside each disk the two-sheeted cover branched at $\pm\sqrt H$ is an annulus. Its winding generator has a bounded integral along a lift of the disk boundary. To join boundary components use a path to one branch point and back on the other sheet, along a radius from fixed positive $\xi$ to $\sqrt H$. Its cost is at most logarithmic. Such paths and the exterior paths suffice by cutting a fixed representative at the boundaries and continuously transporting these pieces.

In $C_z(H)$ take a path between one branch point near $z_0$ and one near $z_1$, returning on the other sheet. Use fixed exterior paths avoiding all other marked points, and positive radii in the respective local coordinates. The second end contributes at most logarithmically. The first end has a nonzero term of order $H^{-1}$, since
$$
 \mu\,dz=(c_{-2}\xi^{-2}+O(1))\,d\xi,\qquad c_{-2}\ne0,\qquad
 \int\frac{d\xi}{\xi^2\sqrt{H-\xi^2}}
 =-\frac{\sqrt{H-\xi^2}}{H\xi}.
$$
There is no simple term by invariance of residue. At the branch endpoint the primitive is zero and at the fixed endpoint its $H^{-1}$ coefficient is nonzero. The return doubles the difference. This contradicts the continued period identity. It completes the exclusion even for the commensurate aligned fields, for any regular filling in the chart.
