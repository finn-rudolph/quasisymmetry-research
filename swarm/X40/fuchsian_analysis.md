Last updated 2026-11-21 20:39 by X40

# Line transport: analytic scope, tangencies, and the identically-zero branch

Status/evidence: written hand arguments below are CLAIMs pending a referee; the small polynomial restriction in Section 5 is exact relative to M25's stored row coefficients, with no independent exporter. No new nonexistence statement is asserted.

## 1. What can replace the finite input of Theorem A

M27 `theorem.md` Section 3 applies (AX) only to the 10-jet of the actual analytic solution in its hypotheses. Therefore each part of (AX) can be weakened separately to the corresponding assertion on analytic solution germs. In particular, it suffices to replace finite (AX)(i) by

> (AX)(i)^an: an analytic stellarator-symmetric solution germ with a crossing a(0)=0 and k(0)g(0) != 0 has s(0)=0.

This replacement leaves (ii-a) and (ii-b) as hypotheses, or replaces them by their analytic versions too. Analytic (i) **alone** does not supply all of Theorem A's input: it supplies s(0)=0, whereas M27 Lemma F requires s(0)=s'(0)=U(0)=U'(0)=0. The current open first target of (ii-a) cannot be silently removed. Proof of the replacement is direct: use analytic (i) on the solution germ; use (ii-a), then (ii-b), on its stage-10 jet; apply the unchanged proof of M27 Lemma F and Theorem A. The implication finite (i) => analytic (i) is immediate. Its converse requires an extension theorem and is not established.

This is also a useful warning about the phrase “the analytic version suffices for Theorem 1”: it means “suffices in place of the (i) part of its existing finite hypothesis,” not “settles Theorem 1 by itself.”

## 2. Closure does not require a simple zero of a

Let J_L be a full finite-dimensional space of invariant line jets, including the top coordinates eliminated on the regular chart, and include all varying parameters as coordinates. Let V_L be the polynomial stage-L solution set on the open set k g (1+a^2) != 0, and put

    C_L = closure in J_L of (V_L intersect {a != 0}).

Closure can mean analytic closure for a necessary condition, or Zariski closure (a weaker necessary condition). For an analytic line solution, its recentered L-jets j_L(X) satisfy the stage-L equations and vary analytically with X. If a(0)=0 and a is not identically zero, its zero is isolated after shrinking the interval: a(X) != 0 for 0<|X|<epsilon. Hence j_L(X) belongs to the regular set for such X and tends to j_L(0). Therefore j_L(0) belongs to C_L. This proves the implication for a zero of **any finite order**; a'(0) != 0 is unnecessary.

The distinction is that a'(0) != 0 is needed to use a itself as an unramified local independent variable, by the inverse-function theorem. If a(X)=c X^r+..., r>1, one can still use an analytic X-arc, or a ramified a-parameter, and the closure implication remains valid. The same proof using a formal arc works for formal solutions and Zariski closure: every polynomial vanishing on the regular locus vanishes on the generic point of the arc, then at its special point.

Case table:

| Type of a | Closure implication | Additional issue |
|---|---|---|
| a'(0) != 0 | yes | a is a local coordinate |
| finite zero order r>1 | yes | a is ramified; simple-a Fuchsian formulas need rescaling |
| a identically zero | no implication from the a != 0 locus | separate branch |

**Parameters must vary.** A genuine recentering varies k,h,g,s; pointwise dilation setting k=1 changes the normalized h,g,s too. Therefore excluding a point only from the closure of a family with (h,g,s) frozen does not exclude an analytic germ through that point. One needs the closure of the total family, or an additional result identifying total closure with the frozen slice near the point. This limitation applies to a negative slice test; a positive slice lift is automatically a positive lift in the total family.

The normalized contact direction is explicit. Put K=k(X), and for a function f of dilation weight w write fbar_j=f^(j)/K^(w+j). Reparametrize by d tau/dX=K. The chain rule gives

    D_tau fbar_j=fbar_(j+1)-(w+j) kbar_1 fbar_j.

