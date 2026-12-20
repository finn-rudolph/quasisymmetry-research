# Resonance with closed lines and rotational total pressure

**CLAIM. Theorem K.** Assume an analytic filling as in [A](rotation.md) and a rotation field $R$ with $R Q=0$ on any open subset of it, where $Q=p+|B|^2/2$. Suppose **all lines close** and one regular torus $S$ is resonant angular QS with nonconstant strength. Then $[R,B]=0$ throughout the connected domain. There is no transform, current or shear condition here. The rotation preserves each selected angular QS torus by [E §§1 and 5](lines.md). In the azimuthal alternative there, preservation of $F$ fixes the rotation line and every supplied torus is preserved. No assertion about freely chosen other tori in a general constant-pressure closed filling is needed.

Together with [J](resonance-rotation.md) this settles the case of **any resonant selection of finite transform under rotational total pressure**, whether or not all lines close. No invariance under rotation of the domain, surfaces, magnetic pressure or field is assumed. The common or independent helicity of a second surface is irrelevant to this result.

## 1. Tangencies and the transported defect

If $p$ is nonconstant the period and action identity in [commuting §1](commuting.md) already precludes the selection. Thus take $p$ constant, $F=|B|^2$, $E=B/F$, $J=\lambda B$ and $D=[R,B]$. Suppose for contradiction $D$ is not identically zero. By [Proposition 4](zero-current.md) $\lambda$ has no zero. By analyticity $RF=0$ throughout. We have
$$
     L=B\cdot R,\qquad B L=0,\qquad
     \eta=D^\flat=dL+\lambda i_R\omega,\qquad
     \omega=i_B d\mathrm{vol} .
$$
Here $L$ need not be a function of the torus label. Both $dL$ and $\omega$ are invariant under the $E$ flow (use $d\omega=i_E\omega=0$). This flow has a common period on the solid. When pulled back by it to the initial plane of covectors annihilating $E$, the covector $\eta$ is either zero throughout the orbit or never zero and turning strictly through at least one full turn per period by Proposition 4 §2.

On $S$, $F$ is constant along each orbit. Locally about each one choose a smooth coordinate $u$ on the space of orbits and a section defining time zero, and flow in $E$ time. Let $Y$ be the resulting coordinate derivative in $u$, tangent to $S$ and independent of $E$. In particular $[E,Y]=0$ on $S$. Use $s$ for the supplied flux label and $U=Rs$. Then
$$
                  \eta(Y)-Y L=\lambda\omega(R,Y)=c_0 U           \tag{1}
$$
where $c_0$ is nonzero and constant along each orbit, since $\lambda$ is invariant and $\omega(\cdot,Y)$ is an invariant multiple of $ds$. The restriction of $d_S F$ either vanishes throughout an orbit or nowhere there.

On a critical orbit ($d_S F=0$), $\nabla F$ is nonzero somewhere by the nonexistence of a closed straight line and $\nabla_B B=\nabla F/2$. It is therefore nonzero on a dense subset by analyticity in time. Where nonzero it is normal to $S$, so $U=0$ by $R F=0$, and this holds on the whole orbit by continuity. Now $\eta(Y)$ is constant. A nonzero rotating covector cannot pair constantly with a fixed vector independent of $E$, so $D=0$ throughout.

On a noncritical orbit, if $U$ ever vanishes, again $D=0$ throughout. To prove this suppose the defect never vanishes. At a zero of $U$, $R$ is tangent and annihilates $F$, so is parallel to $B$ (allowing zero). Thus $\eta=dL$ at that instant. The zero is simple. Indeed $B U=-Ds$ and if $D$ were tangent there, then $DF=R(BF)-B(RF)=0$ since $BF=0$ on $S$. This would make $D$ parallel and also perpendicular to $B$. Between every two successive simple zeros, the transported $\eta$ must pass through $-a\,dL$ with $a>0$, because it turns strictly between two occurrences of the same nonzero covector. There $c_0 U=-(1+a)YL$ by (1). If $YL=0$ this gives an intermediate zero. Otherwise it gives the same sign of $U$ in every intervening interval, contrary to simple zeros of a periodic function. This proves the assertion.

## 2. Rotation circles

If $R$ is ever parallel to $B$ on $S$, the preceding arguments give $D=0$ on the whole corresponding orbit. Then $R$ and $B$ there solve the same variational equation along $B$, so are proportional with a constant multiplier. If $R$ vanishes there the orbit is confined to the rotation axis, impossible. Otherwise this is a rotation circle.

One rotation circle on $S$ already gives an open band of them. Indeed the centripetal acceleration on it implies $F_r\ne0$, where $r$ is cylindrical radius about the rotation line. In a full annular neighborhood $F$ depends only on $r,z$ and has $F_r\ne0$. All sufficiently close orbits on $S$ remain in that neighborhood by periodicity of $E$ with a common period. At a height extremum on each one, the constancy of strength along it forces $\dot r=0$. Hence $R$ and $B$ are parallel there and we just showed the whole orbit is a rotation circle. The open band of complete parallels now gives $D=0$ throughout the domain by the divergence and curl induction of [X170, revolution §2](../X170/revolution.md), a contradiction. This induction needs only the band, with tangent current.

Thus $R$ and $B$ are everywhere independent on $S$. Choose a critical orbit at a maximum of strength, with $u=0$. We have $D=0$ on this orbit, so [Lemma 9](normal-frame.md) applies.

## 3. Second derivative of the angular trace

