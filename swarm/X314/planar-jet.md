# A second normal derivative test for planar families

**CLAIM for review.** Work in [X169 linked](../X169/linked.md) in the real analytic filling, with individual planar trajectories in the volume. On one transverse angular QS torus suppose the magnetic lines are congruent in flow time after alignment by the angular phase. Use the normalization in [X169 pivot §1](../X169/pivot.md) and its hypotheses, in particular the given joint Boozer spacing. I give a test for a branch of the first variations that is traced in both directions. The rank-one case in §3 below is a consequence.

## 1. Notation

Write $s$ for the periodic section parameter of the selected torus, $y$ for a constant multiple of the supplied label minus its value there, and $\theta$ for polar angle in individual orbit planes. Following X169 write $q=r e$, $T=Je$, $J$ the positive quarter turn, and $X=C+r e$ in a moving rigid frame. Use primes for $\theta$ derivatives. In the collar extend the frame without spin in $y$, and extend the pivot $C$ with $C_y=w n$ perpendicular to the orbit plane. Define $n_s=-\beta,\ n_y=-\delta,\ C_s=u+\gamma n$ with $u$ planar in the frame and spin $k$ in $s$. Thus
$$
     e_s=k T+(\beta\cdot e)n,\qquad e_y=(\delta\cdot e)n .