Indeed differentiation before dividing by K gives f^(j+1)/K^(w+j) minus (w+j)f^(j)K'/K^(w+j+1), and K'/K^2=kbar_1. The weights are w(a)=0, w(k)=w(h)=w(s)=1, w(g)=2. In particular, on the normalized chart,

    D a=a1,  D h=h1-k1 h,  D g=g1-2k1 g,  D s=s1-k1 s,  D k0=0.

For a homogeneous residual of weight d, the dilation correction is minus d*k1 times that residual. It vanishes on its zero locus, so this normalization does not remove the contact-tangency obstruction. This derivation concerns the invariant line variables k,h,a,g,s; coordinates of a moving spatial frame require their own frame corrections.

**Closure is not contact transport.** Even a full-jet arc of stage-L solutions can choose successive jets independently. It need not satisfy d_X f_j=f_(j+1), the identities that make it the recentering of one function. Thus membership in C_L is necessary but not sufficient for an analytic solution. A smoothness proof showing every crossing sheet is in C_9 would dispose of stage-9 closure exclusion, while leaving stage-10 tangency and higher compatibility untouched.

## 3. The geometry of the tangential and a-identically-zero cases

Use M25's e_perp=e_x cross e_par, B=b e_par and u=(e_par-a e_perp)/b. With the convention grad psi=u cross B one gets

    grad psi on the symmetry line = a e_x,   so psi'(X)=a(X).

Indeed e_perp cross e_par=-e_x. The witness equations imply a local psi because curl(u cross B)=0. Reversing the flux convention changes both signs and none of the conclusions.

For a crossing on a closed axis that is a strict local extremum set of psi, a cannot vanish identically: a=0 on an interval would give psi=psi(axis) there, while that interval has points off the axis (B is nonzero and perpendicular to the symmetry line at the crossing). This is exactly the geometric argument of M24 `theorem.md` Section 6, and does not use a finite jet decision.

There is a sharper local statement. Analyticity and the strict extremum imply

    psi(X)-psi(0)=c X^(2m)+O(X^(2m+1)),  c != 0, m>=1,
    a(X)=2m c X^(2m-1)+O(X^(2m)).

Proof: the first nonzero Taylor term of a real analytic function of one variable which has a strict extremum at zero has even degree; the function is not constant by the preceding argument. Thus a has odd finite vanishing order. Under the definite transverse Hessian hypothesis, m=1 because e_x is normal to the axis and Hess psi(e_x,e_x) != 0; consequently a'(0) != 0. For the broader local hypotheses of M27 Theorem A (without a strict extremum), neither this exclusion of a identically zero nor the odd-order conclusion is available.

At a crossing, (E0) gives

    2k0 a'(0)=g0-4k0 h0+4k0 s0.

In the k0=1 normalization this is 2a1=g-4h+4s. Consequently:

- on h=s with g != 0, the crossing is automatically transverse: a1=g/2;
- on the tangency locus a1=0 with g != 0, h != s;
- if a identically vanishes, (E0) becomes g=4k(h-s) along the whole interval, so this branch lies off h=s wherever k g != 0.

Hence the h=s degeneration U10 and the a1=0 tangency are distinct issues on the nondegenerate crossing chart. Nothing here explains the rank drop on 5h+4s=0.

## 4. What the Fuchsian description does and does not currently provide

On s a h g k != 0, M25 Proposition 5 solves g''' and k'''' and the hidden relation CA solves h''', producing a rational vector field on twelve phase variables. Its displayed denominators contain a and a^2. A simple zero a~a1 X therefore produces apparent poles of orders one and two in this chart. Calling the complete nonsymmetric system regular-singular/Fuchsian requires an index reduction or a blowup that removes the apparent double pole. No such reduction for s0 != 0 is proved by M27 Lemma F.

