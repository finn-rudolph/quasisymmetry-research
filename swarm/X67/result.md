# X67 · Closure at finite \(W\)

**A spatially closed elliptic axis can pass the six endpoint tests, the ordinary level-four mean, and the pointwise reality bound simultaneously.** The examples have \(W_0=6,\ h_F=-191/256\) and nowhere-zero quadrupole. Their Euclidean vacuum potentials satisfy all of level three and the \(W\) equations of level four. The remaining fourth-level scalar \(\Xi_4\) varies around the axis. Its second Fourier harmonic gives the obstruction missed by the tests. **(N) and (R4) remain open.**

## Results and evidence

1. **Closed embedded examples for every sufficiently large field-period count \(N\).** Evidence level **CLAIM**, with a complete analytic proof and exact, internally checked algebraic certificates. Write \(r=\Xi_4-h_{FFF}\). The constructed axes satisfy
   \[
   {\cal H}_\Gamma=1,\qquad D{\cal H}_\Gamma[0,r]=0,\qquad
   h_{FFF}=\langle\Xi_4\rangle>\Xi_4^{\min}(s)\quad\text{for all }s .
   \]
   The endpoint variation has three angular and three translational components. All period and sign identities following from (L2), (I) and (II), including (S4.1), hold. The geometric symmetry group is exactly \(C_N\). The examples have positive torsion and no reversing half-turn. For every specified nonzero constant pair \((\alpha,\beta)\) a family also passes the six tests with the insertion \([\alpha r,\beta r]\). Another family passes all six tests against \(\xi(\gamma)\cdot n\) for Euclidean Killing fields \(\xi\), with the same mean and strict bound. Each assertion concerns its own choice of six tests. Spatial dilation and reflection give the obstruction at either sign and every nonzero magnitude of \(W_0\). [Proof and certificate](mean_and_endpoint.md)
2. **Ordinary closure has full differential rank six at every positive-curvature closed curve.** Evidence level **CLAIM**, direct geometric proof. For a variation \((u,v)\) the infinitesimal spatial motion is the integral of \((U,\gamma\times U)\) with \(U=u b+vT\). A Killing field annihilating both slots must equal \(f n\) on the axis, where its tangential Killing equation gives \(f=0\). On variations repeated on the \(N\) cells of the examples, the six rows reduce to the two derivatives of rotation angle and screw pitch. This explains exactly where the loss of rank occurs in this construction. [Endpoint differential and zero-pitch shooting](endpoint_test.md)
3. **The signed projection has no regular first-power certificate from any finite number of flow prolongations.** Evidence level **CLAIM** for the deduction, **exact** for the algebra. At a real nonsymmetric helical equilibrium, with every constant fixed, one spatially resonant mode annihilates \(d(X^j\Xi_4)\) for **all** \(j\ge0\), yet \(d\mathcal R\) on it is nonzero. This rules out a local identity \(\mathcal R=c_0 r+\sum_{j=1}^m c_j X^j\Xi_4\) with regular \(C^1\) coefficients there. The same mode satisfies the entire linearized level-four system and is obstructed at second order. On the actual closed examples, the \(C^m\) defect of \(r\) is \(O(\epsilon^2)\) for each fixed \(m\), while the projection defect is at least \(c|\epsilon|\). Separately, at X64's rational helical constants, real states with \(\mathcal R\ne0\) satisfy the first six zero prolongations exactly, or the first five when \(h_{FFF}\) is also fixed to its helical value. [Proof](projection.md) · [Rational determinants](projection_rank.txt)
4. **No finite list of Maxwell pressure force and torque coefficients repairs these tests.** Evidence level **CLAIM**, complete geometric proof. On the proposed tori \(|\psi(F,G)|=\rho^2\), the missing degree-three scalar enters the pressure leakage at order \(\rho^4\) as a multiple of \(\oint(F-1)^3\,dF=0\) at each \(\chi\). For any prescribed finite radial order one can choose higher multipoles of an actual analytic vacuum potential on the same axis so that all six integrated pressure balances hold through that order. The construction uses the nonround leading section and two independent cyclically invariant moments. The tori retain pointwise leakage. In the translation quotient the lost cap torque is \(D\times K_S\), with \(D\) the displacement and \(K_S\) the cut stress force. It detects the helical translation already at leading order. [Leakage identity, multipole construction and quotient control](stress.md)

