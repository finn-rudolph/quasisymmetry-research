# The O9.9 mode and a local extension

These are independent checks and a referee result. All derivatives without an indicated third coordinate below are planar, all fields are real smooth, and the coefficient convention is $B=B_0+\epsilon B_1+\epsilon^2 B_2$. Here $s$ denotes a planar function, unrelated to the filling label.

## Independent calculation for O9.9(1–4)

On $B_0=\mu e_z$, $p_0=-\mu^2/2$, restrict to $\mu\ne0$, $d\mu\ne0$. Let $b,\pi$ be complex amplitudes with axial frequency $k\in\mathbb R\setminus\{0\}$ and $P=\pi+\mu b_z$. From the horizontal and vertical parts of the linearized acceleration and the divergence equation,
$$ik\mu b_\perp=\nabla P,\qquad ik\pi=b_\perp\cdot\nabla\mu,\qquad ik b_z=-\operatorname{div} b_\perp.$$
Consequently $\Delta P-2\nabla\log|\mu|\cdot\nabla P=k^2P$. The first variation of $B\cdot J$ is $\mu^2\operatorname{curl}_2(b_\perp/\mu)$, so $dP\wedge d\mu=0$. Locally $P=P(\mu)$. Write $q=|\nabla\mu|^2$. Then
$$b_z=P/\mu+P' q/(k^2\mu^2),\qquad (P''-2P'/\mu)q+P'\Delta\mu=k^2P.$$
On a patch where $(\mu,q)$ are coordinates, $\alpha,\beta$ in $\Delta\mu=\alpha(\mu)q+\beta(\mu)$ are unique if they exist. A nontrivial solution has $P'\ne0$ on a subpatch, since $P'=0$ identically would force $P=0$. The coefficient equations give $P''=(2/\mu-\alpha)P'$, $k^2P=\beta P'$. This also proves uniqueness up to a complex factor there, including across zeros of $P$ by the regular ODE. Ordinary ODE uniqueness along local transverse sections propagates a proportionality through connected regular patches. For $\Delta\mu=\mu$, $P=c\mu^3+c_0$, hence $k^2=3$, $c_0=0$ for a nontrivial mode. In general the change $dw=P'\mu^{-2}d\mu$ for a real choice gives $dP/dw=\mu^2$, $\Delta w=k^2P/\mu^2$.

