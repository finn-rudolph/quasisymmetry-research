# The place of the vacuum theorem (N)

## Dependencies checked

**ACCEPTED for the force-free implication.** None of its arrows needs [the vacuum non-ellipticity theorem (N)](../../lean/statements/N.md#L15).

* The regular forms, extension and rank split use smooth MHS identities and the angular action. [S6 Appendix B](../../rounds/R22/strategy/strategy.tex#L648) adapts a closed-line calculation from X140, deriving the bracket and moment constraints with variable current. [X156](../X156/moments.md#L5) rederives the companion moment for this system. [X154](../X154/zero_hessian.md#L52) compares some jets with an explicit circular vacuum model. These are geometric calculations. They do not invoke vacuum non-ellipticity, vacuum shell rigidity or the classification of vacuum fields.
* The regular definite disk supplies the MHS hierarchy by direct embedding. The relevant X28, X85, X87 and X151–X161 inputs concern local equations with real profile constants. For instance [X85](../X85/constant_curvature.md) proves the constant-curvature conclusion with unrestricted profiles. Analogous vacuum calculations exist but (N) would only address a vacuum **pair along a closed curve**. The algebraic result called [Theorem N in X152](../X152/ordinaryfirst.md) is a different local result about ordinary places with first transport. No use of the vacuum theorem is encoded by that letter, by a reduced equation $N$ or by the angular integer $N$.
* The [older vacuum shell proof](../X140/REVIEW.md#L184) has a separate path using (N). The present implication starts with a full angular filling, so its vacuum specialization does not give that shell theorem.

One can recover the full azimuthal conclusion in vacuum immediately **after** the rotation conclusion. The rotation line misses the filled solid because its generator is free there. For the direct implication below even the bare rotation conclusion suffices. The core circle misses the rotation line, so a small enough subsolid misses it by compactness. On any such compact interior subsolid subtract $c\nabla\phi$ about this line, matching the period of $B^\flat$ around the axis circle. This period of $d\phi$ is $\pm2\pi$. The difference is globally a gradient by the first homology of the solid, harmonic by divergence, with zero normal derivative since the boundary is an invariant magnetic torus. Integration by parts gives zero gradient. The same $c$ works for all subsolids.

## Does the pressure-unrestricted theorem imply (N)?

**Yes. CLAIM, internally checked alternative proofs of an already known conclusion.** First obtain the angular filling in the stated smooth-field, $C^1$-symmetry version of (N). There are then two endings. The first uses the pressure-unrestricted rotation theorem directly. The second needs only its particular P5 inputs. No smooth Boozer coordinates or angular filling need be given in (N).

Suppose a pair as in [(N)](../../lean/statements/N.md#L15) has a definite transverse form at one point. Write $\alpha=B^\flat$, $F=|B|^2$, $G=BF$, $Z=B\times\nabla F$. The core is a smooth orbit by the ODE for the nowhere-zero smooth field. On a tube $d\Psi=\iota_u\iota_B\Omega$ has a $C^2$ primitive since the form is closed by divergence and commutation and its period on the core vanishes. Then $B\Psi=u\Psi=0$ and $d\Psi=0$ on the core. The Hessian there descends to the transverse quotient and is transported by $B$, hence definite everywhere along the core.

Cartan gives $\mathcal L_u\alpha=0$ by closedness and $\alpha(u)=1$. Commutation yields $uF=uG=0$. On the core $u$ is parallel to $B$ and nonzero, hence $G=0$ there. At a curved point, vacuum acceleration gives $\nabla F=2F k N_f\ne0$. The vector $Z$ is nonzero normal and
$$
 Z\Psi=F\,uF-\alpha(u)BF=-G,\qquad
 dG(Z)=-\operatorname{Hess}\Psi(Z,Z)\ne0
$$
at that point for the second equality. Thus $\alpha,dF,dG$ are independent there, since the first two are independent and kill $Z$. On a neighborhood the three pairings $(1,0,0)$ determine $u$ by a smooth invertible linear system. Pushforward by the smooth $B$ flow extends this regularity around the core. Consequently $\Psi$ is smooth on a smaller tube. This step avoids assuming higher derivatives of the given $u$.

The signed definite primitive gives smooth compact tori there. Explicitly, in the normal bundle Taylor integration writes the signed difference as a positive quadratic form in the normal variable with a smooth positive matrix depending on that variable and the core point. Multiplying the variable by the positive matrix square root is a smooth fiberwise coordinate change near the zero section. By compactness it gives whole small circle bundles and hence nested tori. Opposite rays at the curved point give different strengths on each.

For label $s=\Psi$, use the closed coframe of [the audit §1](audit.md#1-action-current-and-resonance), taking the signed orientation induced by this label. Its two pairings on $u$ are both one. Thus $u$ is a constant vector on each period torus. The direction is rational since $uF=0$ and $F$ varies. Continuity makes the primitive winding fixed. The strength descends to the complementary primitive angle since its fibers are exactly the $u$ circles. Reversing the label for an outward convention just changes the sign of the second form. This is the full angular hypothesis.

### Direct ending

1. Apply the pressure-unrestricted rotation theorem with $p$ constant and then the Neumann argument above. In cylindrical coordinates about the rotation line, $B=c\nabla\phi=(c/R)e_\phi$, $F=c^2/R^2$, $c\ne0$, $R>0$.
2. Since $uF=0$, $u_R=0$, so $d\Psi=(B\times u)^\flat=(c/R)u_z\,dR$.
3. At a core point $d\Psi=0$. Differentiating gives $\operatorname{Hess}\Psi=d((c/R)u_z)\otimes dR$ there, of rank at most one even before restriction to the normal plane. This contradicts definiteness.

### Independent ending from the particular P5 equations

This route needs none of the degenerate-rank tests, the transported-pair theorems, the continuation theorems or X162. The least period of $u$ is the integral of $\alpha$ on its oriented primitive winding since $\alpha(u)=1$. It is constant across the tori by $d\alpha=0$ and homology. Rescale by the period divided by $2\pi$ to obtain $K$ and rescale $\Psi$ accordingly. This action is free also on the core. Indeed the return on a meridional section has finite order by the common period and nonzero core speed. At the curved point its derivative fixes the nonzero restricted $dF$, so the finite return is identity by the orientation and averaging argument of [§2](audit.md#2-the-core-and-the-two-singular-ranks). The nearby least period therefore equals the core period. Invariance now gives $k>0$ everywhere on the axis.

Apply the [definite disk construction](audit.md#3-the-definite-case-and-all-rational-plateaus). Here $n\ne0$, $I=0$ by Stokes on the contractible meridian and $R\beta=0$ by closedness. Mean gauge gives $\beta=0$. In particular all hypotheses for [X151's particular P5 classification with X153](../X151/REVIEW.md#L180) hold, and $I_2=0$. The first moving family would require $F_4=-\omega(2\omega^2(A^2-1)+3A)=0$ with $A>1$, $\omega\ne0$. The second requires $I_2/\omega=A+r>0$ at its certified real root, up to the simultaneous sign reversal. Both fail. Alternatively the first two exact checks of [check5.py](check5.py) suffice for these parameters. The constant-curvature theorem in [X85](../X85/constant_curvature.md) now gives constant tilt and torsion. Closure forces $\tau=0$ and Riccati becomes
$$
 n\big(k^{-2}+k^2(1+\sigma^2)\big)=0 ,
$$
impossible over the reals. This recovers (N) without the old vacuum proof.
