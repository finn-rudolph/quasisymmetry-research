# Eliminating an active-pressure fold

**CLAIM. Theorem M.** In an analytic filling as in [the brief](BRIEF.md), allowing a symmetry, let a rotation $R$ preserve the scalar total pressure $Q=p+|B|^2/2$ on any nonempty open subset. If **some line is nonclosed**, then a **single** nonconstant angular QS torus $S$ of finite transform forces $[R,B]=0$ throughout the connected solid and the rotation preserves the entire supplied filling. All pressure profiles, currents, helicities, resonances and shears are allowed. The finite transform hypothesis can be replaced by $B\cdot R\ne0$ on $S$.

Use [A](rotation.md) for an irrational angular selection, [J](resonance-rotation.md) for resonance, and [L](stationary.md) for a selection of stationary pressure. Here we treat the remaining **rational transverse, active-pressure** case. Assume $D=[R,B]$ is not identically zero. By [Proposition 11](active-regular.md) we must have a common fold of the projected family. We will use the two passes through a nearby interval of projected orbits to obtain a scalar relation on their Gram matrix. At a fold this relation restricts a single space curve and its velocity. No ambient rotational invariance of the domain or field is used.

## 1. Two passes near a reversal

Use Proposition 11 §1 in full, including its normalization $\ell=1$, the equations (1) there and its choice of regular time $t_0$ for the meridional contour coordinate $\alpha$ near each exceptional point. The regularized determinant $U$ is nonzero at $t_0$. Its zeros are simple in $t$, at a common nonempty list of critical times. We can choose an exceptional point at which $k=\alpha_y$ changes sign. Otherwise the proof of [L §2](stationary.md), from the reparametrization by meridional arclength onward, applies without change. It uses precisely this simple and common zero property, the collapsed-circle lemma at active pressure and the circulation comparison of Proposition 3.

Work on the interval with opposite passes next to that reversal. With
$$
      S_*=K^2,\quad K=R-B/F,\quad
      C=R\cdot W,\quad G=W^2,\quad U=-\det(B,W,R),\quad M=F S_* ,
$$
we have $S_*>0$ over the whole period after shrinking the interval, by Proposition 3 at the exceptional orbit. The equations (1), (3) of Proposition 11 imply
$$
\begin{gathered}
   j G+b C+e S_*=0,\qquad j=j_0+\Gamma/F,\quad \Gamma\ne0,\\
   \dot U/F=(\beta j+\lambda_0) C+\lambda_1 S_* ,\\
 b=\frac{k_1w_1-k_2w_2}{k_1-k_2},\qquad
 e=\beta\frac{w_1-w_2}{k_1-k_2},\qquad
 \lambda_0=k_i(w_i-b),\qquad \lambda_1=\beta w_i-k_i e .
                                                                    \tag{1}
\end{gathered}
$$
Dots denote ordinary magnetic time. The coefficients $j_0,\Gamma,\beta$ are constants, while $b,e,\lambda_0,\lambda_1$ may depend on the orbit but are constant in time. At the reversal $b$ tends to the limit $w_0$ of $w$ by opposite signs of the $k_i$. Also $e$ has a limit by the first equation at $t_0$. Thus $\lambda_0\to0$, $\lambda_1\to\beta w_0$. This argument works in any smooth regular parameter $\alpha$ for the family.

At each fold $W=m K$ with $m=C/S_*$. Here $m$ is nonzero even on the limiting orbit. In fact $q_\alpha=-m v/F$ there, $v=\dot q$, and a zero of $q_\alpha$ cannot be approached by nonzeros at this time by the bounded logarithmic derivative and second formula in A (4), applied in the regularized parameter with $v\ne0$, $\dot U\ne0$. A whole arc of zeros would give a collapsed phase circle by analyticity of the projected data on $S$ (the phase circle is obtained by flowing the analytic regular section for fixed time). This contradicts [Lemma 2](point-fold.md).

