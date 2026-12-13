# A high mode at a support circle of an angular torus

**CLAIM, internally checked.** There are two levels of example. The backgrounds are analytic, axisymmetric, regular toroidal shells. For each large integer $n$ there is a linearized departure of angular mode $n$ with the following properties **on the support circle**.

* In version I it satisfies the linearized differential identities through any prescribed finite order, chosen before constructing the shell. Here $g=0$, $d=o(s)$, $s\asymp |\lambda|\asymp n^{-1}$, but $|\nabla J|=O(s)$.
* In version II even the pointwise and one-leaf inequalities [(42)](../X154/flat_record.md#statement), [(R1)](rotation.md#1-inputs-and-choice-of-orbit) hold with $|\nabla J|/s\to\infty$. The variation satisfies the strain, divergence, angular and force rows there and the **specific undifferentiated Cartesian pressure reductions** [(4)–(7)](../X154/continuation.md#2-three-differentiations-of-the-pressure-equation). The **first radial derivative of (4) fails**.

Thus the rows in the second assertion by themselves have no uniform pointwise gap on those data. The positive [rotation proof](endpoint/theorem.md) uses further transverse differentiation. Neither construction is a nonlinear departure or a single filling approaching a core. The examples concern finite jets at a sequence of supports in different shells. There is no assertion of a uniformly thick neighborhood.

See [the radial test](radial.md) for an improved displacement passing even the first derivative of (4), and for the obstruction from combining it with the first derivative of (5). The latter applies to arbitrary axial dependence with finitely many axial derivatives at a support.

## 1. The radial reference and its angular extension

Write $y$ for vertical height. Use [the tuned cylinder](cylinder.md) with $k_z=n^2$, $m=nw$, $Z=(w-1)/(n\rho^2)$, $c(1)=1$. Keep the **same** displacement mode $W$ from (C1)–(C2) throughout. Change the axial field to
$$
 Z_* = Z+f,\qquad
 f=0\quad\text{or}\quad f=\epsilon(\rho-1)^2/2,
                 \qquad \epsilon=n^{-1/2},                 \tag{T1}
$$
respectively. On the radial reference define $\Psi_0(1)=0$, $\Psi_0'=-\rho Z_*$ and $\mathsf p(\Psi_0)=-Z_*^2/2$. The last prescription gives a real analytic germ near zero since $Z_*(1)\ne0$. It need only be defined for sufficiently small flux, with the interval allowed to depend on $n$.

Choose an integer $N$ as large as needed. For any desired additional jet order $h$ in the displayed pressure rows take $2N\ge h+12$. At $b_n=n^{-1/3}$ take the embedded closed meridional curve
$$
 \rho=1-b_n\sin^{2N}(t/2),\qquad y=b_n\sin t,\qquad t\in\mathbb R/(2\pi\mathbb Z).
$$
Indeed $\rho$ is strictly monotone on each open half, the heights have opposite signs, and the velocity never vanishes. Its outer support is $(1,0)$ with contact order $2N$. Solve on a collar of the curve
$$
 \Delta^*\Psi+\rho^2\mathsf p'(\Psi)=0,
 \quad \Delta^*=\partial_{\rho\rho}-\rho^{-1}\partial_\rho+\partial_{yy},
 \qquad \Psi|_{\rm curve}=0,\quad
           \partial_{\rm out}\Psi|_{\rm curve}=-Z_*(1).      \tag{T2}
$$
The analytic Cauchy–Kowalevski theorem applies in signed normal coordinates, since the coefficient of the second normal derivative is one. Uniqueness patches the analytic germs on overlaps near the curve and compactness gives a collar. Shrink it to have regular closed level curves. Rotating the collar about the axis gives tori. Take
$$
 B=(\Psi_y e_\rho+e_\phi-\Psi_\rho e_y)/\rho,\qquad
             p=\mathsf p(\Psi),\qquad K=\partial_\phi.
$$
Then $\operatorname{div}B=0$, $B\times K=\nabla\Psi$, $A=B\cdot K=1$ and
$\operatorname{curl}B=(\Delta^*\Psi)e_\phi/\rho$. Thus force balance holds, and the averaged scalar current is $J=-\mathsf p'(\Psi)/F$, with $F=|B|^2$.

On the central torus
$$
        F=(1+Z_*(1)^2)/\rho^2 .
$$
It has an isolated meridional minimum at the outer support, and stays nonconstant on nearby tori. Joint Boozer angles can be given explicitly. In a regular meridional parameter $t$ on any one leaf, write $B=\rho^{-2}\partial_\phi+\omega(t)\partial_t$ and $B^\flat|=d\phi+\chi(t)dt$, with $\omega$ nowhere zero. Put
$$
 \theta'=\frac{2\pi F/\omega}{\int_0^{2\pi} F/\omega\,dt},\qquad
 \widetilde\phi=\phi+\int_0^t(\chi-\langle\chi\rangle\theta')\,dt,
 \qquad \langle\chi\rangle=\frac1{2\pi}\int_0^{2\pi}\chi\,dt .
$$
Then $B^\flat|=d\widetilde\phi+\langle\chi\rangle d\theta$ while $B\theta/F$ and $B\widetilde\phi/F$ are constant, since $F=\rho^{-2}+\omega\chi$. The varying strength depends on the primitive angle $\theta$ only and $K=\partial_{\widetilde\phi}$.

At the support the shell primitive agrees with $\Psi_0$ through degree $2N-1$. In fact their difference solves a linear equation with Laplace principal part and analytic zero-order coefficient by divided differences in (T2). On the curve near the support the value and the normal derivative of the difference are $O(y^{2N})$, using $\rho-1=O(y^{2N})$ and a radial component $1+O(y^{4N-2})$ of the unit outer normal. Any first nonzero homogeneous Taylor term of degree less than $2N$ would therefore be harmonic with zero value and normal derivative on the tangent line, impossible. This argument applies at every longitude. The fields $B$ agree through degree $2N-2$.

Use $W$ in the whole collar, which lies in the fixed analytic annulus of the tuned mode for large $n$. Set $V=[B,W]$, $U=W-(B\cdot W)K$, $u=UH$, $H=p+F/2$. The primitive variation of the action is $W$, with $\delta B=V/(in)$, induced by $-\mathcal L_{W/(in)}$. Here $[K,W]=inW$ and $\operatorname{div}W=0$, so the infinitesimal volume and period identities hold and the orbit fit sees no modes zero or one. In version I the Lie derivatives obey all the local linearized equations on the radial reference by [the cylinder argument](cylinder.md#an-identity-with-arbitrary-pitch). The jet matching transfers any fixed finite list of these equations and derivatives to the support circle, including averages along the $K$ period. For rows of higher original order one simply increases $N$.

## 2. Current and size at the support

In both versions $Z_*,Z_*'$ at $1$ are unchanged. Thus $g=0$, $k=0$, $d\sim1/(4n^3)$, $s\asymp n^{-1}$, $\lambda\sim-i/(2n)$ by the [cylindrical calculation](cylinder.md#a-branch-through-the-small-slope-regime). At the support
$$
 J=-Z_*'/(\rho F)\sim-1/(2n),\qquad
 J_\rho=-f''+O(n^{-1}),\qquad x_\rho=1+o(1),\qquad
                          x=(1/F-1)/2.
$$
Here the derivative formula uses the reference near $1$ and then jet matching. On the central torus $|J|$ is maximal at this support, $J_1=-2\mathsf p'(0)=O(n^{-1})$ in (43), and its width in $x$ is
$$
             r=\frac{2b_n-b_n^2}{2(1+Z_*(1)^2)}\sim b_n .
$$
Consequently, with $j=|J|$ at the support, $d\le C r j$. In version II, $|\partial_x J|\sim n^{-1/2}$ with $y$ fixed and $s+j/r=O(n^{-2/3})$. Thus (42) holds for example with $t_n=n^{1/12}$ for all large $n$, and $J_1=o(|\nabla J|)$. Only the stated inequalities and the single leaf are being tested. The construction does not realize the record selection over a filled interval.

## 3. The pressure rows in version II

It suffices to compute on the changed radial reference at $\rho=1$ and use §1. Let $S_W=\mathcal L_W g_{\rm Euc}$, $D=B\cdot\nabla$, $M=\nabla B$ with derivative index second, and
$$
 C=\nabla H=-\rho^{-3}e_\rho,\quad G=\nabla D^2H=0,\quad
       P=2DC=-2\rho^{-5}e_\phi,\quad d_u=Du,\quad
 S v=M:\nabla^2 v,\quad T_v=\operatorname{tr}(M\nabla v).
$$
The letters $d_u,P$ here follow the Cartesian pressure calculation. The strain defect $S_W(B,\cdot)=f S_W(e_y,\cdot)$ vanishes through first order. In particular the Lie variation of $B^\flat$ agrees with lowering the index of $\delta B$ through that order. This gives the angular identities at the circle, including the transported value of the current from $dB^\flat$ and preservation of its zero centered part. We use no normal derivative of that last assertion. The pairing and $U$ divergence errors in (2) are contractions of the same strain defect, $\operatorname{div}V=0$ exactly, and
$$
 R_U=DU-MU-V+uK=-S_W(B,B)K/2 .
$$
Write $L=DV+MV+\nabla u$ for the force residual, unrelated to the binormal. With $\mu=m+k_z\rho^2 f$, direct differentiation of the mode gives
$$
 L=\rho^{-4}
 \begin{pmatrix}
 -(\mu^2-m^2)W_\rho-2i(\mu-m)W_\phi\\
 -(\mu^2-m^2)W_\phi+2i(\mu-m)W_\rho\\
 -(\mu^2-m^2)W_y
 \end{pmatrix}.                                                \tag{T3}
$$
The $f'$ terms have canceled. Thus $L,\nabla L$ vanish at the cylinder. At that cylinder write $a=\partial_\rho^2 L$ so the Cartesian Hessians have only the radial-radial slot. Stripping the common phase from $a$ gives
$$
                   a_\rho=-2i\epsilon(m^3-2m+n)\ne0.          \tag{T4}
$$
Equations (2)–(3) hold there. More precisely $d_u=C\cdot V$ exactly as $DH=0$ and $R_U H=0$, and $D d_u=P\cdot V-C\cdot\nabla u+C\cdot L$.

Define the residual of (4) by
$$
          e=\Delta u+2T_V=\operatorname{div}L.
$$
It vanishes, yet $\nabla e=a_\rho e_\rho$ on the cylinder. We now specify the reductions of the next rows to fix their lower terms unambiguously. Differentiate as in [X154 §2](../X154/continuation.md#2-three-differentiations-of-the-pressure-equation), leaving $u,d_u$ as scalars and making only the indicated transport and trace substitutions. Write $e_j$ for the left minus right residual of row $(j)$ so obtained. In particular, if $D T_V=-S u+E_1+T_L$ with the nominal lower row $E_1$, then
$$
 e_5=\Delta d_u-4S u-\Delta B\cdot\nabla u+2E_1
      =D e-2T_L .
$$
It is zero on the cylinder since $D$ is tangent there. For (6), the substitutions for $D d_u$ and $-C\cdot\nabla\Delta u$ give on the cylinder
$$
       0=D e_5=e_6+\Delta(C\cdot L)-C\cdot\nabla e .
$$
All other residuals here use at most first derivatives of $L,R_U$. The two corrections cancel because $C=-e_\rho$ and $\Delta L=a$. Hence $e_6=0$ all along that cylinder. Finally differentiate (6) in the form with $G\cdot\Delta U+P\cdot\Delta V+2C\cdot\nabla T_V-6S d_u$ and terms of order two on $u$ or at most one on $U,V$. The only surviving corrections are
$$
 0=D e_6=e_7+G\cdot\Delta R_U+P\cdot(\Delta L-\nabla e)
                   +2C\cdot\nabla T_L-6S(C\cdot L).
$$
Here $G=0$, $P=-2e_\phi$, $\nabla T_L=(M a)_\rho e_\rho=-a_\phi e_\rho$ and $M_{\rho\rho}=0$. This gives $e_7=0$. These cancellations concern the specific reduced rows. Adding a differentiated trace to one of them can change that conclusion by (T4).

The [exact check](checks/turning.py) computes (T3), (T4), the two cancellations and the shell signs in physical components. Its [output](checks/turning.txt) records 68 component checks. All modes may be made real by taking real or imaginary parts. The nonzero complex residual means the differentiated equation fails as an identity along the circle for either real mode.