The vertical component of $J_1$ vanishes. The mean horizontal quadratic force is
$$\tfrac12\operatorname{Re}\big(\overline{b_z}(\nabla P/\mu-\nabla b_z)\big).$$
The second term is exact. Taking the planar curl gives
$$-\frac{|P'|^2}{2 k^2\mu^3}\{\mu,q\}.$$
This recovers both coefficients and the $3XY(X^2-Y^2)$ example. It also makes the sign for complex amplitudes unambiguous. In the mean horizontal equation the only other nongradient is $\mu\partial_z B_{2\perp}$. Its average vanishes for periodic corrections and tends to zero locally uniformly for corrections bounded in $z$ uniformly on compact planar patches. One can take curl in distributions. Distinct absolute frequencies add for finite sums by long averaging. On the regular stratum with $q=q(\mu)$ locally, the ODE also gives $\Delta\mu=G(\mu)$ where $P'\ne0$. Relabel to unit gradient. Its normals are straight and its level curvature is constant on each local leaf, giving parallel lines or concentric circles.

## Stronger local result for the lane's family

**Proposition (referee, for independent checking).** Let $\Delta s=s$, $s\ne0$ on an open planar patch. For $B_0=s e_z$, $p_0=-s^2/2$, put $q=|\nabla s|^2$, $k=\sqrt3$, and take
$$B_1=k s\nabla s\sin(kz)+(s^2+q)e_z\cos(kz),\qquad p_1=-s q\cos(kz).$$
Where $ds\wedge dq\ne0$, this first-order mode has **no smooth second-order continuation even on a box** satisfying force balance, zero divergence and $J\cdot B=0$ through order two. In particular this covers $s=e^x+e^y$ off $x=y$. No periodicity or boundedness of the correction, and no restriction on its harmonics, is needed. A nonzero real scale and phase shift give the same obstruction. This is for this first-order mode alone.

**Proof.** Work in local coordinates $(s,q,z)$. Denote the horizontal and vertical components of $B_2$ by $U,v$, and set $T=p_2+s v$. For the quadratic sources $(S,Z)=J_1\times B_1$, $Q=J_1\cdot B_1$ and $c=\cos(2kz)$, direct differentiation gives
$$
S=\tfrac12(1+c)(s^2+q)(s\nabla s-\nabla q),\qquad
Z=-\tfrac k2 s(sq-\nabla s\cdot\nabla q)\sin(2kz),\qquad
Q=\tfrac k2 s\{s,q\}\sin(2kz).
$$
The second-order equations imply
$$s U_z=\nabla T-S,\quad (p_2)_z=U\cdot\nabla s+Z,\quad v_z=-\operatorname{div}U,\quad s^2\operatorname{curl}_2(U/s)=-Q.$$
Here subscripts $z$ on functions denote differentiation. Differentiate the last equation and $T_z$ once with respect to $z$. With $D=(\nabla T-S)/s^2$ the two consequences are
$$s^2\operatorname{curl}_2D=-Q_z,\qquad T_{zz}+s^2\operatorname{div}D-Z_z=0.$$
The first determines $T$ up to $f(s,z)$, since the homogeneous equation is $ds\wedge d_{xy}T=0$. A particular solution gives
$$T=\tfrac14\big[s^2q-q^2+c(7s^2q-q^2)\big]+f(s,z).$$
Indeed, the resulting $D$ is
$$ (1+c)(-s\nabla s/2+3\nabla q/4)+c(3q\nabla s/s+3\nabla q/2)+f_s\nabla s/s^2.$$
Substitution into the second consequence, with $L=\partial_{ss}-2\partial_s/s$, $R=s\partial_s$, gives
$$
f_{zz}+Rf+qLf+\frac{s^2}4\big[(3+9c)\Delta q-(2+62c)q-2s^2(1+c)\big]=0. \tag{1}
$$
In particular $\Delta q=A(s)q+H(s)$ by choosing one $z$ with $3+9c\ne0$. Compare the two coefficients in $q$. The $q$ coefficient forces $f=f_0(s)+c f_1(s)$ modulo $a(z)s^3+b(z)$, by the kernel of $L$, with
$$Lf_0=s^2(2-3A)/4,\qquad Lf_1=s^2(62-9A)/4.$$
The constant coefficient gives, modulo $\operatorname{span}\{1,s^3\}$ (preserved by $R$),
$$Rf_0\equiv s^2(2s^2-3H)/4,\qquad (R-12)f_1\equiv s^2(2s^2-9H)/4.$$
This comparison only uses independence of $1,c$ on an open interval. Subtract three times the first equation in each pair from the second. Then $f_1-3f_0\equiv 7s^4/2$ and $-36 f_0-28s^4\equiv-s^4$. Thus $f_0\equiv-3s^4/4$ and
$$A=14/3,\qquad H=14s^2/3+a_0s+b_0/s^2.$$
Already $\Delta q=4q$ for the explicit exponential example contradicts this.

To exclude every such patch, use $\partial=\partial_x+i\partial_y$, $P=\partial s$, $T_2=\partial^2 s$, $T_3=\partial^3 s$, $J_2=|T_2|^2$ and $K=\operatorname{Re}(T_2\overline P^2)$. Then $\bar\partial P=s$, $\bar\partial T_2=P$, $\bar\partial T_3=T_2$. From $\Delta q=2q+s^2+J_2$,
$$J_2=d q+F(s),\qquad d=8/3,\qquad F=11s^2/3+a_0s+b_0/s^2.$$
Take $\partial$ and $\Delta$ of this last relation, using $\partial q=T_2\overline P+sP$ and $\Delta J_2=2J_2+q+|T_3|^2$. With $h=ds+F'$ (here $d$ is the number $8/3$), one gets
$$
T_3\overline T_2=(d-1)T_2\overline P+hP,\qquad
|T_3|^2=(2d-1+F'')q+(d-2)J_2+ds^2+sF'.
$$
Restrict to a patch with $h\ne0$, possible since this function cannot vanish on an interval. Taking the squared modulus of the first formula and using the second gives
$$2(d-1)hK=J_2 |T_3|^2-(d-1)^2 J_2 q-h^2q.$$
Thus $K$ is quadratic in $q$, with leading coefficient $d(2d-2+F'')/[2(d-1)h]$. But differentiating its definition gives
$$2\partial K=T_3\overline P^2+2sT_2\overline P+qP+2J_2P.$$
Multiply by $J_2$, substitute for $T_3\overline T_2$ and use $T_2\overline P^2+\overline T_2P^2=2K$. Compare the coefficients of $T_2\overline P$ with those from the chain rule for $K(s,q)$. The vectors $T_2\overline P$ and $P$ are real-linearly independent because $ds\wedge dq\ne0$. This yields
$$2J_2 K_q=2(d-1)K+h q+2s J_2.$$
For the leading coefficient $k_2$ this requires $4d k_2=2(d-1) k_2$, so $k_2=0$. But $2d-2+F''=32/3+6b_0/s^4$ cannot vanish on an interval. This contradiction proves the proposition.

The algebraic checks in [local.py](local.py) use the Cartesian fields, reduction by $s_{yy}=s-s_{xx}$, and separate complex jet variables. They test the identities used here. The kernel comparison and contradiction are hand arguments.
