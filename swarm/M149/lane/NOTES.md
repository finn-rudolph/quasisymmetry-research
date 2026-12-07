STATUS 02:02 | now: finished; result.md is final (Theorems 1-2, Props. 4-10, Lemma 9a, numerics, open case, ideas, files); nothing running | since last: shooting test for periodic orbits of the unconstrained flow D near helix A done and reported (idea 15: none found, closing defect ~0.005 eps^2); check_identities.py passes ((I1)-(I10), (A1)-(A2')); the commands documented for Props. 9-10 were run as written in result.md; inbox empty | next: nothing planned; (P) itself is not proved - proved: reduction (S) <=> (S'), local rigidity near helices with q != 0 under a first-order (Prop. 8) or second-order (Prop. 10) test; first case not closed: the six q = 0 helices of Prop. 9 (data in result.md section 6)

## Log
- 22:53 loaders pass. Level-5 coefficient structure: W12 ~ m(a,a,b), W21 ~ m(a,b,b) (polarized cubic form), W11 ~ l(a,b).
- 23:05 stationary points: J = dD has no centre directions generically (eigenvalues with nonzero real part).
- hyperbolic picture: a = x + i*omega*t in upper half-plane, a' = (hF - a^2) + 4i Im(a) q.
- kappa solves L kappa = -hF kappa, L = -d^2 + (tau^2-4|q|^2) - 2(qR d + d qR)  (K2 is its Rayleigh quotient).
- 00:30 Prop. 8 (rigidity near a helix under a linear test) proved by normalisation + Arzela-Ascoli.
- 01:05 q = 0 helix, reversible constants: exact elimination (Singular, msolve): six real helices with hF < 0 where the linearised FULL system has a periodic mode (Prop. 9). So no first-order proof of (P).
- 01:12 second-order equations at these six helices inconsistent (float, work/q0/order2.py).
- 01:20 chart-based continuation to q != 0 failed (chart ill-conditioned near q = 0); q-form version (branch2/branch3) works: curves of helices q = i qI != 0 (reversible class) where the linear test of Prop. 8 fails. Symmetric class is q imaginary (reversal s -> -s, q -> -conj q), not q real.
- 01:35 Prop. 10: second-order version of Prop. 8, proved (same compactness argument, one order further). Hypotheses checked in the chart at helices A, B, C (work/q0/verify_branch.py).
- 01:44 scan of the hypotheses of Prop. 10 along all twelve branches running (work/q0/scan_branch.py).
- 01:50 Lemma 9a: reversal symmetry (s -> -s, q -> -conj q, G-odd constants change sign) proved exactly via a grading of the rows (check item (I10)).
- 02:01 shooting for periodic orbits of the flow D WITHOUT constraints near helix A (work/q0/lyap.py): closing error stalls at ~0.005 eps^2 (eps = 0.005, 0.0025): no periodic orbit found, looks like a second-order drift along the zero mode. Chart real structure: eta is imaginary on real data (BRIEF), not real.
