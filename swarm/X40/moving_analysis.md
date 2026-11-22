Last updated 2026-11-21 20:32 by X40

# Bounded jet limits versus the zero-strain image limit

Evidence: Sections 1-3 are complete hand arguments, unrefereed (CLAIM until review). Section 4 records the scope of accepted earlier formulas. No assertion here excludes an actual analytic solution or finite stage-10 jet.

## 1. The domain lattice is part of the degeneration

Let O=k[[a]] (equally k[a] localized at (a)), F its fraction field, and let

    B:O^m -> O^n,       P:O^m -> O^r

be matrices regular at a=0. Write K_F=ker B_F and K_O=ker B=K_F intersect O^m. Three images must be distinguished:

    I_cross=P(0) ker B(0),
    I_bounded=P(0) (K_O/a K_O),
    I_limit=((P_F K_F) intersect O^r)/a((P_F K_F) intersect O^r).

The reductions in these formulas are regarded as subspaces of k^m or k^r.

**Lemma (bounded-input image).** The first reduction map K_O/aK_O -> k^m is injective, and

    I_bounded subset I_cross intersect I_limit.

Proof. K_O is saturated in O^m: if a v belongs to K_O then a Bv=0, hence Bv=0 because O^n is torsion-free. Therefore K_O intersect aO^m=aK_O, proving injectivity. Reduction of Bv=0 gives B(0)v(0)=0, so P(0)v(0) belongs to I_cross. Also Pv belongs to P_F K_F intersect O^r, and its reduction is P(0)v(0), proving the other inclusion. All modules used are finite free over the DVR where needed. In particular dim(K_O/aK_O)=dim_F K_F. QED.

X39 computes I_limit by saturating in the OUTPUT space, not I_bounded by saturating in the INPUT space. A bounded output can have only Laurent-pole preimages. Its reported ranks dim I_cross=dim I_limit=7 and dim(I_cross+I_limit)=8 therefore imply dim I_bounded<=6 on precisely those reported low-four-jet families. Equal quotient dimensions do not remove this issue. Even when I_cross=I_limit (the reported s=0 family), equality with I_bounded needs a separate calculation.

A minimal model is B=(a,0), P=diag(1,a). Then K_O=O e2, I_cross=k e1, I_limit=k e2, and I_bounded=0. The direction e2 in the saturated output image requires the unbounded input a^(-1)e2. These are polynomial matrices; the exchange is not a failure of coordinates to be analytic.

This distinction is about a PRESCRIBED low-background path. It does not restrict paths with lower coordinates varying in additional directions. A full-jet implicit-function theorem can allow such variations and restore continuations that are absent with the background frozen. Thus a local smoothness statement for the actual stage-9 total variety is compatible with loss of bounded directions in this fixed-base relative fibre.

## 2. Exact affine compatibility and what a residue must check

For a fixed background arc, retain the affine lower system

    B(a)t(a)+d(a)=0.

A Smith form U B V=diag(a^nu_1,...,a^nu_q,0), with U,V invertible over O, gives an exact criterion for a bounded solution: (Ud)_i is divisible by a^nu_i for i<=q, and every trailing component of Ud is identically zero. Proof: substitute t=V z; each nonzero diagonal equation determines z_i=-(Ud)_i/a^nu_i, which belongs to O exactly under the divisibility condition; the other coordinates are free. This includes all required orders, not merely the first derivative B_1 t_0+d_1.

If a bounded particular solution t_* exists, bounded lower solutions are exactly t_*+K_O. A later residual P t+e at a=0 can therefore be modified by I_bounded, not by the larger saturated image I_limit. Its limiting obstruction is the class of P(0)t_*(0)+e(0) modulo I_bounded. Higher orders impose further conditions even after that class vanishes.

For a full affine linear family A(a)t+b(a)=0, the same Smith criterion directly computes the bounded solution condition. A regular Schur complement over F detects b in im_F A; it loses divisibility information unless its reconstruction formulas and their poles are retained. This is the exact location at which the proposed Fuchsian division must include affine sources and eliminated top coordinates.

If the physical parameter is X and a(X)=c X^m+..., c!=0, use O=k[[X]]. Powers a^nu have X-order m nu. If a is identically zero, this regular-side analysis says nothing. No simple-zero assumption is needed for the lattice lemma itself.

## 3. What U11 predicts and what it does not

At stage 10 use M63's nine z-rows in the order of `swarm/X39/moving_audit.md` Section 1b, and H=h+2s. The five crossing functionals are

    l1=e9, l2=e8, l3=3e6+e7,
    l4=e4+e5-12H e6,
    l5=e2+2e3-2H(e4-e5)-Omega/(2240hs) e6.

On X39's reported nonzero-strain families the saturated-limit annihilator is the zero-strain coordinate space

    span(e9,e8,e6,e7,e4+e5).

It contains l1,...,l4. Their spans are exactly the four-dimensional common annihilator because the two rank-seven images have rank-eight union. Thus the observed order-zero picture really is four shared functionals and one coordinate functional e6, while the genuine crossing fifth functional contains Omega. This is a statement about the reported HOMOGENEOUS images only.

