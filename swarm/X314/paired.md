# Global pairing from a moving fold

**CLAIM. Theorem T.** In [Proposition 16](terminal.md), assume a regular tangency with $BF\ne0$, $L\ne0$ and $D=[R,B]\ne0$ as there. Then

1. The angular momentum $L$ has one strict sign on $S$. On the primitive angular phase circle parametrized by $y$ it has a least period $2\pi/m_0$ for an integer $m_0\ge1$. There are exactly two critical points per least period, both nondegenerate. They are exactly the stops $D=0$. Each intermediate value is attained on two orbits per least period with identical histories in the meridional plane and equal velocities after a rotation.
2. **The angular phase circle winds exactly once about the rotation axis**, up to sign. In particular $|M|=1$ in the linking marking for the primitive phase $M\vartheta_B-N\varphi_B$. The rotation axis misses the entire solid bounded by $S$.
3. The rotation by $2\pi/m_0$ preserves the field on the enclosed solid. The number of primitive phase traversals in a primitive magnetic period divides $m_0$. Thus if this number is greater than one there is a nonidentity finite spatial symmetry.

Pressure here is constant, all lines close and the total pressure is rotational on an open set. The field has no commuting rotation. The statement concerns one nonconstant transverse angular QS selection. The same test applies separately on the members of a pair. It does not cover a tangency only at a strength critical time or only at an already stopped orbit.

## 1. At most two transverse slopes

Use a regular time as a section. In this argument the angular parametrization is analytic. Indeed by Proposition 16 the set $S$ is analytic, its regular phase curves locally are strength levels there, and $B\cdot Y=A_*\ne0$ fixes the speed of $Y$ on such a curve analytically. Flow through the other times by the analytic field. The phase circle parameter $y$ has period $2\pi$.

Suppose several arcs of that parameter describe the same family of orbits up to rotations, with matched germs of $Q$. This means that on identifying the orbits by the rotations, the scalar fields agree in neighborhoods of them. Use the common angular momentum $L\ne0$ as parameter, on intervals with $k_i=dL/dy\ne0$ on pass $i$. There are at most two distinct values of $k_i$ at a generic matched orbit, under the following condition used below. The normal Jacobi matrix of [Theorem S (1)](coincidence.md) is not scalar at some time on that orbit. This condition holds on a dense open set of $y$ by analyticity and [Proposition 16 §3](terminal.md), since the normal equation is nonscalar somewhere on the upper stopped orbit.

To prove the assertion assume three distinct slopes. Choose the orbital rotation gauge of the common family so its derivative $W$ in $L$ pairs to zero with $B$. Indeed the pairing is constant in time by the common strength history and Newton's equation, and a rotation derivative changes it by a multiple of $L$. After identification
$$
      Y_i=\beta R+k_i W,\qquad \beta=A_*/L.
$$
Write $K=R-(L/F)B$. Both $K,W$ are normal solutions of the fixed-energy Jacobi equation. The normal position of $Y_i$ is $Z_i=\beta K+k_i W$. In magnetic time, the Wronskian $K\cdot\dot W-\dot K\cdot W$ is 1 by the angular momentum derivative and $g\cdot W=0$. The same Wronskian holds after the normalization $v=\sqrt b\,z$ and change to arclength of Theorem S. Thus the normalized $Z_i,Z_j$ have Wronskian $\beta(k_j-k_i)\ne0$.

The spatial derivatives of the fields on two distinct slopes must differ somewhere along a generic matched orbit. Otherwise a single magnetic variational equation transports both $Y_i,Y_j$ and hence $R$, forcing $D=0$ there. Such orbits are finite on $S$ by Theorem S. In our application one can also see the contradiction directly. The common magnetic variational equation would transport $W$, yet $W=0$ at the moving fold and $W$ is nontrivial by its Wronskian.

For each pair Theorem S §§2–3 now applies, with first-order difference and same strict multiplier sign by [Proposition 4](zero-current.md). The common parallel axes for the normal Jacobi matrix are unique up to signed permutation since it is nonscalar at some time. Thus the normalized components $x_i,y_i$ of all $Z_i$ satisfy in one positive parallel frame
$$
        x_i'=a x_i-c_i y_i,\qquad y_i'=d_i x_i-a y_i,\qquad
                  c_i d_i=\delta>0                                  \tag{1}
