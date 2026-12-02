# Astra’s round-14 strategy proposal

## Diagnosis

I would give the next lane to the pressure branch. On a prescribed family of flux tori, there is a way to ask how many magnetic fields could possibly have Boozer symmetry, while leaving both current and pressure free. My second choice is a finite-\(W\) vacuum question that uses the displacement of the axis in Euclidean space. An intrinsic orbit can return to its initial data while the reconstructed curve has translated.

The critic is right about the jet evidence. The twelve exact lines establish the cost and reach of the certificate method. A field with nonzero crossing strain could still have all its crossings in \(\pi(E_T(\mathbb R))\cap Z(\mathbb R)\cap D_{\rm ell}\). A verified CERT21D success would discharge the entire first target of (ii-a) and leave part (i) on that intersection. That distinction is a reason to preserve CERT21D and to decline another line calculation. Theorem 1 concerns stellarator-symmetric vacuum fields with a regular witness and an elliptic axis. Conjecture (N) removes stellarator symmetry. The original problem also admits pressure and nonvacuum force-free fields. Facts `c288533e`, `30948700`, `fc3ae9bc`, `2f15dd88`. [Critic](../critic.md) · [R13 results](../../R13/RESULTS.md) · [R13 review](../../R13/RESULTS_REVIEW.md) · [Original problem](../../../PROBLEM_STATEMENT.md)

## Ranked proposals

### 1. Determine the magnetic field and pressure allowed by a foliation of tori

**Question.** On a regular pressure torus, are there at most six ratios of meridional to longitudinal field circulation compatible with Boozer symmetry, counting *all* symmetry windings, unless one circle action preserves both the surface metric and the spacing to the next surface? On a branch of these ratios, does normal force balance then determine the field amplitude and pressure gradient? This would address the free profiles that obstructed the transfer of vacuum finite-type arguments to MHD. Fact `b43c8219`. [X24 pressure result](../../../swarm/X24/result.md)

