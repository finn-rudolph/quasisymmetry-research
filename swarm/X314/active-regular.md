# An active pressure and a regular family of projected trajectories

**CLAIM. Proposition 11.** Suppose a rotation $R$ preserves total pressure $Q=p+|B|^2/2$ on any open subset of the analytic filling, and some magnetic line is nonclosed. Let $S$ be a transverse angular QS torus of finite transform and nonconstant strength, with $p'\ne0$ at its label. If $[R,B]$ is not identically zero then there is a critical strength time at which $R$ is tangent **on the whole phase circle**, and on that circle every orbit with $[R,B]\ne0$ has a simple zero of $Rs$ in magnetic time. Finitely many orbits have $[R,B]=0$.

This eliminates the possibility of a meridional family of rank two everywhere after removing the stops in its orbit parameter. It does not exclude critical-time folds. We use both the angular hypotheses and the global continuation inside the solid. Rotation of the domain is not assumed.

## 1. Removing stops of the orbit parameter

Use [Proposition 3](rational-rotation.md), [Lemma 2](point-fold.md) and [Theorem L §§1–2](stationary.md) for notation. Take $\ell=L|_S=1$ by choice of units and orientation of the rotation, $L=B\cdot R$. By A and Proposition 3 we may assume a rational direction, a finite nonempty family of exceptional orbits $D=[R,B]=0$, and $Y=\beta R$ on them with $\beta\ne0$, for $Y=\partial_y$ in the angular parametrization. Finiteness follows from analyticity on $S$, since active pressure gives an analytic surface and vanishing propagates on orbits. Let $P$ denote a single phase period in magnetic time, including a possible constant shift in $y$, and $T$ a common full orbit period, a positive integer multiple of $P$. The supplied angular parameter $y$ has period $2\pi$. Write $v=\dot q$, $q=(r,z)$ in the meridional plane.

At a common regular time $t_0$ when $v$ also has nonzero tangential component along the $Q$-contour on every exceptional orbit, use (2) of L. The same proof applies to active pressure. For local contour parameter $\alpha$, set
$$
   Y=\beta R+kW,\quad k=\alpha_y,\quad B\cdot W=0,\qquad
   K=R-B/F,\quad G=W^2,\quad C=R\cdot W,\quad S_*=K^2,\quad
   U=-\det(B,W,R)=r\det(v,q_\alpha).