Thus on the limiting orbit (1) gives at a fold
$$
          \dot U/F=\beta(j m+w_0) S_*=-\beta e S_*/m .
$$
Here $e\ne0$ by simplicity. In particular there are **both signs of $m$** at the different folds along this orbit, since the crossings of the periodic $U$ alternate. These signs persist on the interval. Fix one of the folds. By a regular change of $\alpha$ we may set $m=1$ there for the whole interval, including the limit. The ratio $m$ at the other folds scales by the same nonzero factor. We still have a fold of opposite sign along every nearby orbit. The coefficient $\Gamma=h_*p'$ in (1) is unaffected by this change.

## 2. Kinematics on the chosen fold

Use action time $d\tau=Fdt$ with $\tau=0$ at the chosen fold. Set $h=F^{-1/2}$ and use primes for $\tau$ derivatives. In addition to $\ell=1$, normalize $h(0)=1$ by choice of length and field units. The normalization $m(0)=1$ uses the corresponding orbit parameter. Put
$$
  H=h''(0),\quad H_3=h'''(0),\quad J_0=j(0),\quad d=2J_0+b=J_0-e .
$$
Indeed $J_0+b+e=0$ by the Gram equation. Write $X=S_*(0)=r^2-1>0$, $\mu=\sqrt X$, $p_0=r\dot r$, $s_0=\dot z$ at time zero. These last two symbols denote orbit data, not pressure and flux. Define $L_0=\dot U(0)/X\ne0$ and $A_0=\mu L_0$. At the fold $W=R-B$, $N=B\times R$ has $N^2=X$ and $\nabla Q$ is parallel to $N$. The following derivatives are along the fold, in the chosen $\alpha$:
$$
\begin{aligned}
 \mu_\alpha&=-u,\qquad u=p_0/\mu,\qquad
                   u^2+(1+\mu^{-2})s_0^2=1,\\
 (s_0)_\alpha&=u(A_0+H/A_0),\\
 u_\alpha&=-s_0^2/\mu^3-(1+\mu^{-2})(A_0+H/A_0)s_0,\qquad
 (A_0)_\alpha=c_* A_0 .                                           \tag{2}
\end{aligned}
$$
Here $c_*$ is a fixed real number, equal to $H_3/(2H)$ when $H\ne0$.

For verification, let $g=\nabla Q$. On the whole family $g\cdot W=g\cdot R=0$. Differentiating $U=-\det(B,W,R)$ at the fold gives
$$
      X L_0=g\cdot N+N\cdot(\dot W-\dot R).
$$
Also $\dot W-\dot R$ is orthogonal to $B,R$ by differentiating $B\cdot W=0$, $B\cdot R=1$ in time and taking the variation of $B\cdot R$ (or by the Killing equation for $R$). Since $B\cdot g=\dot F/2$, differentiating $(B+W-R)\cdot g=\dot F/2$ there gives $L_0 N\cdot g=-H$. Thus
$$
          g=-\frac{H}{X L_0}N,\qquad
          \dot W-\dot R=\left(L_0+\frac{H}{X L_0}\right)N .          \tag{3}
$$
Undo a rotation of angular rate one in the orbit parameter at the fold. The initial position derivative becomes $-B$, and the velocity derivative is $\dot W-\dot R$. Taking their components gives $(p_0)_\alpha=s_0^2-1-r^2(L_0+H/(X L_0))s_0$ and the first three relations of (2).

For the last use the regular arc $q_\alpha=-v$ at time zero. The plane root construction of A §5 supplies a smooth $Z(q)$ with $Z(q(t,\alpha))=\psi(t)$, $\psi'(0)=0,\ \psi''(0)\ne0$ (these derivatives in $t$). Indeed the projection is a simple fold and $Q$ has a common profile. Its relation A (4) gives
$$
     |\nabla Z|=\frac{|\psi''(0)|}{\mu |L_0|},\qquad
     \partial_\alpha\log|\nabla Z|=-\frac{\psi'''(0)}{2\psi''(0)} .
