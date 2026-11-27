Last updated 2026-11-27 02:25 by X43

# First-order tests and the order-two corner on the homogeneous quadratic

Scope is the guarded plane at p=65521. These are exact algebraic reductions and internally checked computational CLAIMs. Commands, input hashes, timings and basis summaries are in evidence_corners2.txt.

## Removing the product basis from the first-order test

Write the corner ring as S=P[T], with U the second boundary coordinate (Z in rtT), and write each row modulo T² as f_i+T g_i. Adjoin any inverses there by localizing P. The thin ideal is J=(f_i). In P, let A be the annihilator of T in S/(I+(T²)), identified via S/(T)=P, and let B0=A+(U). The formula in geometry.md gives
$$
 A=J+\left(\sum_i a_i g_i\ \middle|\ (a_i)\in\operatorname{Syz}(f_i)\right).
$$
This follows by equating the two coefficients of a representation of Ta in the square-zero ring. In particular, the first-order B0 is the ideal used in gluing.md, with T projected to zero.

Use the finite étale base extension from transfer.md, with g=6b^12 and h=tb^12. The f_i become the exact g=6 rows after multiplication by row-dependent units. Consequently the reductions of their full syzygy module come from the line by flat base change. In utT and rtT the first T coefficient of every transformed row, after those same normalizations, has only b-degrees -12 and +12. This is verified term by term at 65521 and exact over Q for rtT. Multiplication by the common unit b^12 makes the coefficient affine in rho=b^24=(g/6)^2. The coefficient ring with independent rho invertible maps faithfully flat to the full normalized base. The syzygies are computed with U unrestricted on the line, then paired with the first T coefficients and reduced modulo (J,U²). Taking the syzygies directly after truncating U could enlarge the annihilator and would not give this test.

In this small ring we find U in A+(U²) on the entire normalized guarded plane, by exact sparse computation. At any corner where U is in the maximal ideal this gives U in A. Indeed, in P/A, U=U²c, and 1−Uc is a unit. Thus TU lies in I+(T²) locally at every guarded corner of utT and rtT. The whole vtT bad support is in the étale overlap with utT and the two product functions agree there, so the same reduced K1 statement serves vtT. Away from its bad support T alone is a certificate.

The rtT line step took 37 s and 0.38 GiB with 483 generators of the syzygy module. The final ring had a basis of 35 elements in 0.1 s. utT took 82 s and 0.69 GiB for 708 syzygies, then 0.2 s for 42 basis elements. The conclusion is the truncated K1 of gluing.md. Its use for full product membership still requires equality of the strict e trace with B0. This is a remaining task on the actual escape curves.

## The quadratic has an order-two certificate

The rtT certificate of T² is computed from J3=I+(T³,T² Z), exact sparse guard weight 4. The 636-element basis took 120 s and 1.47 GB. The contraction to the plane is principal, with generator up to a unit
$$
 D_6=(g-h)(3642h^3-20026h^2g+hg^2+6370h-9555g)(7279h+g)^2.
$$
Compared to the order-one D8, the homogeneous quadratic has disappeared. This proves T² membership locally at every rtT corner away from D6. It applies in particular on the quadratic (72h²−162hg+59g²=0) off its intersections with D6.

To transfer the order-two certificate, take all rings in the next paragraph over Z_(p). The thin quotient P/J is p-regular by transfer.md in this chart. The syzygies of its rows commute with base change to F_p: first use p-regularity of P/J for the base change of the ideal J, and then use p-regularity of J itself as a submodule of P for the kernel of P^23→J. The first-order formula above therefore identifies the reduction of A with the actual modular annihilator of T.

At a corner the modular test gives A and B0 equal modulo p. If P/B0 is p-regular, M83 Lemma N gives A=B0 in the local integral ring. The exact sequence
$$
 0\longrightarrow P/A \xrightarrow{\ T\ } S/(I+(T^2))
 \longrightarrow P/J\longrightarrow0
$$
then gives p-regularity of S/(I+(T²)). This argument only needs p-regularity of the first-order corner with U=0.

