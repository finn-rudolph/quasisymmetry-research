Last updated 2026-11-27 16:37 by X57

# Round 12 ideas and unexplained regularities

## Ideas

Theorem 1 still needs (AX)(i) and the first target of (ii-a) in characteristic zero. Theorem A0 still needs (AX0)(i). All three have full-domain CLAIMs modulo 65521 and 65519, at stage 11 for (AX)(i) and stage 10 for the other two. In model J, (AX0)(i) is proved over Q on $h=0$ and off X47's curve $D(h,s)=0$ on $hsg_1\ne0$ (piece A). We write $g=g_0$ for (AX) and $g_1$ for the simple-zero derivative in (AX0). [Finite inputs of Theorem 1](../../knowledge/graph/71997388.md) · [Theorem A0](../../knowledge/graph/881d8f5d.md) · [X47 review](../../swarm/X47/REVIEW.md)

Start with **I115** for algebraic (AX0) and **I116** for an actual axis in (AX). **I109** is the cheapest test for nested simple-zero axes. **I65** continues X43's existing investigation.

### I115. Use the determinant to constrain the poles of (AX0)(i)

- **Idea.** Every stage-10 piece-A jet satisfies $D=0$, including jets with poles. At one still-open $k3v0$ pole above 65521, X49 found $v(h)=v(s)>0$ and $\overline{s/h}=1/3$. Put $s=hU$. An identity $D(h,hU)=h^m L(h,U)$ over $\mathbf Z_{(65521)}[h,U]$ with $L(0,1/3)$ a unit would exclude **every pole order** in that direction. This uses one existing determinant across all the raw jet variables. [X47's circuit](../../swarm/X47/theorem.md) · [X49's pole equations](../../swarm/X49/earlier.md) · [X56 review](../../swarm/X56/REVIEW.md)
- **First test.** Evaluate the 1769-square determinant modulo 65521 along $(h,s)=(t,ut)$ at $u=1/3$ and two control slopes, using truncated series. X47's lowest-weight matrix had sampled rank 1585, so eliminate the invertible block and continue on its kernel. Budget a few workstation hours. If the first nonzero coefficient survives at $1/3$, certify the lower-order cancellations over the local integer ring. If it vanishes there, expand in $3U-1$ and compare with X49's next equation. Modular orders alone miss coefficients divisible by the prime. [Initial-matrix measurements](../../swarm/X47/detinitial.txt)
- **State.** Open, new synthesis of I101, I106 and I107. A successful test warrants intersecting the other pole directions with $D$.

### I116. Hold the axis first integrals fixed in the crossing tangent test

- **Idea.** In $E_T$ the odd stage-9 equations admit a tangent with the prescribed second-jet velocity $v$. An actual axis tangent also preserves M37's first integrals. At a half-turn crossing the odd integral $W_G/|W|^{2/3}$ vanishes by parity, but its differential can constrain that tangent. Here $W_G$ is the derivative of $W$ in the $G$ coordinate at fixed $F,\chi$. Append its differential to the same linear system, retaining the specified $v$ and the free higher coefficients. This also applies to $E_A$ at $s=0$, $q=2\,nr_2\ne0$. [M37, Lemma C and Proposition F](../../swarm/M37/theorem.md) · [X52's transfer](../../knowledge/graph/684e7444.md) · [X55 on fixed first integrals](../../swarm/X55/realgeom.md)
- **First test.** At M65's certified elliptic $E_T$ jet and M92's elliptic $E_A$ jet, does adding $dW_G=0$ make the prescribed velocity inconsistent? Use M92's regular $e_{7,0}$ section on $s=0$. Compare coefficient and augmented ranks, certify any discrepancy in the existing boxes and check which free fibre coordinates it depends on. Allow half a lane-day. If the covector is redundant there, establish the row relation before considering a larger computation. [M65 review](../../swarm/M65/REVIEW.md) · [M92 review](../../swarm/M92/REVIEW.md) · [s-face identity](../../knowledge/graph/634ee970.md)
- **State.** Open, new synthesis. A rank gain would give symbolic minors to test on the residual locus. The immediate conclusion concerns actual fields with $W\ne0$. A finite-jet exclusion also requires deriving the appended constraint from finite rows.

### I65. Finish the decision on the (ii-a) first-target plane

- **Idea.** On $hg(8h+g)\ne0$, X43's boundary comparisons isolate where a modular unit still needs a characteristic-zero transfer. The expensive pieces include orders four and five and bad reductions of the base parameters. The two native lines $h=0$ and $8h+g=0$ with $g\ne0$ need separate coverage. [X43 pricing](../../swarm/X43/pricing.md) · [Bn and Z2 comparisons](../../swarm/X43/late_boundary.md)
- **First test.** Check the nr3wt contraction (or its unfinished outcome) and the a2vwt rational basis at its validation prime. Update the list of residual curves, points and uncovered guard and infinity charts. Allow hours to verify the outputs. If high-order transfer is still the obstacle, I118 measures the value of one extra stage. [X43 resume instructions](../../swarm/X43/NOTES.md) · [R11 job ledger](../R11/JOBS.md)
- **State.** Being tried by X43, phase one. Its newer closures are internally checked CLAIMs. A proof of the full first target removes the $s=0$ exception from the container theorem. [Container implication](../../knowledge/graph/30948700.md)

### I117. Compare simultaneous poles with the projective closure of the boundary family

