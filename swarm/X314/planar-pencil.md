# The pencil case for two independent first variations

**CLAIM for review.** Continuation of [planar-rank.md](planar-rank.md). Here $m=1$ in its polynomial identity (2). Retain that notation. A pencil means the linear forms vanishing at a common projective point $O$, possibly at infinity. Denote evaluation at a fixed homogeneous representative of $O$ by a subscript $*$.

## 1. Two real simple roots

At a real stationary radius, $Z$ has a pole of order equal to the order of the zero of $r'$. Each $\phi_i$ has at most that order by the physical first variation formula. Divide (2) of planar-rank by $Z$ and evaluate there. Thus the binary linear form $A$ at that point is nonzero and divides the real binary quadratic $P$. Both roots are real.

A double root is impossible. Otherwise in a suitable parameter chart
$$
      Z=(H_1+tH_2)(\phi_1+t\phi_2)+Q_0+tQ_1+t^2 Q_2 .
$$
Here $H_1,H_2$ are independent affine functions. At both the maximum and the minimum of $r$, $H_2=0,H_1\ne0$ by division as above. But
$$
    \phi_2=-Q_2/H_2,\qquad
    \phi_1=H_1 Q_2/H_2^2-Q_1/H_2 .
$$
If $Q_2$ is nonzero at either point, $Z=H_1\phi_1+Q_0$ has even pole order there, impossible at an extremum. Thus $Q_2$ vanishes at both points and is proportional to $H_2$, a contradiction.

With the two roots at zero and infinity, write the identity in the form
$$
 \begin{split}
 \phi_i&=K_i/H_i,\qquad
 Z=H_2\phi_1+H_1\phi_2+Q,\\
 L&=H_1+tH_2,\qquad G=Q-K_1/t-t K_2 ,\\
 h&=L/a,\qquad \Phi=(a/t)(\phi_1+t\phi_2),\\
 (\lambda,b,d)&=(a/t)(E_1+t E_2).                              \tag{1}
 \end{split}
$$
This follows by coefficient comparison and generic injectivity in planar-rank §1, with a new scale $a$. Neither $K_i$ is proportional to $H_i$. The center $O$ of the pencil $H_1,H_2$ cannot be the polar origin. Otherwise $g=0$ on an interval with varying direction of $\beta$, excluded by [X169 pivot §2](../X169/pivot.md) whose argument for varying direction uses just such an interval. Therefore $D=[H_1,H_2]\ne0$.

For generic physical directions
$$
      a^2(b_1+t b_2)=t[L,G],\qquad d=(a/t)(d_1+t d_2).            \tag{2}
$$
In particular $a^2$ is rational in $t$, since $b$ is generically nonzero by $g\ne0$. At least one projective direction is omitted by the physical data. At a maximum of $r$ the map taking the leading pole coefficient of a combination of $\phi_i$ is a nonzero linear functional with no zero among physical directions. Thus the direction is a smooth nonconstant map of the section circle into a real interval. At regular interior values taken on ascending and descending branches the data (1) retrace. The sign of $a/t$ is fixed there by the same pole coefficient of $\Phi$, which varies continuously without passing through zero. We may use [planar-jet (2)](planar-jet.md) on an open range of such values, avoiding zero, infinity and any finite exceptional set. All rational identities obtained there hold identically.

Write
$$
        F(t)=G_*=Q_*-K_{1*}/t-tK_{2*} .                            \tag{3}
$$
Here $G_*$ means evaluation of $G$ at $O$ as specified above. The next steps constrain the three coefficients of this Laurent polynomial.

## 2. A center off the complex profile