$$
where $a$ is the same function for all the passes, $c_i,d_i$ constant in arclength and $c_i+d_i=\lambda_i$ of one strict sign. This follows by applying the simultaneous forms in Theorem S §2 to each pair. The primes in (1) denote arclength. For two distinct slopes,
$$
  y_i y_j'-y_i' y_j=\frac{\delta}{c_i c_j}(x_i x_j'-x_i' x_j).
$$
Hence both scalar Wronskians are nonzero by their nonzero sum and the positive ratio.

For variable slope $k$, the components $x,y$ of the normalized $\beta K+kW$ are affine in $k$. The Wronskian of $x'-a x$ and $y$ is quadratic in $k$ and zero at all three slopes by (1), so vanishes identically. By homogeneity it also vanishes for the sum of two normalized solutions $Z_i,Z_j$. The latter Wronskian is that of $-c_i y_i-c_j y_j$ and $y_i+y_j$. Since $y_i,y_j$ have nonzero Wronskian this forces $c_i=c_j$, hence $d_i=d_j$. Then the magnetic derivatives are identical (the tangential row and column are fixed by $g$), impossible. This proves the slope bound. In particular if two passages have equal nonzero slope over an interval, their $y$ coordinates differ by a constant and their relative rotation is constant as well, by $A_*=B\cdot Y_i$. These constant shifts continue around $S$ by analyticity.

## 2. Continuing two paired folds in decreasing strength

At the upper stop constructed in Proposition 16 two nearby passages correspond to the same $L$ and the same meridional motions. In particular both have the same moving fold for each value of $L$ just below the maximum of $L^2$. Indeed $W=0$ there for one pass, so also for the other. We now follow these two simple moving folds **backward** with $\dot F>0$, using their common time $t$ as parameter. Their data agree up to rotation throughout the common open interval by analyticity. So do the physical germs of $Q$ after rotation. To see the latter, compare all spatial derivatives at the initial points in a rotated frame. They agree initially since the rotations are small, and depend analytically on the continuation parameter. The same argument applies at every fixed time on the orbit. This avoids any assumption that rotational germs of $Q$ at widely separated azimuths automatically agree.

Each passage $y_\pm(t)$ is strictly monotone and the two move apart as $t$ decreases, by the simple moving fold property and the derivative of $L^2$ in [Proposition 13 (6)](envelope.md). Take their lifts issuing from $y=0$. Their separation is less than $2\pi$ while both have nonzero opposite derivatives $L_y$. Thus both have limits. We show that the common continuation must first end at a regular time with $L\ne0$ and at least one stopped orbit.

First, the limit of $L$ cannot be zero. Otherwise the two limiting lines are congruent by a rotation, by compactness of the rotation group. They must meet the axis. In fact if a limiting line missed the axis, its azimuthal advance over a full common period would tend to zero by $\dot\phi=L/r^2$, contradicting the nonzero integer turns for $L\ne0$. At an axis crossing a rotation fixes the point, so by embedding the two limiting values of $y$ agree modulo $2\pi$. The matching rotations must tend to identity, as seen at another time with positive radius (the whole line cannot be straight). Comparing the field at the equivalent nearby points and dividing by the small nonzero rotation angle gives $D=0$ along the limiting line. This is impossible. Indeed $R$ would solve the magnetic variational equation along it, so vanishing at an axis crossing would make it identically zero there and on the whole orbit.