M27's induction is different and stronger on its own stratum: it compares an actual solution with the exact symmetric family s=0, m''=0, with the same arbitrary function a. At perturbation order j>=2 the nonlinear remainders are higher order and the displayed universal indicial factors force the perturbation to vanish. The starting condition s=O(X^2), m''=O(X^2) is essential. One cannot set j=0 in that calculation to treat s0 != 0: the Taylor expansions, remainder inequalities, and background identity used in the proof then do not give the claimed conclusion.

M64 Section 6 gives the algebraic substitute at nonsymmetric crossing jets: four unit pivots from transverse levels 1 and 3, five free low data, and the newest dependent direction F caught at a later stage. This determines finite coefficients order by order on its stated h g s !=0 chart. It does not establish convergence or give an independently derived characteristic polynomial of the nonlinear singular vector field. It does explain why a nonsymmetric indicial calculation which omits the moving a-direction loses information: F contains d/da as well as d/d(Im m) and d/ds.

If the level-5 residual along a level-(1,3) line solution is e(X) in R^5, then stage 9 imposes e(0)=0 and stage 10 imposes e'(0)=0. These conditions alone give no general implication e''(0)=0 without a differential-ideal/tangency identity. Stage 11 contributes e''(0) plus the seven level-7 values; stage 12 contributes e'''(0) plus their seven derivatives. Thus the new obstruction counts 12,12 (and 21 at stage 13) reflect the appearance of genuinely new transverse information. An analytic solution of *the full level-5 equations along an interval* already has all derivatives of e zero by definition; that formulation cannot decide stage-10 nonexistence.

## 5. Small exact check on the a-identically-zero branch

`a_zero_reduction.py` substitutes a_j=0 and g_j=4 d_X^j[k(h-s)] into M25's five stored L13 rows. It uses exact rational arithmetic and prints the SHA256 of its source polynomial file. Output: `runs/a_zero_reduction.txt`; no active process remains. This is one engine and a restriction, not a nonexistence certificate.

An independent transcription of the displayed M25 (E1), specialized by hand to this branch, gives the same relation: its left-minus-right residual is 4 k^2 times the following bracket, while the stored principal row is -8 k^2 times it. The script checks this exact identity. This is a consistency check between the printed equation and the stored rows, not an independent full exporter.

The bracket is

    -4h^4-13h^2 k^2+2k(3h+s)h'
    +20hk^2 s-2k(5h+s)s'-4h k' s
    +5k^4-9k^2 k'+4k^2 s^2+4(k')^2-4k' s^2.