$$
Here $F=B^2$ on the angular selection. We retain the constant $h_*$ defined by $\nabla s=h_* B\times Y$ on this torus. Thus $Rs=-h_* kU$. With $J=c(y)B-h_*p'Y$, let
$$
   w=(c+h_* L'\beta)/k,\qquad
   j=h_* L'+\Gamma/F,\qquad \Gamma=h_*p'\ne0 .
$$
Lemma 2 gives
$$
 \frac{D}{k}=h_* L' B\times W+w B\times R-h_*p' W\times R,\qquad
 \dot U/F=j(\beta C+kG)+w(\beta S_*+k C).                            \tag{1}
$$
In particular $w$ has a finite limit at an exceptional orbit by the second formula at $t_0$, since $S_*>0$ on this orbit. The limit of $D/k$ is nonzero at $t_0$ by its pairing with $B$, equal to $\Gamma U$, and everywhere on that orbit by transport. At a zero of $U$ this limiting vector is normal to $S$, by (1) or its pairings with $B,Y$. Hence $\dot U\ne0$ by differentiating $Rs=-h_* k U$ in time and taking the limit.

On ordinary orbits all zeros of $Rs$ are simple in time and must occur at critical strength times by Proposition 3. Thus in the regularized parameter $\alpha$ any zero of $U$ is simple, also at exceptional orbits, and lies at a critical time by nearby continuation. At a fixed such time this zero condition is open and closed around the parameter circle, using local parameters of the above type near the exceptional orbits, and the isolated list of critical times. This proves the claimed conclusion unless the regularized $U$ is **nowhere zero**. We suppose the latter and derive a contradiction.

## 2. A global scalar parameter

Consider the signed area
$$
               A=\epsilon\int_0^T r\dot z\,dt,\qquad \epsilon=\pm1 .
$$
It is constant on a given orbit. In any regularized parameter its derivative is $-\epsilon\int_0^T U/r\,dt$, which is nonzero since $U$ never vanishes. This includes the limits at a stop. Here meridional initial data in the contour coordinate and their evolutions depend analytically on that coordinate. At an exceptional orbit this follows from the launch at $t_0$ and Newton uniqueness as in L §2. Away from the exceptional orbits the $t_0$ phase circle is a regular analytic strength contour on $S$ and projection to the meridional contour is regular. Identities at stopped values are obtained by analytic continuation from nearby data, including time periodicity.

Consequently $q=q(t,A)$ is a single analytic family for the whole interval of $A$ attained on $S$, including both endpoints. In detail the local representations as a function of one scalar on open intervals agree on overlaps along the $y$-circle, since a local arc has infinitely many values accumulating in the overlap even at a reversal. Continuing along the circle and using uniqueness on overlapping real intervals proves the assertion. Write $A=A(y)$ on the phase section. It is nonconstant since $A_y$ is nonzero away from the finite exceptional set. Its range is $[A_-,A_+]$ with $A_-<A_+$.

On this family, $q(t+P,A)=q(t,A)$ since the label is unchanged by a phase return. Furthermore the physical azimuth is
$$
                        \phi(t,y)=\beta y+\Psi(t,A(y)) .             \tag{2}
$$
In fact $\phi_y=\beta-v\cdot q_A\,A_y$ by $\ell=1$ and the covariant pairing, so integrate in the scalar $A$. Also $\Psi_t=1/r^2$ and $\Psi(t+P,A)-\Psi(t,A)$ is constant modulo $2\pi$ by the constant shift at phase return. The number $\beta$ is an integer by (2), and $|\beta|=1$. Otherwise $A(y+2\pi/|\beta|)-A(y)$ has a zero by its mean, contradicting injectivity on the phase circle. Orient $y$ for $\beta=1$ in the geometric arguments below.

## 3. The return map gives a bound independent of $A$

Use $A$ itself as $\alpha$ in (1). Set
$$
                  H=G S_*-C^2=U^2/F>0 .
$$
There is an interval of values covered from opposite directions, with $k_1,k_2$ of opposite signs. On those passes (1) implies
$$
         jG+b_0 C+e S_*=0,\qquad
 b_0=\frac{k_1w_1-k_2w_2}{k_1-k_2},\qquad
                    e=\beta\frac{w_1-w_2}{k_1-k_2}.                \tag{3}
$$
Quantities $b_0,e$ are constant on the orbit at fixed $A$.

At any critical time $t_*$ of the common profile,
$$
                            e=\Gamma G(t_*,A).                      \tag{4}
$$
Here is a flat metric proof valid even for a degenerate critical point. Adjoin a free rotation angle $\zeta$ as in L §3, using the gauge $B\cdot W=0$, action time $d\tau=F dt$ and $\sigma=\tau+\zeta$. These coordinates are nonsingular by $U\ne0$. At fixed $\sigma$, the columns in $A,\zeta$ are $W,K$. The metric has the form
$$
 h^2 d\sigma^2+g_{ab}\,dx^a dx^b,\qquad
 h=1/\sqrt F=h(\sigma-\zeta),\quad (x^1,x^2)=(A,\zeta),\qquad
 g=\begin{pmatrix}G&C\\C&S_*\end{pmatrix}.
$$
With primes in $\tau$ and $\nabla_g^2$ on the two-dimensional slice, flatness gives
$$
           g''=(h'/h)g'+\tfrac12 g'g^{-1}g'-2h\nabla_g^2 h .
$$
For instance, the coordinate second fundamental form for the unit $\sigma$ direction with sign $\partial_a n\cdot\mathcal X_b$ is $g'/(2h)$. Differentiate it in $\sigma$ using $\partial_\sigma n=-\nabla_g h$. Contract this equation with the matrix $M$ of entries $j,b_0/2,e$ from (3). We have $M:g=0$, $M:g'=O(h')$, and therefore $M:(g'g^{-1}g')=O(h')$ by Cayley–Hamilton in dimension two. Also $\nabla_g^2 h=h'' d\zeta^2+O(h')$. Differentiating $M:g=0$ twice using $j=h_* L'+\Gamma h^2$ now gives $2h(\Gamma G-e)h''=O(h')$. Nonconstancy and analyticity of $h$ give (4).

Next linearize the actual flow on each of the two branches. Write $\sigma_1$ for the shift in the $y$ component of the variational return in time $T$ per unit of $ds$, modulo the direction of $B$. It is independent of the orbit by straight angles, since $Y$ is a fixed angular generator and the period return of the straight flow has a common direction derivative. A change to fixed magnetic time adds only the flow direction.

Use the periodic basis $(B,R,W)$, identifying the two passes by rotation. It is periodic because the meridional family returns in time $T$ and the azimuthal advance in that time is constant. The matrix $A_0$ transporting this basis is the derivative of the local rotational extension of the trace, obtained using the $t,\zeta,A$ chart. Write $A_i$ for the actual field derivative on pass $i$. They agree on $B,Y_i$ so $A_i-A_0=V_i\otimes ds_i$. Their difference on $R$ is $D_i$. Hence (1) gives
$$
             V_i\cdot B=-p',\qquad V_i\cdot R=L',\qquad
                         V_i\cdot W=-w_i/h_* .
$$
A true variation with $ds_i=1$ keeps that value along the orbit. Its moving-basis coefficients have derivative given by the coefficients of $V_i$ in that basis. Taking the two components modulo $B$ and integrating therefore gives
$$
 \int_0^T
   \begin{pmatrix}G&C\\C&S_*\end{pmatrix}^{-1}
            \binom{-w_i}{j}\,dt
                  =h_*\sigma_1\binom{k_i}{\beta},
$$
where the component order is $W,R$. Subtract the first rows and use (3), (4). We obtain
$$
        G(t_*,A)\int_0^T \frac{S_*}{H}\,dt=-\frac{\beta\sigma_1}{p'}.
                                                                    \tag{5}
$$
In particular this expression is positive and constant. The identity continues analytically over the full interval of $A$. Its left side is invariant under reparametrizing the family, since $W$ scales by the parameter derivative. It will prevent loss of immersion even beyond the interval.

## 4. Which side lies in the solid

Let $V$ be the compact solid bounded by $S$. We give the geometric argument in some detail because a single meridional projection of $S$ need not be embedded. In the abstract coordinates $(t\bmod P,A,\phi\bmod 2\pi)$ define
$$
       \Pi(t,A,\phi)=(q(t,A),\phi),\qquad
       f(t,A,\phi)=A-A\big(\phi-\Psi(t,A)\big).
$$
On the right $A(\cdot)$ is the periodic orbit label on the section. The formulas are well-defined since the phase period changes $\Psi$ by a shift preserving that label. The zero surface of $f$ maps injectively onto $S$ by (2). The map $\Pi$ is a local diffeomorphism and $df\ne0$ on the zero surface (use the $\phi$ component if the derivative of the label is nonzero). Choose the sign $\epsilon$ of the area so the $f<0$ side is locally inside $V$ along this connected boundary.

On the zero surface a section $\phi=\mathrm{const}$ is a single simple loop projecting with degree one in absolute value to $t\bmod P$. Indeed the azimuth is a submersion on $S$ since $B\phi>0$, and its degree on a phase circle is one. The fibers are connected because for a fibration of a connected torus over a circle the number of fiber components is the index of the induced image in the fundamental group of the circle (or follow the cyclic permutation of the components by the return map). The degree assertion is the intersection with a phase circle, equivalently eliminate the $y$ degree using (2). Thus this is a simple essential loop in the cylinder $(t,A)$ and its image under $q$ is a simple plane curve. Consequently every immersed plane curve $t\mapsto q(t,A)$ over one phase period has tangent turning number of magnitude one. To justify this, a smooth simple essential loop of a cylinder is regularly homotopic to a constant-height circle. For a direct tangent argument map the cylinder by polar coordinates to the punctured plane. There the loop has tangent turning equal to its winding about the origin, by the plane turning theorem. Thus its tangent has zero relative winding in the cylinder frame, as on a constant-height circle. The nonsingular differential $dq$ along homotopic loops preserves this comparison of directions. The image of the section has turning of absolute value one, proving the assertion. This argument allows self-intersections of $q(t,A)$.

We claim every point of the indicated closed parameter strip with $f<0$ maps into the **interior** of $V$. If not there must be a point with $f<0$ mapping to $S$ by increasing $A$ at fixed $t,\phi$ up to the first $f=0$. Such extra contacts stay a positive distance from $f=0$ by compactness, local invertibility and the chosen side there. Take one of greatest $A$. For slightly larger $A$ nearby on this side the image is in the interior, by the same increasing-$A$ argument. Hence at the contact the directions $R$ and $v$ are tangent to $S$, by variation in $\phi,t$. The meridional velocity there and the projected velocity of the actual boundary line are parallel and have equal nonzero magnitude. Indeed the continued family satisfies the same local Newton equation and $Q=p_S+F(t)/2$ at contact. To see the matching of germs, on a neighborhood of the zero surface in these parameters the identities hold by rotation from the ordinary arcs of $S$, with agreement at exceptional orbits by analyticity. For fixed $t,\phi$ continue the identities along $A$ through the interior up to the contact. Equivalently continue in a connected open region of the preimage of the analytic domain. Angular multivaluedness of a meridional germ on different rotation arcs causes no problem here.

By uniqueness for the meridional Newton equation, the two projected trajectories now agree after a time shift, possibly reversing time. The local equality extends to the full curves by analyticity in time. Reversal is impossible because the turning number is common and nonzero. Thus signed areas agree, so the two labels coincide. A repetition of the same velocity and point in less than a phase period would give a smaller period by the same argument. The turning number would have absolute value at least two (a nonconstant periodic analytic curve has a primitive period). Thus the contact has the same $t\bmod P$ and the same $A$ as the boundary point, forcing $f=0$. This contradiction proves the claim.

In particular at $A=A_-$ every complete rotation circle over the projected trajectory lies in $V$, with possible tangencies at $f=0$. The family extends analytically a little past $A_-$ and for $A<A_-$ close by, these circles are strictly in the interior by compactness and the local side at $f=0$. Its Newton and profile identities hold there by the same continuation.

## 5. Continuing below the least area

Continue in decreasing $A$ as long as all these complete rotation circles stay in the interior and $U$ remains nonzero. Here $Q$ has a single-valued meridional germ around each projected orbit. We retain the meridional equation, $F(t)$, the signed area parameter, periodicity and (5) by analyticity. In particular $|\dot q|^2=F(t)-1/r^2$. The interval is bounded below because $Q$ and the radius are bounded on $V$, and speed and period are bounded. The rotation line is disjoint from $V$ by Proposition 3.

Approach the lower endpoint along a sequence. Take $t_*=0$ at a critical time. Use the variation in $A$, multiplied at each orbit by a positive constant so that $G(0)=1$. Denote this rescaled variation by subscript $\alpha$ and use the corresponding $W,U$. At $t=0$,
$$
    W^2=|q_\alpha|^2+r^2 (v\cdot q_\alpha)^2=1 .
$$
The initial $q_\alpha$ are bounded. Also $|v(0)|$ is bounded below. If $F-F(0)$ has order $m$ there, all derivatives in space of $Q$ of orders one through $m-1$ vanish at the corresponding points, by the nonsingular $(t,\alpha)$ parametrization. Thus $D^m Q[v,\ldots,v]=F^{(m)}(0)/2$ in the meridional plane. Bounded derivatives on the compact solid prove the bound.

Initial $v_\alpha$ are bounded too. The scalar $v\cdot v_\alpha=r_\alpha/r^3$ is bounded. If $|v_\alpha|$ diverged, divide the meridional variation by this norm and pass to a subsequence of orbits and variations by compactness and ordinary differential equation dependence on the compact time interval. The limiting Newton variation would start at zero displacement with nonzero velocity derivative perpendicular to the nonzero initial velocity. The corresponding rescaled $U$ would have a simple zero at zero, impossible since the original $U$ never changes sign. In using compactness here the analytic equation is available through the whole limit, since complete rotation circles stay in $V$ in the limit and the analytic domain contains $V$ in its interior.

We can now pass to a limiting orbit and variation with $G(0)=1$. There is **no** zero of the limiting $U$. Indeed by (5) and Fatou's lemma
$$
         \int_0^T r^2 |v|^2/U^2\,dt<\infty
$$
in the limit, using $S_*/H=r^2 |v|^2/U^2$. More precisely apply Fatou to the nonnegative integrands, which diverge at each zero with nonzero limiting speed. The analytic limiting $U$ cannot be identically zero because $|v(0)|>0$. At an isolated zero it would have order at least two by fixed sign. Even a simultaneous stop of $v$ cannot allow integrability since such a stop is simple by Newton uniqueness (the limit is not constant). This proves the assertion and retains the nonzero turning number.

The limit cannot touch $S$. At a contact both $R$ and $v$ are tangent, so the argument in §4 forces its area to belong to $[A_-,A_+]$, impossible. All its rotation circles are therefore in the interior. Finally the family continues analytically through this limit. Choose a regular time with nonzero tangential component of $v$ along the $Q$-contour, possible by the vertical velocity argument in L §2 since $v$ never vanishes. Initial position on this contour determines velocity analytically on the chosen branch. Integrate the Newton equation from this analytic curve of data. All profile and period identities continue by accumulation of nearby data (they are distinct by signed area). Its parameter derivative is a nonzero multiple of the limiting variation, since $q_\alpha$ at the chosen time is tangent to the contour and independent of $v$, and the velocity derivative is determined by the two speed equations. Thus its area derivative is nonzero by the integral of $U/r$ of fixed sign. Inverting gives the analytic continuation in $A$, agreeing on the overlap by the same local determination of data. More explicitly the new branch and the old one agree at infinitely many interior $A$ and coincide locally there by inversion on the contour, hence on the connected overlap.

This contradicts maximality of the interval. Proposition 11 follows.
