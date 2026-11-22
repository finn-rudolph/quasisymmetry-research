Last updated 2026-11-21 20:36 by X40
# U11 and the affine obstruction along an actual stage-9 arc

The root lane constructed two full M25 stage-9 arcs through the rational sheet

    p=65521, (h,g,s)=(3,5,7),
    (k1,h1,k2,g1,g2)=(-5071,-14401,-19003,-31682,-27849),

with the six free top coordinates respectively zero and (2,3,5,7,11,13), and checked every raw stage-9 residual through a^7. See `full_jet_arc.py`, `work/full_jet_arcs.json` and the root's closure audit for their exact finite-order and formal-extension scope.

`arc_witness.py` converts these to the Cartesian witness frame by (x,y_old,z_old)=(x,z,-y), hence w=z-i y and wbar=z+i y. It uses chi through degree six to reconstruct u=N/W through degree three. The denominator W(0)=2kg=10 is a unit. Both converted low-four-jet arcs satisfy all Cartesian witness residuals through stage four modulo a^8 and have B0=e_z, u0=(0,a,1), h=3,k=1. This is an independent Cartesian check of the conversion, while sharing M25's scalar chi reconstruction.

`arc_image.py` computes the lower B and final Phi map P on levels 7,8,9 from these backgrounds using X39's sparse Cartesian equations. A constant pivot minor removes 224 of the 236 input columns at a=0, leaving a twelve-column Schur matrix. Its two nonunit Smith pivots have valuations 1 and 3. With input data through a^7, the regular kernel basis is therefore known through a^4. Output saturation loses at most two more orders, leaving the image chart through a^2. The first attempted a^4 input stopped explicitly at the insufficient-precision guard (`runs/arc_image_0.txt`); it did not silently fill missing terms.

For the zero-top arc, `runs/arc_image_0_order7.txt` gives

    bounded kernel rank 10,
    bounded image rank 5,
    crossing image rank 7,
    saturated output-limit rank 7,
    rank(crossing + limit)=8,
    rank(limit + zero-strain coordinate image)=7.

Thus the U11 image jump and zero-strain saturated limit PERSIST ON THIS ACTUAL STAGE-9 ARC, even after all stage-9 nonlinear equations are imposed. They are not removed merely by restricting to the solution locus. This is a CLAIM at one prime and one sheet, using one image engine; it is not an all-background theorem, a physical contact curve, or an affine stage-10 solvability assertion.