$$
On the torus, $k=1,u=0,\gamma=g$, $r=r(\theta)>0$ nonconstant and $D=r^2\dot\theta=D_0>0$ with dot denoting physical time in this formula only. On the torus put
$$
\begin{gathered}
   h=g+\beta\cdot q,\qquad G=w+\delta\cdot q,\qquad
   [L,M]=J(L_0 M_{\rm lin}-M_0 L_{\rm lin}),\qquad b=[h,G],\\
   V=(e-(r'/r)T)/r,\quad V'=\mu T,\quad p_*^2=r^4/(r^2+r'^2),\\
   Z=r/r',\quad W=1+Z^2,\quad v=r_y,\quad
   \Phi=v/r',\quad \Lambda=D_y/D_0,\quad d=\pi_y/D_0^2 .
\end{gathered}
$$
The bracket here applies to affine functions of the two plane coordinates, with subscripts for constant and linear parts. Write $\pi$ for pressure. By pivot (1)–(2),
$$
 Z=h\Phi+G,\qquad
 \Phi'=-W(\Lambda+d p_*^2),\qquad \Lambda=\lambda+b\cdot V .       \tag{1}
$$
One may add any function of $s$ to $\Phi$ and subtract that function times $h$ from $G$. In fact changing the $y$ lift by $a(s)\partial_s$ adds $a h$ to $G$. Restoring spin zero in the $y$ direction subtracts $a r'$ from $v$, and $D_y$ is unchanged since $D$ is constant on the torus. All linear parts of $h,G$ together form an invertible matrix. Every nontrivial linear combination has at least two distinct zeros along the real orbit, by [linked §1](../X169/linked.md). Each zero of $h$ has $r'\ne0$. All these properties hold after the gauge change.

## 2. Comparing two passes of the same family

Suppose on two local $s$ arcs the data $(h,G,\Phi,\Lambda)$ are the same functions of a common parameter $t=t(s)$, with distinct $t_s$ at the chosen pair of points. Write a subscript $t$ for parameter derivatives. Subtract the equations at these two points and divide by the difference in $t_s$, denoting this operation by $\Delta$. The following system must be solvable for an affine $G_2$, a scalar $c$ and functions $\Psi,L$ of $\theta$,
$$
\begin{split}
 h\Psi+G_2&= G\Phi_t-G_t\Phi+c Z,\\
 \Psi'&=-W L,\\
 L'&=\mu \big([h,G_2]-[G,G_t]+b\Phi_t-b_t\Phi\big)\cdot T .       \tag{2}
\end{split}
$$
In particular $\Psi$ is regular wherever $r'\ne0$, and $L$ is regular everywhere.

Here is a derivation including the transverse gauge terms. The frame commutations give
$$
 \gamma_y=w_s,\qquad u_y=\gamma\delta-w\beta,\qquad
 \beta_y=\delta_s+kJ\delta .
$$
Also $k_y$ depends only on $\beta,\delta$, by commuting derivatives on $e$. Thus $\Delta u_{yy}=w_t\delta+g\Delta\delta_y-\Delta w_y\,\beta-w\delta_t$ at the trace. Write
$$
 G_2=\Delta w_y+\Delta\delta_y\cdot q,\qquad
 \Psi=\Delta r_{yy}/r',\qquad L=\Delta D_{yy}/D_0 .
$$
The volume determinant with field and two section variations is, up to sign,
$$
 \frac D r\left((\gamma+r\beta\cdot e) r_y
    -(w+r\delta\cdot e)(r_s+u\cdot e-(r'/r)(k r+u\cdot T))\right).
$$
It is independent of $\theta$ by divergence. Differentiate in $y$ and take $\Delta$. Inside parentheses the surviving terms are $G_t v+h\Delta r_{yy}+G_2 r'-G v_t$. This gives the first equation in (2), allowing the scalar $c$ for the volume derivative.

Write $U,A$ for radial and angular acceleration, $H=\pi+D^2(r^2+r'^2)/(2r^4)$ for total pressure. Then $A=DD'/r^3$ and
$$
 H_y=U r_y,\quad H_s=U(r_s+u\cdot e)+A(k r+u\cdot T),\quad
 H'=U r'+A r.
$$
Here $A=0$, $U=-D_0^2\mu/r^2$ on the torus. The quantities $U_y,A_y$ there are determined by $(v,\Lambda)$ and their angular derivatives by the acceleration formula [X169 tilt (1)](../X169/tilt.md). In $H_{yy}=U r_{yy}+U_y r_y$ use the kinetic expression on the left and take $\Delta$. All quadratic first variations cancel and $\Delta\pi_{yy}=0$ since $y$ is a common level label. This gives
$r''\Delta r_{yy}-r'(\Delta r_{yy})'=(r^2+r'^2)L$, proving the second line.

Finally take $\Delta$ in $H_{yys}$ as computed from $H_{yy}$ and from $H_s$. After cancelling $U\Delta r_{syy}$ and using $\Delta k_y=0$ one gets
$$
 r \Delta A_{yy}=(U_y)_t v-U_y v_t - U\Delta u_{yy}\cdot e .
$$
The left side is $D_0^2 L'/r^2$. Comparing $H_y'$ with $(H')_y$ gives $U_y=U'\Phi-D_0^2\Lambda'/(r^2 r')$. Substitution and $\Lambda'=\mu b\cdot T$ give (2).

## 3. Exclusion of rank one

Suppose the real span of $(\lambda,b,d)$ over the entire selected torus has dimension one. Then the trace has a rotation symmetry and so does the field, preserving the selected torus. More locally the argument below excludes a nonproportional family of rank one that retraces its branch as in §2.

Suppose otherwise. We can use [X169 tilt](../X169/tilt.md), [pivot](../X169/pivot.md), [algebraic](../X169/algebraic.md), [ellipse](../X169/ellipse.md) to assume the affine functions $h$ vary projectively, that $g$ is nonzero somewhere, and that no plane polynomial of degree at most two vanishes on the profile unless identically zero. Indeed an irreducible real conic with a regular closed oval must be an ellipse. Thus $b$ is nonzero somewhere by independence of the linear parts of $h,G$.

Write $(\lambda,b,d)=a(s)(\lambda_0,b_0,d_0)$. Here $a$ never vanishes since (1) forces $\Phi$ to have poles at stationary radii. By (1) and the gauge choice $\Phi=a\Phi_0$ for a fixed function. Subtracting $Z=a h\Phi_0+G$ at two distinct projective classes gives $\Phi_0=K/H_*$ with independent affine functions $K,H_*$. In all equal representations, the differences $(\Delta(ah),\Delta G)$ are constant multiples of $(H_*,-K)$ by the degree-two property and coprimality. Thus, for affine $P,Q$ and a smooth nonconstant real periodic $t$,
$$
      a h=P+t H_*,\qquad G=Q-t K .
$$
By the bracket formula $[P+t H_*,Q-t K]=a^2 b_0$. In the two-dimensional quotient of affine functions by the line spanned by $J b_0\cdot q$, the two affine polynomials in $t$ on the left are proportional at each $t$. To see this, $\det(b_0,[L,M])=0$ means $L_0 b_0\cdot M_{\rm lin}=M_0 b_0\cdot L_{\rm lin}$. If the first quotient vector has two independent coefficients, the second is a fixed scalar multiple of it by comparison of coefficients. Then $Q=lP+c_1 J b_0\cdot q,\ -K=l H_*+c_2 J b_0\cdot q$. It follows that
$$
             Z H_*=(c_1 H_*-c_2 P)(J b_0\cdot q).
$$
Since $Z$ never vanishes, $H_*$ must vanish at both points where $J b_0\cdot q=0$. Hence $H_*$ is a multiple of that function, making $Z$ affine and contradicting its poles.

The first quotient vector is not identically zero since $P,H_*$ are independent. In the remaining case $P,Q,H_*,K$ therefore belong to one two-dimensional space spanned by $H_*,K$. Translating the parameter, with real constants $A,B,C$, gives
$$
 \begin{split}
       Z H_*&=A K^2+B K H_*+C H_*^2,\\
       h&=(A K+t H_*)/a,\qquad G=(B-t)K+C H_* ,\\
       \chi(t)&=t^2-Bt+AC,\qquad
       a^2 b_0=\chi(t)[K,H_*].
 \end{split}                                                       \tag{3}
$$
In particular $A\ne0$, $[K,H_*]\ne0$. Every nonzero combination of $K,H_*$ has at least two distinct zeros along the profile, since $h,G$ span that space. They have no common zero there. Therefore
$$
                          4AC-B^2>0 .                             \tag{4}
$$
Indeed any real linear factor on the right of the first line of (3) has a zero where $H_*\ne0$, impossible for $Z$. Since $\chi$ varies on the range of $t$, $a$ is nonconstant and $d=0$.

At any regular interior value attained on ascending and descending branches the data in (3) retrace with common $a$ by its fixed sign. Such values exist by smoothness and periodicity. Apply (2), writing $\gamma=a_t/a=(2t-B)/(2\chi)$. Absorb $cZ$ into the left by subtracting $c(\Phi,G,\Lambda)$ from $(\Psi,G_2,L)$, valid because $d=0$. The first equation then has a solution
$$
 \Psi=\alpha K/H_*,\qquad G_2=(a\gamma C-t\alpha/a)K,\qquad
 \alpha=a^2(1+\gamma(B-t))/A .
$$
This solution is unique up to adding a constant to $\Psi$ and subtracting the corresponding multiple of $h$ from $G_2$. In fact the affine difference of two $G_2$ must vanish at both distinct zeros of $h$, where $\Psi$ is regular. Now $b\Phi_t-b_t\Phi=0$, and the second equation makes $L=\alpha(\lambda_0+b_0\cdot V)$. Comparing the last equation gives
$$
    \alpha b_0=\big(-t\gamma C+t^2\alpha/a^2-C\big)[K,H_*],
$$
since $\mu$ is nonzero on an arc and the $T$ vectors span. Substitute (3) and clear the nonzero factors to get
$$
     (AC-tB)(1+\gamma(B-t))+AC(1+t\gamma)
       = (4AC-B^2)/2=0 ,
$$
contradicting (4). This finishes the rank-one exclusion. The field symmetry follows from [X169 unique](../X169/unique.md).