On the homogeneous quadratic off D6, the modular B0 is exactly the reduced graph
$$
 t=6h/g,\quad 2t^2-27t+59=0,\quad
 Up=(48t-41)/643,\quad Vp=(6/g)(7272t-125488)/643^2,\quad Q=0.
$$
The full modular ideal comparison uses both reductions after adjoining the inverse of the squarefree part of D6. The generic fibre check over F_p(g) gives length two, and the explicit graph shows the whole scheme is reduced there.

For the horizontal lift, work over Q with (2t²−27t+59=0) and rho a ring variable. The exact b-degree computation normalizes the first T slice to f_i+T(g_i^-+rho g_i^+), rescaling T by a unit. In this ring compute the colon by T of the rows with T² and TZ. Its ideal vanishes on the graph with Up=(48t−41)/643, Vp=(7272t−125488)/643² and Q=Z=T=0 in normalized variables. Exact Singular checks this reduction in 9.6 s and 95 MiB. Restricting to the quadratic before taking the colon can enlarge the image of the mixed colon. A point of that enlarged colon is therefore a point of the original mixed B0. Reinsert the toric unit scaling to recover Vp in the displayed graph. The denominators of the graph are p-units on R. Thus the horizontal characteristic-zero graph specializes onto the entire reduced modular graph on the indicated open. Corollary R of M86 gives p-regularity of P/B0 there, which gives the order-two T2f just proved. Together this excludes all arcs reducing to the homogeneous quadratic off D6. The R-invertible overlap transfers this closure to utT and vtT. The R=0 part is supported at g=2h, disjoint from the homogeneous quadratic on R. The exceptional quadratic classes on g=6 avoid the intersections, so this fills the remaining double-corner gap on that line.

The ordinary dual-number lift with T=epsilon failed over Q at the graph, and the four tested pure Q,Z quadratic directions also failed. The full square-boundary input on the fixed quadratic proves the lift without such a smoothness assumption. The fixed restriction Q=Z=0 alone kills T and is a weaker model for this purpose.

The four geometric intersections of the homogeneous quadratic with D6 all lie on the cubic. The other homogeneous factors have no such intersection on R. In coordinates (t,g), the cubic equation is g(A(t)g²+B(t)), with A,B units on the slope field. Its projection to g has two distinct quadratic factors, recorded in evidence_corners2.txt. The full order-two failure ideal over these intersections has length 32. It gives the unit ideal when the quadratic graph coordinates are imposed. Thus T² membership holds on the graph at the intersections as well. For the mixed-characteristic half compare the full B0 with the modular graph ideal L before imposing the base slope. The two tests B0⊂L and (B0:L)+L=(1) pass. They prove equality after localization at every point of the graph, including the four intersections. The same reduced-graph lift proves p-regularity there. Therefore the entire quadratic graph is covered, and the other corner points at those base values are already counted on the cubic.

## What still needs the product

The common bad support off the homogeneous quadratic is in the cubic, g=h, 9g=10h, g=2h and finite intersections. The first three are seen by the R-invertible chart, while the last has its separate R=0 part. Here actual strict e sheets may escape. Use the now-complete modular truncated K1, then compare B0 against the strict e trace. Suitable inputs are the thin weighted e-initial ideal, or the corresponding branch closures over the function fields of these few curves with certified scheme lengths. Use the mixed e-family p-regularity on the associated primes of the strict component. This still leaves the finite intersections where order two and the strict trace can overlap.

For Bs the replacement remains the finite thin model and the absolute conormal test, with the explicit thin-syzygy formula on its residual support (geometry.md). The normalized order-two calculation here shows how much can be gained by identifying the support and computing only the relevant annihilator. It does not assume the Bs thin model is flat everywhere.

The original utP and rtP exhausted the 380G jobs after exhausting 128G. The seed-104 line controls at weights 1,4,16 use their original g2, exact linalg-2 inputs. On both product inputs weight 4 finishes and weight 16 terminates with signal 11 in this allocation. Bs completes at all three weights. At 16 its largest matrix is smaller than at 4, with greater measured CPU and memory. These line measurements do not establish a plane resource bound. The structural replacements are preferable to another large unconditional run of the same systems.