Let \(t\) label the tori, \(m=|\nabla t|^{-1}\) be their normal spacing per unit \(t\), and \(*\) be the surface Hodge star. On \(p'(t)\ne0\), force balance makes the current tangent to the tori. Thus \(\beta=B^\flat|_{\Sigma_t}\) is closed, and divergence freedom makes \(\gamma=m*\beta\) closed. The weighted Hodge theorem gives exactly one such \(\beta_c\) for each pair of periods \(c=(c_1,c_2)\), linear in \(c\). Every nonzero \(\beta_c\) is nowhere zero. The primitives of \((\beta_c,\gamma_c)\) therefore give coordinates modulo their period lattice. In these coordinates \(B/|B|^2\) is constant, and the two forms are constant linear combinations of Boozer angle differentials. This gives a direct test of the requested Boozer condition even on a torus with closed field lines. [Perrella, Pfefferlé and Stoyanov, Theorem 7](https://link.springer.com/article/10.1007/s42985-022-00182-3) · [Boozer coordinate formulas](../../../reports/guide.tex)

Put \(F_c=|\beta_c|^2\). Its dependence on one angle means that a constant direction in the period coordinates preserves \(F_c\). Equivalently, the two scalar functions obtained by dividing
\[
\beta_c\wedge dF_c,\qquad \gamma_c\wedge dF_c
\]
by the surface area form are linearly dependent over \(\mathbb R\). Each is cubic in \(c\). Their determinant evaluated at any two surface points is a homogeneous polynomial of degree six in two variables. **One nonzero determinant bounds the possible period ratios on that whole torus by six.** A candidate must be a common zero for *every* pair of points. If \(F_c\) varies, its invariant direction is rational in its period lattice, since an irrational direction has dense orbits.

The identically vanishing case is the part I would assign the lane to prove. If all the determinants vanish identically, every ratio passes the surface test. There are only countably many primitive cycles, so one cycle \(e\) works for infinitely many ratios. Write
\[
L_e(c)=\left(\oint_e\beta_c\right)\gamma_c-
        \left(\oint_e\gamma_c\right)\beta_c .
\]
Then \(L_e(c)\wedge dF_c=0\) is quartic in \(c\), hence holds for *every* ratio for this one cycle. Each \(L_e(c)\) is closed and nowhere zero for \(c\ne0\).

I derived the following route through the exceptional case. Take period-one coordinates \(x,y\) from the two period-normalized weighted harmonic forms, with \(e\) the \(x\)-cycle. Write \(G=g^{yy}\), \(H=g^{xy}\), \(q=m\sqrt{\det g}\,G\), and \(q_*=\int_0^1q\,dx>0\), a period independent of \(y\). The quartic gives \(G=G(y)\). Where the two component quadratics of \(L_e\) are coprime, it gives \(dF_c=(G'/q_*)L_e(c)\) for every \(c\). Closedness then gives \(G''=0\) there. At the remaining points the quadratics share a factor of degree two, since a real linear factor would make \(L_e\) vanish. There all \(L_e(c)\) are parallel to \(dy\), and \(q=q_*\). The mixed coefficient of the quartic and \(d(m*dy)=0\) give, globally,
\[
\left(\partial_y+\frac HG\partial_x\right)(q-q_*)
   =\frac{G'}{2q_*G}\,q(q-q_*).
\]
A nonconstant periodic \(G\) has a slice with \(G''\ne0\). On that entire slice \(q=q_*\), so transport gives \(q=q_*\) everywhere. The remaining coefficients and periods give \(\partial_xg^{ij}=0\). For constant \(G\) the coefficient identities give this directly. The two closure equations determine the positive weight up to scale, so periodic \(x\)-translation preserves \(m\) as well. This is a proposed smooth proof of the common circle isometry.

**First four hours.** Verify that dichotomy and its consequence across surfaces. For a differentiable branch of period directions choose a representative \(\beta_0(t)\), write \(\beta=a(t)\beta_0\), and differentiate after identifying the tori by the normal flow \(\nabla t/|\nabla t|^2\). With \(F_0=|\beta_0|^2\) and \(j=(\partial_t\beta_0)(\beta_0^\sharp)\), the entire remaining force equation is
\[
j=-\frac{p'}{a^2}-\frac{a'}a F_0 .
\]
Thus \(j\) must belong to the span of \(1,F_0\) as functions on the *whole* torus. Where \(F_0\) varies, the two coefficients uniquely reconstruct \(a\) up to its initial value and \(p\) up to an additive constant. Check the converse with one fixed symmetry winding across the shell. An axisymmetric foliation supplies the control where all period directions pass the surface test. I checked the transport coefficients symbolically and recovered \(p'=-(8+2c)\) on the guide’s Solov’ev example. The global dichotomy and reconstruction await independent review. If the rigidity argument fails, the precise remaining case is a weighted torus on which every period ratio passes for one common winding. [Solov’ev control](../../../reports/guide.tex)

**What a counterexample would still require.** The unknown embedding is the main risk. It could support a single surviving ratio on each torus. Those ratios would have to fit together with one winding, satisfy the displayed normal equation, and extend to the magnetic axis. On an open shell of the all-ratios type, the common circle action preserves the intrinsic metric and \(m\). Under C6’s one-system hypotheses its symmetry is then a Euclidean rotation. An all-closed-line interval outside those hypotheses still has the explicit surface and force tests. Even complete success leaves the existence of a nonsymmetric embedding open, but on a prescribed ordinary branch there would be no adjustable current or pressure profile left to repair a failed test. [C6, Lemma 2](../../../swarm/C6/lemma2_branchA.md) · [P1 referee, R18](../../../swarm/P1/NOTES.md)

### 2. Test whether level four forces a signed tangent projection on the vacuum axis

**Question.** Does every real elliptic level-four axis arc have a constant Euclidean vector \(P\) whose tangent projection equals half the axial component of \(\nabla\times u\)? In M126’s Bishop notation put \(w=W_0/4=\operatorname{Im}(\bar K g)\), \(\Omega=\sqrt{-h_F}\), and
\[
A=\frac{|g|^2+\Omega^2|K|^2}{2w}.
\]
M126’s first-order identities identify \(A=\tfrac12 T\cdot(\nabla\times u)\) in the normalization \(|B|=1\). Euclidean positivity gives \(|A|\ge\Omega\), with fixed sign. On a Killing helix \(A=\tau\) and \(P=\tau T+\kappa b\), where \(b\) is the Frenet binormal. If \(P\cdot T=A\) holds along a closed axis, integration gives \(0=P\cdot(\Gamma(L)-\Gamma(0))=\int_0^L A\,ds\), a contradiction. This would prove (N) at every nonzero \(W\), including exceptional values, while allowing non-Killing open arcs. [Statement of (N)](../../../statements/N_closed_axis.md) · [M126, Theorem 3 and Proposition 7.1](../../../swarm/M126/lane/result.md)

There is a closed control at finite \(W\). X31 certified an embedded nonplanar axis at \(\rho=0\) with dimensionless Bishop curvature \(K=a\cos s-i b_0\sin s\), \(a\ne b_0>0\). Set \(Q=0\), \(g=K'\), \(h_F=-1\). I checked \(K''=-K\), \(w=-ab_0\), and the substitution \((\omega_F,\omega_G,h_{FF})=(4,0,-5)\) in M126’s vacuum level-three equation. Thus the *same spatially closed curve* passes vacuum levels two and three with a definite axis Hessian. M126’s level four excludes it. I used X31’s reviewed closure and embedding certificates for the curve. Facts `e9ddaa30`, `5c076437`. [X31 certificates](../../../swarm/X31/closure_proof.md) · [M126 review, verdicts 4–5](../../../swarm/M126/REVIEW.md)

**First four hours.** Test one scalar implication. The Frenet equations give, on \(\tau\ne0\),
\[
U=(A'/\kappa)'+\kappa A,\qquad
P\cdot T=A\ \text{for a constant }P
\quad\Longleftrightarrow\quad
\mathcal R=\tau U'-\tau'U+\tau^3A'/\kappa=0 .
\]
On the X31 control \(A\) is constant and \(\tau=w/\kappa^2\). I checked \(\mathcal R=3A\tau\kappa'\), nonzero somewhere. Use M126’s full level-four flow \(X\) and its constraint \(\Xi_4=h_{FFF}\). Try to derive \(\mathcal R=0\) from the constraint and its first three flow derivatives, with all profile constants free. A uniform identity would suffice. Analytic continuation handles isolated zeros of \(Q\) or \(\tau\), the \(Q\equiv0\) case is settled, and the periodic level-two Riccati equation already excludes \(\tau\equiv0\) for an elliptic closed axis. An exact admissible real jet violating this finite implication would end that test. An actual level-four arc violating it would refute the projection hypothesis itself. Fact `7f4c1a9f`. [M126 reduction](../../../swarm/M126/lane/result.md) · [X64 review](../../../swarm/X64/REVIEW.md)

**What a counterexample would still require.** A proof would settle (N) and its stellarator-symmetric case. The original problem would still admit pressure, nonvacuum force-free fields, and vacuum configurations outside the regular elliptic hypotheses. The risk is that the level-four equations constrain the *integrated* Euclidean displacement while allowing more local freedom than this projection identity permits. I would give this specific identity one lane.

## What to stop or deprioritise

- Preserve the scheduled verification of CERT21D. Treat Job S as evidence at its chosen profile constants. Keeping \(W\) free repairs one omission, while the other constants still span a larger space. Resume the jet route for part (i) when a proposed argument covers the entire remaining real intersection or proves that a field must meet the subset under study. [R14 lanes](../LANES.md) · [X64 review](../../../swarm/X64/REVIEW.md)
- Retire further \(W\to0\) estimates until there is a uniform passage to finite \(W\). X62 settled an entire limiting sector. X63 identified the finite-\(W\) term that breaks its conservation law. Also retire arguments relying only on scalar Bochner positivity. X65 constructed a positive curved tube satisfying that identity with the prescribed elliptic core data. Facts `409e2084`, `bfab2817`, `7fe43306`. [R13 results](../../R13/RESULTS.md) · [X65 review](../../../swarm/X65/REVIEW.md)
- Give higher-order vacuum extension work a concrete trigger. If a real non-Killing level-four orbit appears, check its Euclidean frame return and translation. If it closes as an embedded curve, test the next order with one set of profile constants along its entire period. That would address whether the particular surviving orbit can belong to an exact field.