$$
This gives $c_*$. If $H\ne0$, take $Z=Q$ up to sign. Then the ratio equals $H_3/(2H)$ since $F(0)=1$ and $\dot F(0)=0$.

## 3. Second and third derivatives of the Gram equation

Extend $m=C/S_*$ in time and put $n=h U/S_*$. Thus $G/S_*=m^2+n^2$. Directly from (1) and the formula for $\dot C$ at the end of L, we have
$$
\begin{aligned}
  j(m^2+n^2)+b m+e&=0 ,\\
  m'&=2h(z' n+m h')/S_* ,\\
  n'&=(h'/h-S_*'/S_*)n+h((\beta j+\lambda_0)m+\lambda_1) .
\end{aligned}
$$
At zero $m=1,n=0,m'=0,n'=L_0$, and $S_*'/S_*=2p_0/X=\rho$. Thus $n''=-\rho L_0$ and by (3), $z''=-H p_0/(X L_0)$. Differentiating gives
$$
        m''=2(s_0 L_0+H)/X,\qquad
        m'''=-3\rho m''+2H_3/X .
$$
The second derivative of the Gram equation and its third plus $3\rho$ times its second give
$$
 \begin{split}
   d(s_0 L_0+H)+J_0 X L_0^2+\Gamma X H&=0,\\
                (d+\Gamma X)H_3+6\Gamma p_0 H&=0 .                 \tag{4}
 \end{split}
$$

## 4. A nondegenerate strength extremum

Assume $H\ne0$. If $c_*\ne0$, eliminate $d$ from (4). We obtain
$$
       \frac{J_0}{\Gamma} A_0^2
               =\mu s_0 A_0+\frac{3u}{c_*}(s_0 A_0+\mu H).         \tag{5}
$$
Consider the maximal continuation of just the analytic ordinary differential equations (2) with $\mu>0$. The algebraic identities continue throughout it by analyticity, including the bound $|u|,|s_0|\le1$. In the direction in which $|A_0|$ grows exponentially a finite endpoint can occur only with $\mu\to0$, by $|\mu_\alpha|\le1$ and the continuation criterion for the smooth system. Then $s_0\to0$, so (5) forces $J_0=0$. An infinite endpoint also forces $J_0=0$ since $\mu$ grows at most linearly.

Now $u$ cannot be zero by (5) and the unit-speed relation. In the direction of increasing $\mu$ the system extends infinitely. The factor $A_0+H/A_0$ tends to infinity in magnitude with a fixed sign, so $s_0$ is eventually monotone and has a limit. The unit-speed relation gives a limit of $u$ too, since its sign is fixed. A nonzero limit contradicts boundedness of $s_0$ by its derivative in (2). A zero limit makes $|s_0|$ bounded below, and the last differential equation for $u$ in (2) now contradicts boundedness of $u$. This rules out $c_*\ne0$ without extending the physical equilibrium.

Hence $H_3=0$. By (4), $p_0=0$ throughout the fold arc, so $r$ is constant there. Both $s_0$ and $L_0$ are constant by (2). We finish this case in §6.

## 5. A degenerate strength extremum

Assume $H=0$. Write the magnetic-time profile as $F=1+f_n t^n+O(t^{n+1})$, $n\ge4$, $f_n\ne0$. The order $n$ is even by the simple fold. We show
$$
                              e=\Gamma X .                         \tag{6}
$$
The argument uses the first nonzero change from straight Cartesian motion. The signed plane root in §2 shows $g=\eta N t^{n-2}+O(t^{n-1})$ along each orbit with a nonzero coefficient, since $Q-Q(0)$ is a nonzero constant times the $(n/2)$-th power of that root. In this calculation $B_0,R_0$ denote initial values and $N=B_0\times R_0$. Set $R_1=e_z\times B_0$. Since $\dot W(0)-\dot R(0)=L_0 N$, the identity $(B+W-R)\cdot g=\dot F/2$ gives $\eta X L_0=n f_n/2$.

Through degree $n-1$ the motion is straight. More precisely
$$
\begin{aligned}
 R&=R_0+t R_1+\frac{\eta e_z\times N}{n(n-1)}t^n+O(t^{n+1}),\\
 W-R&=-B_0+t L_0 N+\frac{V}{n(n-1)}t^n+O(t^{n+1}) .
\end{aligned}
$$
Here $V$ is the derivative of $\eta N$ with respect to $\alpha$ after undoing the unit rotation as in §2. These expansions follow by twice integrating $g$ and differentiating the analytic orbit family. Consequently $V\cdot R_0=\eta s_0$, $V\cdot B_0=-\eta L_0 X$, by differentiating the orthogonalities and using $N\cdot R_1=s_0$.

Rewrite the Gram equation as
$$
 j(G-2C+S_*)+(2j+b)(C-S_*)+(j+b+e)S_*=0 .
$$
The two differences are $|W-R|^2-1/F$ and $R\cdot(W-R)+1/F$. Their coefficients of $t^n$ are respectively
$$
              \frac{n f_n}{n-1},\qquad
              f_n\left(\frac{s_0}{(n-1)L_0 X}-1\right).
$$
Indeed the uncorrected Cartesian linear terms give products of degree at most two. Both differences vanish at zero. Since $j-J_0=-\Gamma f_n t^n+O(t^{n+1})$, comparison at order $n$ and $d s_0=-J_0 X L_0$ from (4) give (6).

In this case $J_0$ cannot be zero. Otherwise $d=-\Gamma X\ne0$, so $s_0=0$ and then $(s_0)_\alpha=u A_0$ contradicts the unit-speed relation. Put $a=\Gamma/J_0\ne0$. Then
$$
       (1-a\mu^2)s_0=-A_0\mu,\qquad
       c_*=\frac{a\mu(3-a\mu^2)}{1-a\mu^2}\,u .
$$
The first is (4), (6), and the second follows by logarithmic differentiation and (2). If $\mu$ varies, restrict to a smaller arc avoiding zero denominators. These equations make $u$ and $s_0^2$ rational functions of $\mu$. The equation
$$
      -u\,\frac{du}{d\mu}
       =-\frac{s_0^2}{\mu^3}+(1+\mu^{-2})(1-a\mu^2)\frac{s_0^2}{\mu}
$$
would be a rational identity. At infinity $u=O(1/\mu)$ and $s_0^2\to1$, while the right side is asymptotic to $-a\mu$. This is impossible. Thus again $\mu,r$ are constant and $p_0=0$. Also $s_0,L_0$ are constant by the first displayed relation and the unit-speed equation.

## 6. A vertical fold arc

We now have a fixed launch radius $r_0>1$, a constant vertical velocity $s_0\ne0$, and $q_\alpha=-v$ on the fold. The vertical initial coordinate ranges over an open interval. $Q$ is constant along this vertical line and $Q_r=g_r$ is constant there by (3). We have
$$
      c_2=\tfrac12\ddot r(0)=\tfrac12(g_r+1/r_0^3)\ne0 .
$$
In fact the derivative $v_\alpha$ in the meridional plane is zero, so $\dot U\ne0$ requires $\ddot r\ne0$.

Suppose $Q$ is not locally a function of $r$ alone. Write its analytic expansion in $x=r-r_0$ as $\sum Q_i(z)x^i$ and use the least $m_*\ge2$ for which $Q_{m_*}$ is nonconstant. All comparisons can be made in a small common rotational germ by staying on an arc of nearby physical points. In the Taylor expansion of the meridional motion the first launch-height dependence of $r$ beyond the fixed initial data occurs at degree $2m_*$, with nonconstant term
$$
             \frac{c_2^{m_*-1}}{2(2m_*-1)} Q_{m_*}(z(0)) .
$$
Indeed the force $Q_r$ first changes by $m_* Q_{m_*}(z(0)) c_2^{m_*-1}t^{2m_*-2}$. The change in $z-z(0)-s_0t$ starts no earlier than degree $2m_*+2$. Comparing $Q$ along the trajectories at degree $2m_*$ gives the necessary cancellation
$$
                    c_2+g_r/(2(2m_*-1))=0 .
$$
In particular $-1/r_0^3<g_r<0$. This already excludes the degenerate case $H=0$ by (3).

We have $s_0 L_0+H\ne0$, since equality in (3) would give $g_r=-1/r_0$. Thus (4) gives constant $d$, so $e,b$ are constant across the interval. At launch $\partial_\alpha\phi=s_0^2$ by $B\cdot W=0$. Its first change beyond its launch value starts no earlier than degree $2m_*+1$ by $\dot\phi=1/r^2$. Also $q_\alpha=(O(t^{2m_*}),-s_0+O(t^{2m_*+2}))$. It follows that at order $2m_*$ the nonconstant parts of $G,C,S_*$ are, respectively, $s_0^4,s_0^2,1$ times the same nonzero nonconstant part of $r^2$. The Gram equation therefore requires
$$
      0=J_0 s_0^4+b s_0^2+e=(1-s_0^2)(e-J_0 s_0^2).
$$
So $e=J_0 s_0^2$ and $d=J_0/(1+X)$. From $(p_0)_\alpha=0$ in §2 we also have $H=-X L_0^2-s_0 L_0/(1+X)$. Substituting these into (4) gives $X H(\Gamma-J_0/(1+X))=0$. Therefore
$$
       J_0=\Gamma(1+X),\qquad e=\Gamma X,\qquad
                  b=-\Gamma(1+2X),\qquad j=\Gamma(X+1/F).
$$
But at the other fold where $m<0$, the equation $j m^2+b m+e=0$ now has all three terms of the same strict sign. This is the final contradiction.

Hence $Q$ locally depends on $r$ alone. By analyticity $\partial_z Q=0$ throughout, confining all bounded trajectories to horizontal planes. This is impossible with a nonclosed line on a regular torus. Thus $[R,B]=0$ and A §6 gives preservation of the supplied filling. This proves Theorem M.

The proof is symbolic. Selected algebra in (1), (4) and §§5–6 also has **exact** internal checks in [active_check.py](active_check.py), [output](active_check.txt). Run

    SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X314 swarm/X314/active_check.py

## 7. A local alternative at the last cancellation

Here is a further observation used when the two signs at the end of §6 are not available. The final parameter values of §6 imply $G(0)=X=e/\Gamma$. At degree $2m_*+1$ in the Gram equation the coefficient of the possible odd change of $1/F$ is therefore zero. All lower terms of $F$ are even through degree $2m_*-1$ since $r$ through that degree is given by the autonomous radial equation with initial $\dot r=0$. The coefficient of the odd term of $r^2$ at degree $2m_*+1$ is zero in the combined equation by the same cancellation as at degree $2m_*$. There is no contribution of $|q_\alpha|^2$ since $q_{\alpha,r}=O(t^{2m_*})$ and $q_{\alpha,z}=-s_0+O(t^{2m_*+2})$.

The surviving term is the change of $\partial_\alpha\phi$ multiplied by
$$
            r_0^2(2J_0 s_0^2+b)=-J_0\ne0 .
$$
This change at degree $2m_*+1$ is a nonzero constant times the derivative of $Q_{m_*}(z(0))$ by $\dot\phi=1/r^2$, contradicting its nonconstancy. Thus §6 works with **one** fold and the two equations (1), even when their coefficient $b$ is not the limiting $w_0$. Sections 2–5 likewise do not require the sign of any other fold.