It does not imply that F5 appears at the next a-order on actual jets. One must first find a bounded particular lower solution and check its affine source. A source b0 in I_cross can have e6(b0)!=0 (take the crossing X0 column, whose e6 entry is 2240hs); it passes all five crossing consistency tests yet fails the saturated-limit condition already at order zero. Whether the actual nonlinear source has the required cancellation is extra information. Even that cancellation does not ensure a bounded preimage, by Section 1.

Conversely if a full analytic residual R(X) vanishes to the necessary lower orders, differentiating a row functional gives (lambda R)'=lambda R'+lambda'R. At R=0 the second term disappears. After solving lower equations, only a reduced source b modulo im A is known, and lambda' b need not vanish. Precisely,

    (lambda b)'=lambda(b'+A't_*)  when At_*+b=0,

obtained by differentiating lambda A=0. This recovers the affine connection correction in X39 and explains why frozen inverse-x lifts can miss the fifth functional. It does not supply the nonlinear identity needed to decide its zero set.

## 4. The two special planes retain different meanings

Accepted formulas in X39 `structure.md` Section 5 and `plane_audit.md` distinguish:

- v=g-4h+4s=2a'(0). The factor v in the frozen fifth inverse-x lift measures first-order tangency to a=0.
- The other factor is P=5h+4s: inverse_x(2240hs l5)(X0_9)=4300800 h^2 s^2 P v. On P=0 that PARTICULAR frozen transfer defect vanishes. X39's P=0 moving-image control still has rank-seven images with rank-eight union. Therefore P=0 is not a full transverse regularity condition. No new nonlinear-cover meaning is established here.
- h=s makes the quadratic transverse flux Hessian scalar: diag(-v/2,-g/2)=-g I/2. The preserving operator g d_xx+v d_yy becomes g Delta_2, explaining the degeneration of X39's constant-operator presentation. Its relation to M46's cusp escape is still not derived. At h=s and hgs!=0, v=g and P=9h, so the first inverse-x defect is NONZERO.
- 2h+s=0 changes which harmonic column is a convenient pivot, but M63's rank-four z-image is unchanged while hgs!=0. h=0 and s=0 are genuine rank-chart changes and require their own source analysis.

Thus U9 and U10 are not the same degeneration; neither known factor makes U11's full affine problem disappear. A fixed-background bounded-input computation is a useful additional test, but only a varying actual stage-9 family can settle the brief's nonlinear transport question.

## 5. Completed bounded-input computation

`bounded_image.py` reuses X39's exact Q(a) triangular completion, saturates its kernel basis in the full input coordinate space, specializes, and compares I_bounded, I_cross and I_limit. It also computes the Smith valuations of P restricted to the regular kernel lattice. This is one PDE engine on X39's prescribed low-four-jet family, not an independent exporter and not an actual stage-9 solution curve. A completed output belongs in `runs/bounded_image_L10.txt`.

The command `SW_TIMEOUT=180 swarm/sw run X40 swarm/X40/bounded_image.py 2 3 5 10` completed with exit 0. The exact arithmetic gives

    dim K_O/aK_O=10,
    dim I_bounded=5,
    dim I_cross=7, dim I_limit=7,
    dim(I_cross intersect I_limit)=6,
    Smith valuations of P|K_O: 0,0,0,0,0,1,2.

The script verifies B(0)K(0)=0, full rank of the reduced domain lattice, both image inclusions, generic rank seven, and agreement of zero Smith exponents with rank five at zero. Evidence: CLAIM, exact Q(a) computation using X39's one PDE engine and one lattice implementation on that one low-background family. This is stronger than the general upper bound in Section 1 but no all-background assertion.

Equivalently the relative residual module on this prescribed family is

    coker(P|K_O) = O^5 direct-sum O/(a) direct-sum O/(a^2).

Output saturation discards the torsion summands of total length three. In Smith coordinates, after the five free obstruction functions vanish, bounded affine reconstruction still requires one numerator divisible by a and another by a^2: two constant cancellations and one first-derivative cancellation. These orders make the Fuchsian issue explicit, but the actual affine numerators have not been computed. In particular the calculation does not identify either torsion coordinate with M63's F5 or prove that F5 is a first residue.

The bounded image visible in the printed matrix consists of the three z-free rows and the two c=1 directions spanned by z*x^5 and z*Re(x+i*y)^5; it has no c>=2 entries. Thus, on this family, the crossing K image (with c=2) and X0 image (with c=3) are precisely the two crossing image directions unavailable to bounded homogeneous lifts with this background path fixed. The saturated image recovers a c=2 direction and adds the nonharmonic c=1 direction, which accounts for rank seven and the rank-eight union with I_cross. This reading is an exact span comparison from the printed matrices and M63's triangular column formula, on hgs!=0 at this sample.


Actual stage-9 arcs now give a stronger test: see `actual_arc.md` for the converted witness backgrounds, the finite-precision rank proof, persistence of U11, and the raw-line affine source test. Those results are recorded there rather than duplicated here.
