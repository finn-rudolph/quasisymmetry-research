# X157 initial tests

**CLAIM, internally checked.** Each calculation is local. The first is a nonlinear necessary equation. The second probes only infinitesimal variations at the two [S6 controls](../../../rounds/R22/strategy/strategy.tex#L972).

## A first period condition

Use the disk notation of [S6](../../../rounds/R22/strategy/strategy.tex#L926) with $s=\sigma_d$, $u=k'/k$, $C=c(0)$, $P=p_H(0)$ and
$$
 H_2=(h x^2+b y^2)/2,\qquad
 H_3=(a x^3+3d x^2y+3e xy^2+j y^3)/6.
$$
The minimum or maximum on the kernel gives $j=0$ for $b=0$ and $a=0$ for $h=0$. Use the moving frame $(N_f,L,T)$, and write $X_i$ for the homogeneous position terms. Put $D=\partial_l-b y\partial_x+h x\partial_y$ and let $D_f$ include Frenet differentiation on vectors. Then
$$
 X_1=(x/k,k(sx+y),0),\qquad W_1=D_f X_1,\qquad
 W_2=D_f X_2+(-H_{3,y}\partial_x+H_{3,x}\partial_y)X_1+P H_2 T.
$$
Here $q_2=P H_2$ follows from $C=-P-a_H(0)$ with $a(H)$ denoting S6's pairing profile. The radial pairing, norm and determinant give the components of $X_2$,
$$
 T_2=-W_1\cdot X_1/2,\quad
 N_2=(D T_2+P H_2+(|W_1|^2-3x^2)/2)/k,\quad
 \partial_y L_2=k[-x-k(\partial_x-s\partial_y)N_2].
$$
Write $L_2(x,0)=k f x^2$. The degree-one disk curl on the right is $(2P-3C)x$, since $c_1=2P x$ and $F=(1+x)^2$. Subtract it from the degree-one curl of the pairings to form $R_x x+R_y y$. [pilot.py](pilot.py) gives both rows [in full](pilot.txt), using the Riccati equation to substitute for torsion. The $f$ terms are $2k^2(f'+2bsf)$ and $-2bk^2f$.

For $b=0$ the second row simplifies to
$$
 4E'=k^2(2 e s-d),\qquad E=u^2+(\tau-C/2)^2+k^2/4.
$$
Hence $d\int k^2=2e\int k^2s$ around the core. A constant shear of $y$ can set $\int k^2 s=0$, giving $d=0$. If $e=0$, $E$ is constant. In addition, the integral of $R_x|_{f=f'=0}/k^2$ vanishes. For $b\ne0$ the second row instead solves algebraically for $f$.

Both controls have $k=C=1$, $P=-1$, $s=f=0$. With $r=R-1$ in physical coordinates the strength gives $x=-r+(1+h^2/2)r^2+b^2z^2/2+O_3$, and the area coordinate with $y(x,0)=0$ gives $y=z(1-(1+h^2)x)+O_3$. For the radial control $\Psi_r=r^2/2+r^3/2+O_4$, hence $H_3=-2x^3$. For the vertical control $\Psi_v=z^2/2+rz^2+O_4$, hence $H_3=0$. Reflection in $z$ makes the binormal displacement zero at $y=0$. The gauge shift of longitude leaves this unchanged. Both rows vanish in each case.

## Infinitesimal axial rigidity at the two controls

Consider a smooth variation of a rank-one filling with smoothly varying action through either control. The variation $V=\delta K$ has zero divergence. Since $[K,B]=0$, the tensor $(\mathcal L_K g)(B,\cdot)=\mathcal L_K B^\flat$ is flat on each moving axis by the slow-phase result. Differentiating gives $(\mathcal L_V g)(B,\cdot)$ flat on the original circle, because $K$ there comes from a rotation on the whole reference tube. In fact its first three transverse degrees and the constant term suffice below.

Take an azimuthal Fourier mode with $l=i n$, $n\ne0$, and write $V=e^{i n\phi}(A\partial_R+C\partial_z+D\partial_\phi)$. Here $x=R-1$ and $l$ is a frequency. Set $v=R\Psi_z$, $w=-R\Psi_R$, so $R^2 B=(v,w,1)$ in this coordinate frame. Define $E_1=l A+R^2 D_x$, $E_2=l C+R^2 D_z$, $M=A_z+C_x$. The four rows are
$$
 \begin{aligned}
 0&=v E_1+w E_2+2R A+2lR^2 D,\\
 0&=R(A_x+C_z+lD)+A,\\
 0&=E_1+2v A_x+w M,\\
 0&=E_2+v M+2w C_z .
 \end{aligned}
$$
At homogeneous degree $m$ the first fixes $A_m$, since $v,w$ vanish at the center. The second in degree $m-1$ leaves $c_m x^m$ free in $C_m$. The last pair fix $D_{m+1}$ by radial integration subject to $m$ curl constraints. Initialize with $D_0$ and $C_0$. Through $m=3$ the six constraints have five columns $(D_0,C_0,c_1,c_2,c_3)$. [deform.py](deform.py) checks the Grad–Shafranov equation, retains $\Psi$ through degree four, and computes the [exact rows and maximal minors](deform.txt). Their gcd over $\mathbb Q[l]$, up to a unit, is

| Control | Gcd |
|---|---|
| $\Psi_r$, kernel $L$ | $l^4(l^2+1)^2$ |
| $\Psi_v$, transverse kernel | $l^3(l^2+1)^2$ |

At $l=\pm i$ each matrix has rank three. The kernel basis $(1,0,0,0,0),(0,1,1,0,0)$ consists of the modes of horizontal translations and rotations about horizontal axes. Rigidly moving the rotation generator realizes precisely these variations, via the bracket with $\partial_\phi$. After subtracting them, the variation of $K$ on the axis is axisymmetric. Differentiating the closed orbit equation $\gamma'=K(\gamma)$ using the action time shows that in the rotating coordinate frame the variation of $\gamma$ has constant derivative, zero by periodicity. The residual changes only radius, height and initial phase to first order.

This test permits no noncircular first variation at either seed. It leaves finite departures, arbitrary background profiles and the whole nonlinear moving-axis problem open.

## Reproduction

From the repository root, on the assigned cores, run
~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/brief/pilot.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/brief/deform.py
~~~