- **Idea.** At the (AX0) corner $h,s\to0$, the exact $s=0$ graph has free coordinates $k4v0,\ldots,k7v0$. Their simultaneous poles give points of its projective closure. At such a point, check that the transformed rows vanish on the exact graph and have full Jacobian rank in its normal coordinates. That would force the local zero set onto the graph. A rank defect identifies which normal still needs a higher-order equation. [X56's graph](../../knowledge/graph/c1729b41.md) · [X49 second review, “Stopping”](../../swarm/X49/REVIEW_2.md) · [X43's comparison along a boundary](../../swarm/X43/gluing.md)
- **First test.** In X49's quotient put $t=1/k4v0$, $b=k5v0/k4v0$, with $b,g_1$ units and the other free coordinates bounded. Keep $h,s,t$ independent. On the graph at infinity compute the normal rank with $b$ variable at 65521. For a defect of one, project the next two divided coefficients onto the missing equation. Record every division on the guarded chart. Budget half a lane-day. Expand to other pole ratios only if a relation persists along this family. [X49's pole charts](../../swarm/X49/earlier.md) · [X50's local criterion](../../knowledge/graph/029cccaf.md)
- **State.** Open, new synthesis of I107, I108 and I112. U47 gives a second application to the core poles of (AX)(i). X51's finite $g$-edge implication uses bounded core coordinates and one-prime residue CLAIMs. The other mixed edges and the native (AX)(i) $h=0$ plane over Q remain open. [X51 review](../../swarm/X51/REVIEW.md)

### I118. Prolong on the expensive boundary of (ii-a)

- **Idea.** Theorem 1 permits a later finite stage for one target. Stage 10 requires order four at the point $P_b$ of chart nr2wt on $g=6$. Seek a stage-11 row that lowers that order. First use exact left relations of the new linear fibre block on the guarded open to eliminate its new coefficients, then take the old boundary limit. This allows poles in the new coefficients. [M83, nr2wt](../../swarm/M83/result.md) · [X39 on frozen and actual lifts](../../swarm/X39/REVIEW.md) · [Finite-stage input](../../knowledge/graph/71997388.md)
- **First test.** At one generic guarded $h$ on $g=6$ above 65521, reproduce the stage-10 order at $P_b$ as a control. Append the projected stage-11 rows and test for $\tau^j$ locally modulo $\tau^{j+1}$ for $j=1,2,3$, with the normal corrections retained. Allow half a day. Only a lower order justifies extending the row identities over the integral parameter chart, accounting for their pivots and checking the characteristic-zero transfer at that order. [X43 high-order costs](../../swarm/X43/pricing.md) · [Earlier line tests](../R10/STRATEGY_i.md)
- **State.** Open, new synthesis. Success would serve the finite-stage theorem on this part. The stage-10 first target is a stronger statement.

### I109. Test the quartic flux term at a nested simple zero

- **Idea.** At a strict-extremum simple-zero crossing the quadratic flux term is $\lambda x^2/2$ with $\lambda=2(h-s)\ne0$. The other terms of weight four, for $x$ of weight two and $y$ of weight one, are $cxy^2+dy^4$. Along $x=-cy^2/\lambda$, nestedness requires $2\lambda d-c^2\ge0$. [X53 review, verdict 5 and I109](../../swarm/X53/REVIEW.md)
- **First test.** Derive $c,d$ from the flux four-jet and evaluate the expression with intervals on M94's two certified stage-9 jets (one to two hours). A positive value rules out excluding the whole stage-9 curve by this sign. Negative values justify checking the larger real-jet set, then the sign on the candidate locus itself. Equality calls for the next nonzero term along the transverse critical curve. [M94 review](../../swarm/M94/REVIEW.md) · [M97 real-jet checks](../../swarm/M97/result.md)
- **State.** Open for the nested-axis theorem. The unrestricted local Killing implication still needs its full input.

## Unexplained regularities (ledger)

### U46. The same s-tangent at forty corner centres

- **Observation.** At the (AX0) corner, the divided system has ten centres over $k3v3=0$ and thirty over $k3v3=1/8$ at 65521. All have rank 13 of 14 and a tangent normalized by $dh=0,\ ds=1$. The referee corrected the claimed closure of the ten. The thirty and their vanishing quadratic coefficient are reproduced one-prime CLAIMs. [X49 second review, verdicts 3–4](../../swarm/X49/REVIEW_2.md)
- **First test and significance.** Project the order-two residual onto the cokernel over one residue field from each group, retaining base drift. If it vanishes, compare the cubic coefficient with a candidate branch on $h=0$. Minutes per centre. A common contact equation could handle these finite centres together. [X50's coefficient test](../../swarm/X50/procedure.md)
- **State.** Unexplained.

### U47. Two cores give the same difficult direction at infinity

- **Observation.** In X51's sampled section at 65521 the exact EC9–M60 dictionary sends the end of graph F into the measured M60 boundary surface. The first transverse columns for both the pole parameter and $g$ vanish there in every M60 chart meeting this end. This rank measurement is a one-prime CLAIM on the section. [X51 face equations and ranks](../../swarm/X51/pricing.md) · [Dictionary review](../../swarm/X51/REVIEW.md)
- **First test and significance.** Keep $h,s$ symbolic on the F-end with $e_{6,4}$ bounded. Compare the first nonzero divided transverse equation in the two cores (a few hours). Agreement up to a unit would give I117 one equation for the mixed $g$ and core-pole boundary in either presentation.
- **State.** Unexplained, new from R11 I108.
