# A collapsed circle for rotational total pressure

**CLAIM**, with an [exact internal check](fold_check.py) and [output](fold_check.txt). Retain the filling of [Theorem A](rotation.md) and its $R,Q,L,D$. Suppose $L=L(s)$ near the selected torus $S$ and $\ell=L|_S\ne0$. Let $B=X_t$, $Y=X_y$ as in A §4 on a transverse angular torus, $y$ of period $2\pi$. Let $F=|B|^2$, nonconstant on $S$.

**Lemma 2.** At a time when the whole phase circle projects to one meridional point, $D=0$ on that circle.

## 1. Volume

On $S$ take the constants $A,h$ such that
$$
     B\cdot Y=A,\qquad \nabla s=h B\times Y,\qquad h\ne0 .
$$
These are precisely consequences of the covariant and contravariant Boozer conditions. In fact $B/F$ has constant components and the volume Jacobian times $F$ is constant on $S$. Also $J=c(y)B-hp'Y$ by force balance and $[B,J]=0$, with prime denoting label derivative. Set
$$
 \beta=A/\ell,\quad Z=Y-\beta R,\quad \delta=\det(B,Y,R),
 \qquad P=h(L'F+p'\ell).
$$
Since $h\delta=Rs$ and $D^\flat=dL+\iota_R dB^\flat$,
$$
 \begin{split}
 D&=hL'B\times Y+cB\times R-hp'Y\times R,\\
 \dot\delta&=-D\cdot(B\times Y)
    =-P\,Y\cdot Z-(c+hL'\beta)(F R\cdot Y-\ell A).
 \end{split}                                                     \tag{1}
$$
This identity also applies away from a collapse.

## 2. Launch from a single meridional point

Place the collapse at $t=0$. There $Y=\phi_y R$ with $\ell\phi_y=A$, so $\phi_y$ is constant, of absolute value one by embeddedness. Orient and translate $y$ so that $\phi=y$ there, $\beta=1$. The meridional speed at zero is independent of $y$ and positive by immersion. In units of length and speed making the initial radius and meridional speed one, put
$$
 q=(r,z),\qquad q(0)=(1,0),\qquad
 \dot q(0)=(\cos\theta(y),\sin\theta(y)),\qquad
 b=\ell\ne0,\quad f=F(0)=1+b^2 .
$$
We can work with an arc of $y$. In the rotating frame given by the fixed initial azimuth $y$, let $X_0(t,\theta)$ be the Cartesian orbit launched at the prescribed angle from azimuth zero. The same rotational germ of $Q$ works along the initial arc. Equations (2) of A give
$$
 X(t,y)=\operatorname{Rot}_y X_0(t,\theta(y)),\qquad
 \phi=y+\psi(t,\theta),\qquad
 \dot\psi=b/r^2,\quad \ddot q=\nabla Q(q)+b^2e_r/r^3.
$$
Write
$$
 W=\operatorname{Rot}_y\partial_\theta X_0,\quad
 C=R\cdot W=r^2\psi_\theta,\quad
 G=|W|^2=|q_\theta|^2+r^2\psi_\theta^2,\quad
 U=-\det(B,W,R)=r\det(\dot q,q_\theta).
$$
Then $Y=R+\theta_y W$, $\delta=-\theta_y U$ and $\dot U(0)=1$, $W(0)=0$. Thus $c+hL'=\theta_y$ by (1). If $D\ne0$ at any point, then $\dot\delta\ne0$ there because $D$ is normal at a tangency, so $\theta_y\ne0$ on an arc. On it, division in (1) gives
$$
 \dot U-(F r^2-b^2)-P C=\theta_y(P G+F C),\qquad
 P=a+d(F-f),\quad d=hL',\quad a=P(0).                              \tag{2}
$$

## 3. Leading order and a short exact jet

The function $F(t)=f+2(Q(q(t))-Q(1,0))$ is common to all launch directions in an arc. Its Taylor coefficients are polynomials in the two components of the initial meridional velocity and thus agree on the entire direction circle. By reversal of that velocity in the meridional equation, $F$ is even. Let $f_m t^m$ be its first nonconstant term. It exists by time analyticity. Comparing the lowest homogeneous pieces along these velocities yields
$$
 Q(1+x,z)=Q(1,0)+\tfrac12 f_m(x^2+z^2)^{m/2}
                      +O\big((|x|+|z|)^{m+1}\big).
$$
Write $v=\cos\theta,w=\sin\theta$. Compare to the free Cartesian solution $(1+v t,b t,w t)$ with $Q$ constant. Its $U$ is of degree at most two, $r^2=1+2vt+(v^2+b^2)t^2$, $C=b w t^2$, $G=t^2$. The change of $X_0$ is
$$
             \frac{f_m}{2(m+1)}(v,0,w)t^{m+1}+O(t^{m+2}).
$$
The determinant defining $U$ gives a change of $\dot U$ by $(m+2)f_m t^m/2+O(t^{m+1})$, using the changes of both $B$ and $W$. Of the other terms only $F r^2$ changes at degree $m$, by $f_m$. For $m\ge4$, (2) would give $m f_m/2=0$, a contradiction.

For $m=2$, denote the coefficients of the left side and the parenthesis on the right of (2) by $L_j,H_j$, respectively. They satisfy
$$
\begin{array}{ll}
 L_2=f_2-f(v^2+b^2)-b a w,& H_2=a+b f w,\\
 L_3=-v f_2(4b^2-3)/3,& H_3=0,\\
 12L_4=f_2[(10b^4+6b^2-16)v^2+5b^4-7b^2-b(12d+a)w]
                         -4f_2^2+24f_4,\\
 12H_4=f_2[(b^3+13b)w+12d+4a].
\end{array}                                                       \tag{3}
$$
For reproduction, at step $j=1,\ldots,4$ use the already known terms of $q$ up to degree $j$, beginning with $(1+vt,wt)$. Subtract the degree $j$ coefficient of the already determined lower-degree polynomial for $Q(q)-Q(1,0)$ from $f_j/2$ (odd $f_j=0$). This prescribes the degree $j$ piece of $Q$ on $(v,w)$, fixing it uniquely by homogeneity. Then use the meridional equation at order $j-1$ to find $q$ to degree $j+1$. Integrate $\dot\psi$ and substitute. The script uses $c,s,p$ for $v,w,a$ and $z=w Z$, using the evenness of $Q$ in $z$ through these degrees (each uniquely determined polynomial is even by reflection of the initial direction). It checks the identities as polynomials with $w^2=1-v^2$.

The third order forces $b^2=3/4$. But after substitution $v^2=1-w^2$, the coefficient
$$
                 [w^3](L_4 H_2-H_4 L_2)
                    =-b f_2(1+b^2)^2(10b^2-3)/12                  \tag{4}
$$
must vanish because $L_j=\theta_y H_j$ on an arc. This is impossible. No division by $H_2$ or genericity of a parameter is used. This proves Lemma 2.

## 4. Constant momentum just on the selection

**CLAIM. Extension of Lemma 2.** It suffices that $L$ be constant and nonzero on $S$. Also a collapsed arc with varying launch angle and $D\ne0$ is impossible even without the full collapsed circle. On an arc rescale $y$ by the constant $\beta$ so $\phi=y$ there, changing $h,A$ correspondingly. In §1 one now has $dL=L_1(y)ds$ on $S$ since both forms are invariant under $B$. Thus $d$ and $a$ of (2) may depend on $y$. Equations (1)–(3) are still valid pointwise. The leading comparison for $m\ge4$ and the third-order constraint $b^2=3/4$ at $m=2$ are unchanged.

At $m=2$ use coefficients through degree six instead of (4). In (2) the function
$$
                     \dot U-(F r^2-b^2)
$$
is a linear combination of $F C,F G,G$ with coefficients allowed to depend arbitrarily on the orbit. Put these four functions in the indicated order as columns, Taylor coefficients of orders $2,4,5,6$ as rows. Divide the second column by $b$ and the third row by $v=\cos\theta$ on an arc with $v\ne0$. All entries then use only even powers of $v,b$ together with $w=\sin\theta$. Substituting $v^2=1-w^2$ and $b^2=3/4$, the coefficient of $w^5$ in the determinant is
$$
                         \frac{16807}{81920}\,f_2^3\ne0 .
$$
This contradicts dependence on a varying angle arc. The same recurrence as in §3, now through $j=6$, verifies this in [fold_check.py](fold_check.py); the [exact output](fold_check.txt) includes this coefficient. In particular $U$ is formed through degree seven before differentiating.