With $L$ bounded away from zero the regular-time endpoint estimates of Proposition 13 §4 work forward and backward without change. All that was needed of the direction for those estimates was the radius bound. Consequently any stop of continuation at a regular time has at least one $D=0$ passage. If the time is the preceding critical time, repeat the estimates in §5 there with $\tau=t-t_*>0$. For clarity the necessary sign changes are as follows. The positive lower bound for $a^2+m^2$ still follows from immersion at the fold, where $Y=(A_*/L)R$. The bound for $F-a^2$ still gives a limit by its logarithmic derivative. If $a$ has positive limit the linear growth estimate bounds $b$, contradicting Proposition 13 (6) as $P\to0$. Otherwise $|m|$ stays bounded below, $P$ is integrable by the logarithmic equation for $|m|$, and now $a/\tau\to\kappa_* F(t_*)>0$ by the integrating factor. The case $\kappa\equiv0$ cannot give $a\to0$ with integrable $P$ since $\dot a=P a$ then. The order and boundedness argument of §5 still excludes all orders of the zero of $\dot F$: order one violates integrability, orders at least three bound $b$ contradicting (6), and order two gives exactly the same differentiability and the contradiction in (7)–(8) or the derivative of $aP$. None of these contradictions uses the sign of the nonzero limiting derivative of $a$.

## 3. Simultaneous lower reversals and periodicity

At a stopped lower endpoint the proofs of [Proposition 16 §§2–4](terminal.md) now apply with reversed continuation direction. Thus $D$ has a simple transverse zero and $L^2$ a nondegenerate minimum along the circle at this end. There is a second local branch of this passage with the same data up to small rotation. Its slope $k$ has opposite sign to that of the arriving branch and tends to zero. If the *other* arriving passage did not stop, its slope would have nonzero limit. Indeed it is at a regular tangency, with nonzero limiting tangential speed $w=m$ as in Proposition 13 §4. If $D\ne0$, then $q_y=0$ and $v_y\ne0$ is along the meridional contour. Differentiating $|v|^2+L^2/r^2=F$ gives $L_y\ne0$. This would give three distinct slopes on a common open family, impossible by §1. Thus both stop.

Call the final lifted values $y_-<y_+$, with $y_-<0<y_+$. At each lower endpoint the extension by reversal gives the incoming interval of momenta again. The incoming branch at one end and the outgoing branch at the other with the same slope sign must have equal slopes by §1, since there is also a branch with opposite sign. The comparison uses the common germs established in §2 and the small additional rotation through a stop. Equality first holds on a dense open subset and hence everywhere on the overlap. Consequently translation by $l=y_+-y_-$ acts on $S$ as a constant spatial rotation by analyticity. This includes the possibility $l=2\pi$. As $L^2$ is strictly monotone from each endpoint to the upper stop and has just that one interior extremum, $l$ is its least period and $l=2\pi/m_0$ with $m_0$ a positive integer. Its sign-fixed square root with the sign of $L$ on the interval shows the same for $L$. There are no additional $D=0$ orbits between these stops, since each intervening orbit has a regular tangency on the moving fold with $D\ne0$. The two endpoints and the intervening maximum are the stops. This proves the first assertion.

## 4. Winding and phase returns

For $0<y_+-y_-<l$ now let $y_-,y_+$ denote two matched values on the **interior** branches starting at the upper stop. The continuous rotation angle $\theta$ matching their trajectories, taken zero at the upper stop, satisfies along this family
$$
                     d\theta=(A_*/L)(dy_+-dy_-)
$$
by pairing the position derivatives with $B$. It is strictly monotone up to the lower stop, where it reaches the translation angle $\theta_l$. Since the translation has order $m_0$ on the embedded torus, $\theta_l=2\pi n/m_0$ for an integer $n$ coprime to $m_0$ (for $m_0=1$, just an integer number of turns). If $|n|>1$, an interior pair is related by a rotation angle of absolute value $2\pi/m_0$. This is an integer multiple modulo $2\pi$ of the translation angle. The corresponding position on the same phase circle would therefore occur at a translate of $y_-$ by a multiple of $l$ and also at $y_+$, contradicting embedding. Hence $|n|=1$.

The actual azimuthal advance of the phase circle on $[y_-,y_+]$ at the lower endpoints is $\theta_l$ as a **lift**, since along each interior pair its azimuthal difference is the continuous relative angle starting from zero. The same advance holds on each translate. Thus the winding is $n=\pm1$ as claimed. The axis is disjoint from $S$ since $L$ is nowhere zero. As an unbounded line it also misses the enclosed compact solid, so the azimuthal winding homomorphism on $S$ factors through its longitude. Its value on the angular generator is a multiple of $M$ in the linking marking, proving $|M|=1$.