First let $O$ be off the projective curve. The variation in (1) has the following necessary condition,
$$
               F F''+2(a'/a) F F'-2(F')^2=0 ,                       \tag{4}
$$
with primes in (4) denoting parameter derivatives only.

To see this, on $L=0$ the two differentiations of $Z=h\Phi+G$ in $t$ give, with $\gamma=a_t/a$,
$$
      \Phi=-aG_t/H_2,\qquad
      \Phi_t=-a(G_{tt}+2\gamma G_t)/(2H_2).
$$
Here we use the first identity (1) on the complex curve. In the first line of planar-jet (2), after evaluation on $L=0$, the equation therefore requires
$$
          (G_2-cG)H_2
            =a\big(G_t^2-G(G_{tt}+2\gamma G_t)/2\big) .           \tag{5}
$$
There is a regularity issue because $\Psi$ in that equation was first defined on the real circle. Its first equation expresses it as a rational function on the complex profile; the last two equations continue there too. Indeed in angular differentials the last right hand side is the vector in parentheses paired with $dV$, and $L$ in that equation is obtained as $-d\Psi/(W\,d\theta)$. All right hand data other than these two unknown functions have poles in a **fixed finite** set: $\Phi,\Phi_t$ are in the span of the two $\phi_i$ and constants. Consequently both unknowns are regular away from a fixed finite set. A derivative with no pole cannot come from a pole. A generic line of this pencil misses that set and meets the curve in at least three distinct finite smooth points. For example in coordinates projecting from $O$, an irreducible equation of degree $n$ restricts on the lines to a degree $n$ polynomial separable over the parameter field, since the center is off the curve. Thus the quadratic identity (5) holds on the whole projective line. Evaluating at $O$ gives (4).

If $F$ is nonconstant, (4) yields
$$
                   a^2=c_0 F^2/F_t,\qquad c_0\ne0 .                \tag{6}
$$
We will also need constraints when $O$ lies on the complex curve.

## 3. Centers on the complex profile

All arguments about branches here can use a local parameter after a finite power substitution. For instance project generically, take a simple root away from the finite discriminant set, and remove its finite local monodromy by a power substitution. Polynomial growth of roots gives meromorphic extension, and the continuous branches give the stated local orders.

Suppose first $O$ is finite, hence a real point of nonzero squared distance from the origin. On a complex branch at $O$ let $m>0$ be the minimum vanishing order of the displacement coordinates. If $Z$ is finite there, (3) of planar-rank makes $\Phi$ regular. Indeed $V\,d\theta=-J\,dq/r^2$ and $Z^2$ are regular. Then $Z=h\Phi+G$ implies $F(t)$ is constant. If $Z$ has pole order $l>0$, angular displacement has order $m$ and change of $\log r$ has order $m+l$. The pole order of $\Phi$ is at least $l+m$. Equation (3) of planar-rank bounds the order of its differential below by $m-1-2l$, whence $l\ge2m$. In orthogonal coordinates along the radius through $O$ and its perpendicular, the perpendicular displacement has order $m$ and the radial component has order exactly $2m$ by the expansion of squared radius. Consequently each $H_i$ vanishes to order $m$ or $2m$, with at most one having order $2m$. But $Z=H_2 K_1/H_1+H_1 K_2/H_2+Q$ now has pole order at most $m$, impossible.

For $O$ at infinity choose axes with $O$ the $y$ direction; here $x,y$ denote the plane coordinates. Thus $H_i$ are affine in $x$ and $F$ is the $y$ coefficient of $G$. On a branch through $O$, $y$ tends to infinity and $x/y$ to zero. Then $Z$ tends to zero, $d\theta$ is regular and $V\,d\theta=-J\,dq/r^2$ is regular. Hence by (3) of planar-rank, all physical $\Phi$ are regular if $d=0$, giving $F=0$ since $h=o(y)$. If $d\ne0$, all **differences** of physical $\Phi$ are regular. Evaluating $(Z-G)/h$ shows
$$
                a F = c_1 (l_1+t l_2)
$$
with constants $l_i,c_1$. For finite limit $x_0$ of $x$ take $l_i=H_i(x_0)$ and compare coefficients after dividing by $y$. For $x$ tending to infinity take the slopes $l_i$ and first multiply by $x/y$. Only generic $t$ are needed. By (2) with $d\ne0$, $a=d t/(d_1+t d_2)$ is either constant or proportional to $t$. Indeed a nonzero finite pole of $a$ would give an uncancelled pole in $a^2(b_1+t b_2)$ even if the vector vanishes to first order there. Thus if $F$ varies, after interchanging indices we have $a$ constant, $K_{1*}=0$ and $d_1=0$.

## 4. Constant offset and one vanishing coefficient

If $F$ is constant, both $K_i$ belong to the pencil. Then $[H_i,K_i]$ are nonzero multiples of $D$. Comparing the extreme coefficients in (2) gives $b_1,b_2$ parallel to $D$, allowing one to be zero. In fact the limits of the projective vector on the right at zero and infinity are both $[D]$. Thus $[L,G]$ is parallel to $D$. For generic $t$ the form $L$ has nonzero constant term. For fixed such $L$, the map $M\mapsto[L,M]$ has kernel precisely the span of $L$, hence $G$ is in the pencil. Therefore $F=0$.

Now $h,G$ span the pencil. Every member has at least two real zeros on the profile and no two independent members vanish together there. But
$$
             H_1 H_2 Z=H_2^2 K_1+H_1^2 K_2+H_1 H_2 Q
$$
has on the right a homogeneous cubic in the pencil coordinates. It has a real linear factor, neither $H_1$ nor $H_2$ since $K_i$ is independent of $H_i$. This would give a real zero of $Z$, impossible.

Suppose next that $F$ is nonconstant and $K_{1*}=0$, exchanging indices if necessary. Then $[H_1,K_1]$ is a nonzero multiple of $D$. For an off-curve center (6) makes $a^2$ a constant times the square of the nonconstant affine $F$. For an on-curve center we have only the case at infinity in §3, with $a$ constant after the same choice of indices. In both cases $a^2$ is finite at zero, and (2) implies $a^2(0)\ne0$, $b_1$ a nonzero multiple of $D$ and $d_1=0$.

If the center is finite it is outside the closed real disk bounded by the profile. Indeed it is off the complex curve and at the finite nonzero root $t_0$ of $F$, $a^2$ vanishes. Hence $G(t_0)$ belongs to the pencil and $[L(t_0),G(t_0)]=0$, so $G(t_0)$ is proportional to $L(t_0)$. At every real intersection of that line with the profile (1) would make $Z=0$, since neither $H_i$ vanishes there. Thus that line misses the whole oval.

There is a point of the profile with $H_1\ne0$ and $(K_1/H_1)'=0$. For a finite exterior center use extrema of a lifted direction about it. At least two distinct tangent lines through the center occur: the line missing the oval confines its directions to an open semicircle and the range is nonconstant. For a center at infinity use the two extreme parallel supports, at least one distinct from $H_1=0$. In either case differentiation gives
$$
 \phi_1'=\frac{r^2}{H_1^2}
       \big(\det(\nabla H_1,\nabla K_1)-[H_1,K_1]\cdot V\big)
           =-W(\lambda_1+b_1\cdot V).
$$
At the point just found both affine factors in $V$ vanish, even if $W$ has a pole. Since their linear parts are nonzero and parallel, they are proportional. Consequently $W H_1^2/r^2$ is a nonzero constant. This forces every stationary radius to lie on $H_1=0$, with vanishing order of $H_1$ equal to that of $r'$.

At a maximum and a minimum $H_2$ is therefore nonzero and $\phi_2$ regular. Also $d_2=0$: on the off-curve case $a^2$ grows quadratically at infinity, so this follows from (2). In the case at infinity treated by §3, $d_2$ may be nonzero but $a$ is constant. Then (2) gives $[H_2,K_2]=0$, so both independent forms are homogeneous through the polar origin. The ratio $K_2/H_2$ would have poles at two real points where $H_2=0$, which cannot be stationary radii, impossible.

In the $d_2=0$ case put $U=\lambda_2+b_2\cdot V$. This nontrivial expression vanishes to at least second order at both extrema by $\phi_2'=-W U$. At a maximum $q_M$, $\mu>0$, so $b_2\ne0$ is parallel to $q_M$ by $V'=\mu T$. At a minimum $q_m$ the same conclusion about direction would force $q_m=q_M$ by comparing $U=0$ at the two points. Thus $\mu=0$ at $q_m$, giving $r''=r$ there. But $U=0$ at both points says $q_M\cdot q_m=|q_m|^2$. The line $H_1=0$ through them is tangent to the profile at $q_m$. Its order is at least two there while $r'$ has order one, a contradiction.

## 5. Both coefficients nonzero

We are left with $K_{1*}K_{2*}\ne0$ and the off-curve case (6). The derivative of $F=f_{-1}/t+f_0+f_1 t$ has two distinct complex zeros away from zero and infinity. At least one is not a zero of $F$, so $a^2$ has a pole away from zero and infinity. Equation (2) then requires $b_1,b_2$ nonzero and collinear, and $d=0$.

Let $M=J b_1\cdot q$. Then $G$ belongs to the span of $L,M$ for generic $t$, by (2) and the nonzero constant term of generic $L$. In particular $M$ is outside the pencil since $F$ varies. Taking the leading terms at zero and infinity gives $K_i=c_i M+l_i H_i$ with $c_i\ne0$. Remove the constants $l_i$ from $\phi_i$, absorbing $l_1 H_2+l_2 H_1$ into $Q$ and changing $G$ by a multiple of $L$. Now $Q$ belongs to the span of $L,M$ for all generic $t$, so $Q$ is proportional to $M$. Therefore
$$
            Z=M\left(C+c_1 H_2/H_1+c_2 H_1/H_2\right).
$$
The line $M=0$ through the origin meets the orbit at opposite directions. Each point must belong to one of the $H_i=0$ since $Z$ never vanishes. Neither $H_i$ can contain both, since $M$ is outside the pencil.

Choose axes with $M$ proportional to $y$. Then $b_i=(\beta_i,0)$ and we can scale the forms to write
$$
      \phi_i=c_i y/H_i,\qquad H_i=x-x_i+k_i y,\qquad x_1>0>x_2
$$
after relabeling and absorbing constants. With $U=V_x$, we have
$$
          \frac{c_i r^2(1-x_i U)}{H_i^2}
                   =-W(\lambda_i+\beta_i U).                     \tag{7}
$$
At any stationary radius at least one $\phi_i$ is regular since the center is off the curve. For that $i$, $\lambda_i+\beta_i U$ vanishes with order at least twice the order of $r'$. The two linear functions of $U$ are independent by independence of the data. Thus at a stationary point away from the $x$ axis the other function is nonzero and the other ratio has a pole. Its denominator vanishes while its numerator is nonzero. From $U'=-\mu\sin\theta$ one gets $\mu=0$, so $r''=r>0$ and $Z$ has a simple pole. For the singular ratio, the formula $\mu b_i\cdot T=r'''/(r h)$ of [X169 pivot (3)](../X169/pivot.md) on any physical line, using its physical $b$, gives $r'''=0$. Hence $\mu'=0$ and $U-U(\theta_0)$ vanishes to at least third order. The derivative of the regular ratio vanishes there by (7).

In particular a global maximum lies on the $x$ axis. Orient it at $x_1$. Here $H_2\ne0$, so $\lambda_2+\beta_2 U$ has root $1/x_1$. The first ratio has a pole there and $H_1$ is tangent, giving $k_1=0$. This maximum is the only point of the profile on $x=x_1$. Therefore at any stationary point off the axis it is the **first** ratio that is regular. Its derivative was just shown to vanish, forcing $U=1/x_1$ by (7), in contradiction to independence of the linear functions. There are no such stationary points.

Consequently $x_2$ is the minimum, $k_2=0$ by the same pole argument and $\lambda_1+\beta_1 U$ has root $1/x_2$. Divide (7) for the two indices. This gives
$$
     \left(\frac{1-x_1 U}{1-x_2 U}\right)^2
                  =c\left(\frac{x-x_1}{x-x_2}\right)^2
$$
for some positive $c$. Thus $U$ is a nonconstant real linear fractional function of $x$ by analytic continuation. On a regular arc set $Y=y^2$ as a function of $x$. Since $V\cdot q=1$ and $V\cdot dq=0$,
$$
                    Y'/Y=2 U/(x U-1)                              \tag{8}
$$
with derivative in $x$ here. The rational function on the right has numerator of degree one, denominator of degree two after clearing the linear denominator of $U$, and simple poles at $x_1,x_2$. Indeed $U(x_i)=1/x_i$ by continuity, and $x U-1$ is not identically zero by the preceding squared relation (or by $V\cdot dq=0$). Its residues sum to two by its leading term at infinity. At each endpoint $y$ has a simple zero in $\theta$ while $x-x_i$ has order at least two by stationarity. Taking the residue in (8) gives twice the reciprocal of that order, hence at most one. Both residues must be one. Integrating gives $y^2=C(x-x_1)(x-x_2)$, contrary to the degree bound. This completes the pencil case and the proof of [planar-rank.md](planar-rank.md).
