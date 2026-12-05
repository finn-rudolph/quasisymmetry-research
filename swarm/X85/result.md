# X85 result

**(CC_p) holds on the full class in the brief.** On X28's particular \(\phi\)-independent \(\beta\) branch, every germ through level 5 with constant curvature \(k\ne0\) on an arc is Killing, over \(\mathbb C\) and over \(\mathbb R\). The proof assumes \(B_0=\eta=1,\ \nu\ne0\), allows all pressure, current and asymmetric profile constants, and includes \(T=0\) and \(P^2+T^2=0\). It uses local axis data alone. Evidence is **exact, internally checked**, with a complete proof and a second derivation from the Boozer equations. Independent referee review is pending. [Proof](constant_curvature.md) · [Certificate](cc_certificate.py) · [Transcript](cc_certificate.txt)

**Level 5 has a rational recovery rule, also for variable curvature.** The pointwise coefficient rank is 3. Along every moving real level-\(\le4\) orbit it is 6 in the seven new constants. The shear \(j_4\) has zero column. The same rank holds on moving complex orbits except when curvature varies and one of \(P-k'/k\pm i\nu/k^2\) is constant, where the rank is 5. Fixed points have orbit rank 3. The rank-5 formula is conditional on such a lower germ. On regular reduced charts the existence of upper constants is equivalent to constancy of the recovered rational vector on a subarc. The constant-curvature formula is explicit. Evidence is **exact, internally checked** by direct variation of E1–E5 and by X28's terminal identity. [Matrix, rank proof and recovery formulas](level5_structure.md) · [Certificate](rank_certificate.py) · [Transcript](rank_certificate.txt)

## Why the pole argument closes

- Levels 3 and 4 already make \(T\) algebraic over \(\mathbb C(P)\). The reduced \(C_3\) and its derivative suffice. Their full-degree leading resultant is \(-1538193267/8\).
- The bounded-\(T\) test closes at its first level-5 coefficient. The undivided \(Q_3/P^6\) and \(Q_4/P^{10}\) limits give a linear combination \(-320\nu\), including when \(T\to0\). The surviving parameter set is empty.
- Level 3 rules out a torsion pole over finite \(P\). At a pole of \(P\), the remaining growing direction after levels 3 and 4 is \(T=JP+O(P^{-1})\), \(J^2=-1\). Hence \(P^2+T^2=A\) has no poles anywhere on the projective curve. Level 4 excludes this entire constant-\(A\) class, including \(A=0\). The proof and certificate specify the Laurent orders and all guards. [Pole and conic calculations](constant_curvature.md)

The geometric step is exact. It replaces an unbounded search through corrections at a single isotropic place by the regular-function theorem on the entire algebraic curve. For analytic Euclidean full-profile tubes with a closed elliptic axis whose germ lies on this branch, X82's torus-area criterion reduces to constancy of curvature on an arc. The branch inclusion remains open for arbitrary such tubes. For unrestricted local pressure germs, X31 already gives a real nonclosing level-5 germ with varying curvature. [X82 review, verdict 4](../X82/REVIEW.md) · [X31 result, item 3](../X31/result.md)

## Scope of the routes that stopped

The leading bounded-\(T\) equations at level 4 leave genuine moving helical germs. M141's family shows that a level-4-only rigidity claim is false. On the complex isotropic face, the undivided \(Q_2\) alone allows \(T-JP=O(P^{-1})\), including the exact line. The other places of the same curve and the \(C_3,Q_3\) coefficients on its conic supply the additional conditions. The proof uses \(Q_4\) only on the bounded-\(T\) face. It uses no level-6 source or finite-prime extrapolation. [M141 review](../M141/REVIEW.md) · [Detailed proof](constant_curvature.md)

## Reproduction and remaining work

From the repository root run the two commands sequentially.

~~~sh
SW_MEM_GB=2 swarm/sw run X85 swarm/X85/cc_certificate.py
SW_MEM_GB=2 swarm/sw run X85 swarm/X85/rank_certificate.py
~~~

Both completed on the assigned workstation cores. All decisive polynomial identities have two internal equation derivations. The valuation and rank deductions are written in the two proofs. There are no unfinished runs or pending cluster requests.

For independent review, a referee could rederive the conic coefficients with a rational parametrization and check the rank-5 kernel directly in the general coefficient matrix. Estimated cost is one analyst-hour and a small workstation run. The separate question of whether every analytic full-profile tube admits X28's particular branch calls for a comparison of the homogeneous \(\beta\) modes at resonances, estimated at one to two analyst-days. Existence of a variable-curvature complex level-\(\le4\) orbit with one stationary slope is also open here. Substituting the linear slope relation in \(Q_2,C_3,Q_3\) would be a first test, estimated at a few workstation hours. These questions were outside the proof obligations resolved above.
