Last updated 2026-11-22 18:10 by X41 (Codex)

# The nine stage-10 resonances are rigid even when parameters move

Evidence: written exact argument using the independently checked arithmetic in
theorem.md and the conditional finite-flat family; awaiting referee review.
This upgrades the fixed-parameter scope of theorem.md. It does not assume the
nine constructed points exhaust all Sigma10, either at (1,6) or globally.

## 1. Statement and inputs

At every one of the nine constructed stage-10 resonances over (h,g)=(1,6), and
at every value of its free a7 coordinate, the full nonlinear stage-10 germ
contains only symmetric points even if h,g and all background coordinates are
allowed to vary. This includes formal and ramified/Puiseux arcs.

Furthermore, there is a Zariski-open parameter neighborhood of (1,6) on which
the same local statement holds at all nine points of the constructed family.
An expanded equation for the complement is not supplied here. A finite-module
rank-locus description is given in Section 4.

The exact inputs are these, each established in the cited source:

- At the nine algebraic points over (1,6), ranks of J, [J,Da], and [J,Da,Q]
  are 18,23,24. Here Da has columns (D_aj J)v for j=2,...,7, and Q=Q(v,v).
  These are characteristic-zero ranks, not just modular observations: theorem.md
  gives the finite-algebra rank lift and the exact upper bound23, using two
  independent exporters at two primes.
- The conditional F/G family is finite locally free of rank9 on
  g(6h+g)(2h-g)!=0, with the original reconstruction guards retained.
  See parameter_structure.md Sections 3 and 6.
- At (1,6), the graph coordinate X=a2 is valid and its degree9 polynomial is
  squarefree. Thus the conditional family is etale over the parameter base in
  a neighborhood of each of the nine points. nonic_motion.py checks degree,
  squarefreeness and gcd(P,U)=1 exactly. These are the same nine constructed
  backgrounds: their exact candidate formulas and reconstruction maps agree
  with the construction in theorem.md; both degree9 presentations give the
  conditional branch, with the graph maps specified in the stored identities.
- The exact top-coordinate product of theorem.md Section 2 holds for h!=0.

## 2. The two parameter derivative columns add no rank

First fix a7=0. Write y=(a2,...,a6), p=(h,g), and let v_s0=1. On each local
etale sheet of the constructed family, y=y(p) and v=v(p) are regular analytic
functions, or formal functions in the completed local ring. Their exact
identity is

    J(y(p),p)*v(p)=0.

Differentiate in either parameter direction p_i:

    (D_pi J)v = -J*(D_pi v) - sum_j (D_aj J)v*(D_pi a_j).

Since v_s0 is identically1, D_pi v has zero s0 component. Hence each of the
two new columns (D_h J)v,(D_g J)v lies in the column span of [J,Da]. This is
an exact tangent identity; it does not infer a parameter derivative from a
pointwise row normalization. Therefore the augmented ranks at all nine points
are still

    rank[J,Da,Dh,Dg]=23,
    rank[J,Da,Dh,Dg,Q]=24.

The nonzero quadratic class found with fixed parameters cannot be canceled by
allowing h,g to move along these sheets.

## 3. Smooth full resonance germ and nonlinear exclusion

The full normalized stage-10 incidence has 18 free normal coordinates after
v_s0=1, six symmetric background coordinates a2,...,a7, and two parameters:
26 variables in total. Its Jacobian is [J_without_s0,Da,Dh,Dg]. On a normalized
kernel point the s0 column of J is a combination of its other columns, so this
Jacobian has rank23. Its Zariski tangent space has dimension3.

The constructed etale degree9 family times the exact free a7 line supplies a
smooth three-dimensional subscheme through each point. The full local incidence
has dimension at least3 and embedding dimension3, hence its local ring is
regular of dimension3. The constructed subscheme has the same local germ.
This proves local full-scheme equality at these points without a global
low-normal necessity theorem.

Now apply the quadratic local-rigidity lemma of structural_analysis.md and
theorem.md, taking the background variables to include h and g. Its hypotheses
hold: J has a one-dimensional kernel with v_s0!=0, the normalized resonance
scheme is smooth, and Q is outside the span of its normal and background
derivative columns. The blow-up chart x=s0*eta therefore contains no branch
with s0!=0 through the lifted resonance. Any nonsymmetric formal arc would
have leading normal vector in ker J, whose s0 component is nonzero, so it
would lift to this chart, giving a contradiction. The lemma permits ramified
motion tangent to the smooth resonance scheme.

The exact a7-product coordinate change is regular for varying h near1. It
transports the conclusion from a7=0 to every finite a7 and permits a7 to move
or approach its limiting value with arbitrary ramification. This is a local
statement at finite backgrounds, not a uniform estimate as |a| tends to infinity.

## 4. A parameter-open version

Restrict the parameter base to originalD*(6h+g)*Res_X(P,U)*Disc_X(P)!=0.
The constructed algebra is finite etale of rank9 there. Set a7=0 using the
exact product. On this algebra, form J and [J,Da] and append Q. The closed
rank-failure loci are cut out by the relevant 18-,23-,24-minors. Their union
is closed in the finite cover, so its image in the parameter base is closed.
The exact ranks at all nine points over (1,6) show that this image misses (1,6).
Its complement is the asserted nonempty Zariski-open neighborhood.

On this open set, the exact free-a7 product places Da7 in im J. The five
remaining background derivative columns therefore bound [J,Da] by18+5=23.
The etale tangent identity then bounds [J,Da,Dh,Dg] by23; the
listed minors give ranks18,23,24. The proof of Sections 2 and 3 applies to all
nine sheets. The closed image can equivalently be defined by a finite-module
Fitting ideal, or by multiplication matrices after the nonic graph reduction.
This gives a precise algebraic definition of the exceptional locus but does
not report a computed expanded eliminant or its roots.

This theorem concerns the germs at the constructed family. Additional full
Sigma10 components away from those germs, original guard strata, and the
global finiteness/location of Gamma11 remain open questions in the lane.