Thus this restriction does not make the principal equation identically equal to a strain-zero condition; it is still a differential equation (generically solving s'). The higher rows have 105,63,107,176 terms. Their displayed highest derivative coefficients all contain h-s where present, as expected since g=4k(h-s). No all-stage branch exclusion or additional indicial condition was obtained. The new factor 5h+s in this particular principal-row choice is not the transfer factor 5h+4s, and should not be conflated with U9.

## 6. Consequence for the proposed route

The strongest clean reduction currently available from these arguments is: a closure exclusion on the **total full-jet family** at any stage implies analytic (i) for crossings with a not identically zero; for nested-torus/strict-extremum hypotheses that covers all relevant crossings, and definite Hessian even guarantees transversality. This is weaker than finite (i), and it still has to be combined with (ii) to recover M27 Theorem A. The actual mathematical work is proving the closure exclusion or contact incompatibility; these arguments supply neither. They remove unnecessary tangency cases and expose the parameter-freezing and missing-contact hazards in a proposed proof.

## 7. An all-stage nonresonance block from the accepted canonical image

This section goes beyond the finite M64 checks by using X39's indeterminate-degree CF identity, which has been accepted in the fact graph. It gives an exact all-stage rank statement. Its interpretation as a full formal solution theorem needs the bridge specified below.

For L>=9 put m=L-7, H=h+2s, t=36h(2h+s), and use X39's four columns A_m,B_m,C_m,D_m. Project them onto the four coefficient rows of transverse levels1 and3:

    x^(m+2) z,  x^m y^2 z,  x^m y z^2,  x^m z^3.

Writing C2=binomial(m+2,2), C0=binomial(m,2), their matrix is

    [ 1       1       -2H                c_m               ]
    [-C2      0       -2H(1-C0)          t+c_m(1-C0)        ]
    [ 0       0        m+1              -6H                ]
    [ 0       0        0                 1                 ].

Its determinant is

    C2*(m+1) = (m+2)(m+1)^2/2.

Proof: R_j=x^j-binomial(j,2)x^(j-2)y^2+..., S_j=j*x^(j-1)y+..., and r^2 R_m=x^(m+2)+(1-binomial(m,2))*x^m y^2+.... Substitution in CF gives the displayed matrix. It is block triangular and its upper-left determinant is C2. Therefore it is invertible for every integer m>=2 in characteristic zero. The raw directions have the nonzero scales given in X39 `allstage_work.md`: G has a factor s, SB a factor g, K a factor h, and X0 a factor h s, times integer falling factorials with no positive-degree zeros in this range. Thus h g s !=0 is sufficient, with no further low-data guard.

This determinant is independent of Omega, alpha, beta, H, t and c_m. In particular, h=s, 5h+4s=0, 2h+s=0, and g-4h+4s=0 do not cause a loss of rank of this four-row correction block. This precisely excludes those planes as parameter resonances of the **projected frozen tail block**. It does not say that the nonlinear regular-chart vector field has been put into Fuchsian normal form.

The corresponding finite-coordinate count is worth keeping explicit. In M25's chi-only stage-L truncation at fixed k0=1,h0,g0,s0,a0=0, harmonic elimination and (E0) leave

    (L-2)+(L-2)+(L-3)+(L-4)=4L-11

nonharmonic coordinates. Levels1 and3 contribute

    (L-4)+3(L-6)=4L-22

rows for L>=7. When these pivots are full, the finite L13 fibre has dimension11, independent of L. At stage9 its coordinates are the five persistent low coordinates (k1,h1,k2,g1,g2) and six transient top coordinates (g5,k6,h6,g6,k7,h7). M64's smaller witness/line filtration records five low coordinates plus the newest dependent F; that should not be confused with all the transient top directions of the chi-only truncation.

What would prove unique formal L13 completion from five low data: (a) the finite seed elimination through stage8 is valid on the hgs chart; (b) the above homogeneous corrections act on *every* L13-only partial jet, not merely the full sliding fibres in the statement of X39's theorem; (c) after solving each new block, all remaining freedom has strictly increasing jet order, so every fixed coefficient is eventually determined. Under these hypotheses, recursive affine elimination produces compatible coefficients, every finite-order coefficient stabilizes, and the resulting formal series solves L13; applying the same pivots to the first differing coefficient of two solutions gives uniqueness. No analytic convergence follows merely from the existence of these formal recurrences.

The likely bridge in (b) is high-tail degree locality: X39's responses through three succeeding levels depend only on the low four-jet, and the M64 gauge identities identify their projected residuals with the line rows. Omitted higher transverse residuals should not alter these lowest four rows. However the accepted CF theorem is explicitly stated for full sliding fibres, and the directly checked line dictionary stops at stage11. This note does not silently promote that locality argument to a proved all-stage formal-completion theorem. A complete proof must write the partial-jet version of the gauge reduction (or an explicit all-stage recurrence) and verify (c). The new exact determinant is available for that proof.

`l13_numeric_tail.py` passed this small check, fixing the five persistent data at (11,13,17,19,23) over F_65521 and retaining only normal levels1,3 through stage12. There is no leftover compatibility row at any checked stage. The six transient coordinates at stage8 are (g4,k5,h5,g5,k6,h6); at stage12 they are (g8,k9,h9,g9,k10,h10), and every intervening stage shifts the list upward by one. The supporting log is `runs/l13_numeric_tail.txt`. The initial support audit was corrected to treat the degree -1 of a zero polynomial as absent support (the condition is degree>0); the completed check passes. This is a CLAIM using exact arithmetic at one finite-field parameter/data point, not the missing all-stage bridge or a convergence theorem.