The calculations are over the rationals and a specified real algebraic extension. The degree-ten helical control is specified by an isolated real root. Both first-harmonic numerators vanish exactly in its number field. The nonzero reduction of the second harmonic certifies nonvanishing at that root by irreducibility and checked denominators. This is an exact nonvanishing certificate for a real datum. Independent referee review is pending. [Exact transcript](mean_witness.txt)

## Scope of the negative

Of the hypotheses in the statement of (N), the examples have a real analytic Euclidean vacuum field, a closed embedded unit-speed magnetic axis, and \(W_0\ne0\). The elliptic sign is already present in the linear \(H\) equation. The analytic model functions \(h,w\) fit the jets specified above. Full functional dependence \(H=h(F,G)\) near the axis fails at transverse degree three. Thus these examples decide the proposed finite tests while leaving the exact-germ hypothesis open. [Statement of (N)](../../statements/N_closed_axis.md)

The free constant in the last scalar is \(h_{FFF}\). If linear weighted integrations of its completed square alone are to eliminate it, the effective weight must have zero mean. A nonnegative weight with zero mean vanishes. Our counterexamples also cover fixing \(h_{FFF}\) first by the ordinary mean and imposing the six signed moments afterwards. They satisfy the lower flow pointwise, so projecting those equations gives no further restrictions.

The actual missing condition is equality of one \(h_{FFF}\) at **every** axis point. For the examples it already fails at the second harmonic. This leaves room for other nonlinear combinations of level four and closure, for a certificate involving a power of \(\mathcal R\), and for several independent choices of endpoint insertion used simultaneously. The pressure-moment theorem allows the higher field multipoles to vary and realizes each finite prescription. Exact magnetic tangency or convergence of one infinite prescription would require additional arguments.

The planar and quadrupole-free controls retain their previous conclusions. On X31's \(Q=0\) axis, \(A\) is constant, \(\tau=w/\kappa^2\) and \(\mathcal R=3A\tau\kappa'\) is nonzero somewhere. Its unreduced fourth-level equation would require \(h_{FFF}=11h_F+W_0^2/(16\kappa^4)\), which varies with curvature. Here \(Q\) stays away from zero and the \(N\)-fold motion closes in \(\mathbb R^3\) by a genuine rotation with zero pitch. The Killing helix on the translation quotient has nonzero displacement. These cases distinguish spatial closure, profile constancy and pointwise magnetic tangency.

## Reproduction

Run from the repository root. Each script fits the lane's 2 GB limit. The final command includes the second-harmonic check directly in the four unreduced Bishop polynomials. All five checks finished successfully.

~~~sh
SW_MEM_GB=2 swarm/sw run X67 swarm/X67/projection_rank.py
SW_MEM_GB=2 swarm/sw run X67 swarm/X67/closed_flow.py
SW_MEM_GB=2 swarm/sw run X67 swarm/X67/resonant_symbol.py
SW_MEM_GB=2 swarm/sw run X67 swarm/X67/endpoint_witness.py
SW_MEM_GB=2 swarm/sw run X67 swarm/X67/mean_witness.py
~~~

The rational reversible family gives a shorter construction when only the flow and the one-sided square bound are required. It also provides a second calculation of the spatial resonance from the unreduced equations. [Reversible construction](closed_axes.md) · [Reduced calculation](closed_flow.txt) · [Unreduced calculation](resonant_symbol.txt)

The SHA-256 of X64's input `r4_exact.json` is `79cc4a24b947423b2af5e1056be39137225c76d1a79dba06365e3ece6fbd7a7b`. The SHA-256 of `mean_witness.txt` is `0aa3b7668f289184d718141c37576f143a8f6508ad387b438933c181e2e26124`.

## Open work

There are no unfinished runs or pending cluster requests. The three proposed mechanisms have the obstructions above. A full proof of (N), or a spatially closed trajectory on which the pointwise last scalar is constant, would go beyond them.

* For (R4), the nonsymmetric helical control identifies a real exceptional set on which the *whole* linearized hierarchy through level four has a spatially resonant mode. I would first test whether its second harmonic can ever vanish as both dimensionless helical shape parameters vary. The calculation here excludes the one control used for the proof. An exact two-parameter elimination is likely a day-scale workstation task, with a cluster request only if the intermediate degrees warrant it.
* For a genuinely global vacuum argument, the force and torque counterexamples leave pointwise magnetic tangency and relations among several radial orders of a single analytic field available. A convergence estimate for the multipole recursion would decide whether the pressure-moment negative itself extends to one analytic potential at every radius. That analytic estimate would take a separate lane.