The upper bound used in interpreting finite series is structural: off a=0 and s!=0 the top symbol supplies seven kernel directions and the preceding level supplies three completed first-transfer-kernel directions. Hence the lower kernel has dimension at least ten. The measured two Schur pivots force dimension at most ten. Three pure top first-transfer-kernel directions also lie in the final Phi kernel, so the image rank is at most seven; seven independently reduced image columns attain it. These arguments ensure that unknown higher a-orders cannot create additional kernel losses or image directions. They use the first-transfer kernel calculation of X39 `moving_audit.md` Section 9f (ultimately M18's symbol transfer), not equality of dimensions alone.

The actual source has not been included in this Cartesian image test. The full stage-9 variety can nevertheless be smooth over a, as the root's closure analysis indicates: this image quotient freezes a particular low-background projection, whose fibres are allowed to degenerate even when the total variety is smooth. Bounded full-jet closure and U11 therefore concern different maps and are compatible conclusions.

## Precision certificate and generic-rank bounds

Here is the detailed hand argument supporting the formal-limit reading. Work over k[[a]] at the chosen crossing, with an actual formal stage-9 arc whose low coefficients agree with the measured ones. Such formal extension is the hypothesis supplied by the root's local closure argument; the finite coefficient checks alone do not assert it. The parameters a,s,g and 1+a^2 are invertible in k((a)) at this arc.

At invariant symbol level n, the two harmonic families A_a,B_a together with the stream monomials give the full symbol kernel (X39 `moving_audit.md` Sections 3 and 9a). For n=8 and n=9 its dimension is seven. The first transfer has rank four off as=0: the stream image is onto the three z-free residual rows, with a two-dimensional stream kernel; A_a can be corrected by a stream to have zero transfer; B_a has a nonzero z-dependent transfer proportional to as and supplies the fourth image direction. These are the M18 transfer identities quoted and justified in X39 Section 9f. Hence the first-transfer kernel has dimension three.

For the stage-10 three-level lower matrix B, the seven pure level-9 symbol directions are always in ker B. Each of the three first-transfer-kernel directions at level eight has a level-nine completion, by the definition of that compatibility transfer. They are independent from the pure level-nine directions by their nonzero lowest-level projection. Thus dim ker B>=10 over k((a)), for every compatible low background in this chart. At a=0 its dimension is twelve. The measured nonzero Schur pivots of orders one and three force rank B>=236-10, so equality holds. Consequently the remaining ten Schur columns cannot acquire an additional constraint at an uncomputed a-order. They parametrize the true formal kernel; the selected pivots compute their coefficients through a^(7-3)=a^4.

The three pure level-nine first-transfer-kernel directions also have zero final Phi image. Since dim ker B=10, rank P(ker B)<=7. The seven independent saturated image columns measured through a^2 force equality. Their reductions have seven distinct unit pivots, so they span the saturated image lattice by the triangular-pivot argument in X39 Section 9a. Unknown higher coefficients cannot change the limiting subspace: all seven limiting columns have already been determined from the known a^7 input coefficients.

Equivalently, the computation first inverts a constant B minor, then divides by a and a^3 only in a twelve-column Schur calculation. The series precision of its regular kernel is at least four. Output saturation has five unit pivots and positive valuations one and two, retaining precision at least two. Every truncation is tracked; no zero remainder is used alone to infer the generic rank.

This is a complete conditional hand proof relative to the M18 first-transfer formulas and the root's formal existence result. It is unrefereed; the concrete matrices and their ranks remain one-prime, one-image-engine CLAIMs. It makes no physical-contact assertion: the parameter a independently varies the base point in the stage-9 variety.

## Actual affine source on a second, explicitly different fibre cut

`line_affine_export.py` freezes (k0,h,g,s,a) and the five crossing low coordinates (k1,h1,k2,g1,g2) at their values on the same zero-top actual arc. It exports the Jacobian B of all 56 raw stage<=9 rows, the Jacobian P of the 24 raw stage-10 rows, and their full affine source b, in 48 remaining coordinates. The ten fresh nominal-stage-10 coordinates are set to zero in the chosen particular jet. This line-coordinate cut differs from the fixed Cartesian low-four-jet cut above. The lower affine source is identically zero through a^7.

`line_affine_reduce.py`, using `arc_linear.py`, finds:

    crossing lower kernel dimension 16; regular dimension 14;
    lower nonunit pivots 1,3;
    bounded image rank 8, crossing image rank 10, limit image rank 10;
    rank(crossing+limit)=11;
    final output positive saturation orders 1,2;
    rank(crossing+b0)=11, rank(limit+b0)=11,
    rank(crossing+limit+b0)=12.

The final three ranks show that the ACTUAL SOURCE is nonzero in the common quotient already at a=0. This sampled stage-9 jet is obstructed both in the true crossing fibre and in the saturated regular-side limit. Its failure is not confined to the one exchanged functional. The regular Schur source b_N-H b_P is printed through a^2 in `runs/line_affine_reduce.txt`. These source coefficients are computed using the complete affine residual; they are not frozen derivatives of a reduced representative.

The regular kernel has no support below nominal stage eight: its printed support starts with h6, G5_3, K5_3, G7_1 and K7_1. The support assertion also follows beyond the printed a^4 coefficients, relative to the prior symbolic regular-stage-9 parametrization. Its four free top directions are h6 (chi stage eight) and g6,k7,h7 (chi stage nine); their triangular completions change only the same or higher chi stages. Together with the ten fresh stage-10 directions they give fourteen independent directions with delta chi=O(|x|^8). The measured lower rank 34 proves that these exhaust ker B. In particular h2 and k3 do not vary in this kernel. This uses the full-stage-9 exporter recorded in `PRIOR_ART.md`, not only the L13 count of M25 Proposition 5.

Each term of T has nine chi factors and total differential order fifteen. A term with r>=2 perturbation factors has spatial degree at least 8r+(9-r)-15=7r-6>=8. Each term of D has eleven chi factors and total differential order eighteen, giving degree at least 8r+(11-r)-18=7r-7>=7. Both bounds exceed the stage-10 residual degree six. Thus the exported Jacobian gives the exact affine change on ker B; it would not do so on all 48 ambient coordinates, which include lower-stage directions.

The generic-rank bounds here have a line-system interpretation. L13 through nominal stage nine solves a2..a6, h3..h5, g3..g5 and k4..k6; the full regular-stage-9 export confirms that h6,g6,k7,h7 remain free after level five is included. These four directions plus ten fresh stage-10 coordinates give dim ker B>=14; the measured two new Schur pivots force equality. For the upper bound on the later image, the additional assertion needed is that four regular top directions h7,g7,k8,h8 survive the FULL stage-10 equations. Under that assertion rank P(ker B)<=10, and ten measured limiting columns force equality. M25 Proposition 5 alone counts L13 and does not prove the required level-five symbol cancellation. We have not independently derived that cancellation here. Therefore the raw-line saturated chart and source are certified through the stated finite a-orders; their identification with the complete formal image is conditional on this full-stage-10 free-top assertion. The separate Cartesian image proof above closes its rank bound directly from M18's transfer formulas and has no such additional condition.

The raw line row space has dimension 24. Nine syzygy relations leave 15 effective row directions; three harmonic pivot directions account for the difference from the canonical twelve-row Phi presentation. Accordingly the raw line image rank is ten rather than seven, and its raw quotient has dimension 14. The actual source satisfies the nine syzygy relations, leaving five effective obstruction coordinates. No arbitrary identification of the fourteen displayed Schur coordinates with M63's five F_i is made. In particular this experiment does not establish that F5 is the first or second residue of a particular regular-side coordinate.

## Scope and next useful step

The actual-arc computation establishes the image-level persistence of U11 at a concrete stage-9 sheet and includes an actual affine source on a closely related line-coordinate cut. It does not give a stage-10 solution or prove (AX)(i), and it does not turn arbitrary deformations of pointwise jets into a contact trajectory.

A genuinely new next step would identify the two fibre cuts and their affine sources through the full nonlinear M64 dictionary, including the a-derivative of the dictionary and all eliminated-coordinate reconstruction terms. Merely comparing homogeneous ranks or differentiating the frozen crossing F_i cannot do this. The order-one and order-two output torsion and the order-one and order-three lower pivots now specify exactly how much finite-series data that comparison must retain.

The phrase "zero-strain limit" describes the limiting homogeneous image, not the affine equations. Even if its annihilator has the same coordinate form as s=0, the actual source, the low-background arc and the bounded-input divisibility conditions still depend on s. Thus the observed limit is not a strain-blind nonlinear stage-10 system. The explicit nonzero affine source in this example supplies a concrete check against that inference.