The constant rotation through $\theta_l$ preserves the field on $S$. It preserves the enclosed solid, and extends to the field on that solid by [Theorem Q](trace.md) applied to the two fields with identical trace. Finally a primitive phase advance in magnetic time shifts $y$ by a constant by the commuting angular coordinates. This shift preserves $L$, so is a multiple of $l$. Its order divides $m_0$, and its order is precisely the number of phase traversals for a primitive closed field line. This finishes Theorem T.

## 5. A common time shift on the whole filling

**Corollary 18. CLAIM.** Let $d$ be the number of phase traversals in part 3, say $d>1$. A generator of a spatial rotation group of order $d$ around the specified line agrees **on the whole filling** with a single fixed time of the normalized flow of $E=B/|B|^2$. Thus this group preserves the supplied filling, even in the closed constant-pressure case with arbitrary choice of other leaves. This assertion for all leaves concerns the subgroup of order $d$. It need not follow from part 3 alone for the larger group of order $m_0$.

Indeed in normalized time a primitive trajectory on a regular torus has common period $A_0$, the positive magnetic action by [F §1](axial-scale.md). This period works on the whole domain by continuity at the magnetic axis. On $S$ a single phase traversal takes normalized time $A_0/d$, since $F$ has a common profile. Thus the time-$A_0/d$ map agrees on $S$ with the rotation corresponding to the shift of $y$ in part 3, of order $d$. On the enclosed solid both maps have order $d$ and commute, since the rotation preserves the field there. Their quotient is a finite-order diffeomorphism fixing the boundary pointwise. It is identity. For example average a smooth metric over its finite cyclic group. The resulting isometry fixes every boundary tangent vector and the inward unit normal, so fixes a collar via the normal geodesics, and is identity throughout by connectedness. Now the analytic time map and the rigid rotation agree on an open set and are analytic as spatial maps on the full connected domain. They agree everywhere, so in particular this rotation maps that domain onto itself.

For two such selections of independent helicities, put $d_i$ for their respective counts. The subgroup of order $\operatorname{lcm}(d_1,d_2)$ in normalized time consists of actual rigid rotations of the filling. Indeed it is generated by the two time shifts. If the primitive orbit class in the common marking is $(p,q)$, the counts are $d_i=|M_i p-N_i q|$. This uses the ordinary degree of a linear phase in joint Boozer angles. For a common helicity the two counts agree.

## 6. A sign on the curvature of an orbit at the fold

**Corollary 19. CLAIM.** On the simple moving fold of §§2–3, orient time and field so that $\dot F>0$. Use $N,T,k,\kappa,d=k-\kappa$ of [Proposition 13 §2](envelope.md) for the level of $Q$ through the fold (here $d$ is the curvature difference). Write $\mathcal C$ for the ordinary Euclidean curvature of the magnetic line at that point. Then
$$
          \operatorname{sign}\frac{d\mathcal C}{dt}
                             =-\operatorname{sign}(k-\kappa).        \tag{2}
$$
This holds for the derivative along the magnetic line and also along the fold. In particular along the entire open fold the curvature is strictly monotone or constant, according to the transported sign of $d$ in Proposition 13 §2. The magnetic line has zero torsion at the fold.

To prove this take an intermediate $L$, use the two matching passages and the variation $W$ of §1. The magnetic derivatives differ, since $W=0$ at the fold while $W$ is a nontrivial Jacobi field. In the simultaneous parallel frame of Theorem S for this pair, the two scalar Wronskians of the normalized $K,W$ are strictly positive. Indeed their sum is one and their ratio positive by (1), since passage from the ordered pair $K,W$ to $Z_1,Z_2$ multiplies both Wronskians by the same nonzero determinant. The common frame for **two** is provided directly by Theorem S, without needing uniqueness of the axes. Thus at the fold the products $K_i\dot W_i$ are strictly positive for both components. The same products are obtained in magnetic time with unscaled positions as in §1. Write $H$ here for the symmetric normal Jacobi matrix of Theorem S (1). When $H$ has distinct eigenvalues, $(K\cdot H\dot W)/(K\cdot\dot W)$ lies strictly between them.

