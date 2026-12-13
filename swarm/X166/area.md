# Ten linear checks on a section include the order-three resonance

**X166 CLAIM.** This refines the **volume** estimate in [tracing §2B](tracing.md#2-what-it-takes-for-this-relaxation-to-give-a-nonzero-floor). The exclusion of return trace $-1$ arose when recovering an infinitesimal area law from a discrete return. The true symmetry direction has the area law without that inference. Keeping just ten weak moments of it suffices. This application requires a section disk of known inclusion for the volume bound, unlike the result for three isolated surfaces.

## A computable bound

Use a vacuum potential section $\phi=0$, units and notation as in [tracing](tracing.md). Let $z$ be normal coordinates there as in tracing §4, $D_a=\{|z|<a\}$ and $d\Psi=\Omega=\rho(z)\,dz_1 dz_2$ the section flux measure. Fix a nonnegative smooth bump $\chi$ supported in the open unit disk and positive on a smaller disk. With multi-indices $\beta$ of degree $0$ through $3$ put
$$
 q_\beta(z)=a\,\chi(z/a)(z/a)^\beta.
$$
At every start allow $a_{\rm trial}=Y+p$, with $p$ tangent to this section. Use $\ell_s=d(v\circ F_s)$ and $T=2\pi$. Define
$$
 L_a^2=
 \inf_p\ \frac{1}{\Psi(D_a)}\int_{D_a}
     \frac1{2T}\int_0^{2T}|\ell_s(Y+p)|^2\,ds\,d\Psi,
 \qquad
 \int_{D_a}dq_\beta(p)\,d\Psi=0\quad (|\beta|\le3).
 \tag{1}
$$
Allow $L^2$ vectors. This is an ordinary quadratic problem with ten linear equalities. For positive-definite local Gram matrix $H$ using time **average**, let $p_*$ be the unconstrained minimizer. Form the vector $m_\beta=\int dq_\beta(p_*)\,d\Psi$ and the matrix
$$
 C_{\beta\gamma}=\int dq_\beta H^{-1}dq_\gamma^T\,d\Psi.
$$
The increase of the normalized minimum is $m^T C^{-1}m/\Psi(D_a)$ by completing the square, as in [the helicity correction](target.md#2-why-the-correction-is-valid). The gradients are independent as functions, since a compactly supported constant is zero and the monomials are independent on the positive set of $\chi$.

If $D_a$ is contained in a section of a plasma filled by regular joint Boozer tori off its axis, then
$$
 E_{\rm vol,N}^2\ \ge\ \frac{2\pi G\,\Psi(D_a)}{|\mathcal V|} L_a^2 .
 \tag{2}
$$
Here $p_N=K_N-Y=(N-\iota)\partial_\theta$ is transverse to the flow and area preserving on the section with $\Omega=d\psi\wedge d\theta$. Integrated around each circle it annihilates the derivative of every single-valued function. Extend the $q_\beta$ by zero outside $D_a$. Thus $p_N$ is eligible for (1) when square integrable, and averaging its cost over the entire section gives (2) by the [one-section argument](prescreen.md#a-one-section-bound). In general truncate the trial correction $p_N$ to compact subintervals of regular flux values exhausting the open interval. It is square integrable on each such compact set and all ten integrals still vanish since whole circles were retained. Where it is cut off, the cost for $Y$ is uniformly bounded on this compact disk with finite observation time. The area of the omitted set in the disk tends to zero. Passing to the limit proves (2) also in this case. The inequality is automatic if the total cost is infinite.

## Uniform lower estimate

Take the same field, length and normal tube bounds as in tracing §2B, but allow **any compact subset of $(-2,2)$** for the return trace. Then for a uniform $c>0$ and all sufficiently small $a$,
$$
 L_a\ \ge\ c a^4.
 \tag{3}
$$
This holds even without a filling. Consequently (2) gives a fourth-order floor in a filled core with that disk and volume at most $C a^2$. The constants may depend on the fixed bounds and bump. No value for an engineering design is implied.

**Proof.** Suppose $L_a=o(a^4)$ on a countersequence. Extract the smooth limiting section and vacuum data as in [tracing §4](tracing.md#4-proof-of-b). The transverse Gram matrix on the axis from the two-turn interval has uniformly positive least eigenvalue along this subsequence by the curvature and elliptic-return argument in [§3](tracing.md#recovering-a-vector-field). This did not use the order-three exclusion. In fact the interval $[0,T]$ alone spans on the axis, since an annihilated vector there would by real analyticity be annihilated on $[0,2T]$. The larger interval is useful for overlapping the observations.

Let $K_0=Y+p_*$ on the initial section. Its coefficients converge smoothly. By the same rescaled polynomial norm argument as tracing (5), in the limit
$$
 \ell_s K_0=O_5 \qquad(0\le s\le2T)
 \tag{4}
$$
in transverse variables. Here $O_j$ denotes order at least $j$. Indeed the unconstrained mean square is no greater than the constrained one, and the remainder is uniformly $O(a^5)$. The coefficient bound holds in time $L^2$, hence the limiting coefficients vanish at every time by continuity.

A feasible sequence within $o(a^8)$ of the squared minimum has RMS distance $o(a^4)$ from $p_*$ by the positive Gram bound. Since $dq_\beta$ are uniformly bounded, $\int dq_\beta(p_*)\,d\Psi=o(a^4)\Psi(D_a)$. Integrate by parts and change variables $z=a\zeta$ to get
$$
 \int \chi(\zeta)\,\zeta^\beta
   \big[\operatorname{div}_\Omega p_*\big](a\zeta)\,\rho(a\zeta)\,d^2\zeta=o(a^3).
$$
The Gram matrix of monomials through degree three with weight $\chi(\zeta)\rho(a\zeta)$ is uniformly invertible. Taylor expansion with a uniform $O(a^4)$ remainder proves $\operatorname{div}_\Omega p_*=O_4$ in the limit. This is the infinitesimal area law required at P5.

For clarity, transport the limiting $K_0$ by $F_s$ from the starting section. Its transverse jets through degree four are periodic. Indeed the difference between the transported vector after time $T$ and $K_0$ at the destination lies in $\ker d\phi$. Applying every $\ell_t$ for $0\le t\le T$ gives $O_5$ by (4) at $t+T$ and $t$, including composition with the return. The spanning property on that interval gives the assertion. Hence the transported jets define a smooth periodic vector jet $K$ with $d\phi(K)=1$, $[Y,K]=O_5$, $Kv=O_5$. The transported jets match at all longitudinal derivatives since the ODE is periodic. The same holds for $Kv_s=O_5$ at every fixed time by transport. The absence of an eigenvalue one forces $K$ tangent to the axis there.

Thus all hypotheses for [the periodic disk construction](tracing.md#a-periodic-disk-through-degree-four) hold. In particular $W=Y-K$ on the initial section is $-p_*$ and has divergence $O_4$, now irrespective of whether $3\nu$ is an integer. The time-$T$ return of $K$ agrees with identity through degree four by the two independent strength coordinates as in tracing §3. The time-$T$ map of $W$ therefore agrees with the magnetic return through degree four, and $W_1$ is conjugate to a nonzero rotation generator. The remaining autonomous Hamiltonian normalization divides by nonzero multiples of $\nu$, with no discrete resonance condition. The same particular vacuum P5 contradiction proves (3).

The ten checks do not constrain the rotation number. Combine them with the flux moment only on domains where both arguments apply, using the joint Gram formula and consistent time and area normalization.