Use the units, frame and notation of Lemma 9, so $F=L=1$ along this orbit, $R$ has unit angular speed, $K=R-B$ and $\mathcal N=|K|^2>0$. Use $n_*=(B\times R)/|B\times R|$ on $S$. We have $\nabla Q=H n_*$ with signed smooth $H$ there. On the critical orbit $Y_\perp=\beta K$ for some **constant** $\beta\ne0$. Indeed $R$ is tangent there, and $R,Y,E$ are transported by $E$ along that orbit since $D=RF=0$ there. Consequently $Y$ is a fixed linear combination of $R,E$ along it. Also $F_u=L_u=0$ there by criticality and (1).

Multiply $\eta(Y)-L_u=\lambda |B\times R|\,n_*\cdot Y$ by $H$ and use $H n_*\cdot Y=F_u/2$. Differentiate in $u$ at zero. Since $D$ vanishes there and $\nabla D$ kills $B$ and has image perpendicular to $B$ there, this gives
$$
        H\big(\beta^2 K\cdot M K-L_{uu}\big)
                       =\lambda\sqrt{\mathcal N}\, F_{uu}/2 .       \tag{2}
$$
Writing $K=(x,y)$ in the parallel frame of Lemma 9 gives $K\cdot M K=2lxy$, where $l\ne0$. The product $xy$ crosses zero transversely when $y=0$. As $H$ is nonzero on a dense subset, (2) forces $F_{uu}\ne0$ even for a possibly degenerate height profile. Then $H$ is nowhere zero and
$$
        \frac{\sqrt{\mathcal N}}{H}=\gamma+\delta xy,\qquad
        \gamma=\frac{-2L_{uu}}{\lambda F_{uu}},\quad
        \delta=\frac{4\beta^2 l}{\lambda F_{uu}} .                  \tag{3}
$$
All coefficients are constant along this orbit, and $\gamma\delta\ne0$ by the crossing.

## 4. Incompatibility at the crossing

Use magnetic time $s_*$ from a crossing with $x=\sqrt N>0,y=0$ there (change both frame signs if needed). The number $N$ is the initial value of $\mathcal N$. Put
$$
   \tau=s_*/\gamma,\quad t=\gamma d,\quad u_0=\gamma b,\quad
   m=\delta N/\gamma,\quad X=x/\sqrt N,\quad Y=y/\sqrt N,\quad
   A=\gamma a,\quad Z=\gamma \dot z/N.
$$
Here $Y,A$ have new scalar meanings, the dot is in magnetic time and primes below are in $\tau$. In these variables $mt\ne0$. Write
$$
 n=X^2+Y^2,\quad P=XY,\quad p_*=1+mP,\quad D_*=X^2-Y^2,\quad
 V=A D_*+(t-u_0)P,\quad B_*=tX^2-u_0Y^2 .
$$
By (3) and Lemma 9 (1), (3),
$$
\begin{aligned}
 X'&=A X-u_0Y, & Y'&=tX-A Y, & n'&=2V, & P'&=B_* ,\\
 Z&=tX^2+u_0Y^2-2AP+n/p_*, && Z'=V/p_* ,\\
 V^2&+(1+N n)Z^2=e n,\qquad e=\gamma^2/N .
\end{aligned}                                                       \tag{4}
$$
The derivative of the first three terms in $Z$ is $-2A'P$. Thus
$$
                 W=-2A'P p_*^2+V p_*-m n B_*=0 .                  \tag{5}
$$
At zero this requires $A=mt$, so $V=mt\ne0$. We have $Z=t+1$ and $e=m^2t^2+(1+N)(t+1)^2$. Differentiating the last equation in (4) and dividing by $2V$ gives
$$
 A' D_*=e-NZ^2-(1+Nn)Z/p_*-2A^2 n+2A(t+u_0)P-(t-u_0)B_* .         \tag{6}
$$
The denominators $D_*,p_*$ equal one initially.

The following elimination over the rationals is reproduced in [normal_check.py](normal_check.py) with [output](normal_check.txt). Run from the repository root

    SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X314 swarm/X314/normal_check.py

This **exact**, internally checked part uses the four differential equations for $X,Y,Z,A$ in (4),(6) to compute their series through degree five. It evaluates $A'$ in (5) from (6), so no derivative of a truncated series is needed. The script calls $u_0$ simply $u$. Let $M=m^2$. For the even degrees of (5) divide out one factor $m$. Degrees one and two successively require
$$
\begin{aligned}
 u_0 &= M(t-1)+N+N/(2t)-N/(2t^2)-1/2+1/(2t),\\
 2t^2(t+1)M &= -4Nt^3+3Nt^2+Nt-N+10t^3-4t^2+t .
\end{aligned}
$$
If $t=-1$ this gives $N=3$ and degree three gives $3M=0$, impossible. Otherwise after substitution and clearing denominators the degrees three through five give three polynomials $p_3,p_4,p_5$ of respective degrees $2,2,3$ in $N$. The only variable denominator factors used are $t,t+1$. The monic gcd in $t$ of the two resultants of $p_3$ with $p_4,p_5$ in $N$ is
$$
                      t^6(t-3)(t+1)^3 .
$$
Hence $t=3$. The monic gcd of all three specialized polynomials in $N$ is $N-3$. Now $t=N=3$ gives $M=0$, again impossible. Only necessity of resultant vanishing is used, including at a possible degree drop. This contradicts (3) and finishes Theorem K.