Use the notation of Proposition 13 with $u=L/r$, $b=\sqrt F$ (here $b$ denotes speed), $h^2=F-a^2=m^2+u^2$ on the fold, $P=\dot F/(2a^2)>0$, and $g=aP$ so $\nabla Q=gN$. Both $u,m$ are nonzero. Put
$$
      C=(mT+u e_\phi)/h,\quad n=(h N-a C)/b,\quad
      Z=(-u T+m e_\phi)/h .
$$
Here $n,Z$ are an orthonormal basis of the normal plane at the point, generally different from the parallel axes. Since $W$ vanishes and is always perpendicular to $B$ and $\nabla Q$, $\dot W$ is parallel to $Z$. In this basis $K=(r/h)(-a u/b,m)$. Also along the orbit at this instant $\dot N=\kappa(m T+u e_\phi)$ by $T a=d m$. The normal part of the force has direction $n$, with derivative perpendicular to $Z$ since $B$ and $N$ have this property. Thus torsion is zero.

Write $X=H_{nn}-H_{ZZ}$ and $Y=2H_{nZ}$ just in the following formulas. A direct substitution gives
$$
  X=X_0+\frac{P d}{a h^2}(b^2m^2-a^2u^2),\qquad
  Y=\frac{2P d b u m}{h^2},\qquad
  X_0=\frac{h^2}{b^2}\left(\frac{\dot g}{a}-g\kappa-\frac{3g^2}{b^2}\right).
$$
Indeed in the frame $N,T,e_\phi$ the Hessian of $Q$ has diagonal entries $(\dot g+P d m^2)/a,gk,g\kappa$, and the only off-diagonal entry is $Tg=-P d m$ between $N,T$. Subtract $3g^2 h^2/b^4$ in the $nn$ slot for the normal Jacobi matrix. Derivatives of rotational scalars depending on the meridional position agree along the fold and the line at this instant since $q_y=0$.

With $c=a u/(b m)$ the strict eigenvalue comparison reads
$$
                      (X+cY)^2<X^2+Y^2 .
$$
If $d=0$ this is impossible, so the matrix is scalar and $X_0=0$. Otherwise $Y\ne0$ and substitution gives $d X_0<0$. Finally $\mathcal C=g h/b^3$ and $\dot h/h=-a\kappa$ at the fold by Proposition 13 (6), so $X_0$ has the sign of the curvature derivative. This proves (2).

The two Jacobi components, strict comparison and logarithmic derivative have [exact internal coefficient checks](envelope_check.py) with [output](envelope_check.txt). Run from the repository root

    SW_MEM_GB=2 SW_THREADS=1 SW_TIMEOUT=300 swarm/sw run X314 swarm/X314/envelope_check.py

## 7. A restriction between distinct helicities

**Corollary 21. CLAIM.** For two selections satisfying Theorem T, let the common oriented primitive orbit class be $(p,q)$, with $q>0$ the longitude degree. Choose $M_1=M_2=1$ by changing signs of the phases if necessary. Put $d_i=|p-N_iq|$ and $g=\operatorname{lcm}(d_1,d_2)$. The number of repetitions of the angular profile on torus $i$ in $0\le\chi<2\pi$ must be divisible by $g/d_i$. In particular, if both profiles have least period $2\pi$ and $N_1\ne N_2$, necessarily
$$
                       q\in\{1,2\},\qquad N_1+N_2=2p/q .
$$
No such least-period assumption occurs in the main problem, where the integer line is primitive even if the waveform repeats.

Indeed $E=B/|B|^2$ has constant components in the joint angles, so its time-$A_0/g$ map advances the phase by $2\pi(p-N_i q)/g$. By Corollary 18 this is an actual spatial rotation preserving strength. Thus the shift of order $g/d_i$ is a period of the profile. The subgroup of its periods modulo $2\pi$ is finite because the profile is continuous and nonconstant, proving divisibility. With least periods $2\pi$ one has $d_1=d_2$, and for distinct $N_i$ this forces the displayed sum. Coprimality of $p,q$ gives the asserted denominator. The same proof with only one moving fold, of traversal count $d$, requires the repetition number on **any** other transverse angular torus of the filling to be divisible by $d/\gcd(d,|M p-N q|)$.
