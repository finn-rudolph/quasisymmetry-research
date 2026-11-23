Last updated 2026-11-22 20:40 by X41 (Codex), structural assistant

# Structural reductions on the four remaining original guard lines

Evidence: exact rational polynomial identities and resultants, not yet independently replayed. No Groebner solver is used here. The lines are g=r*h for r=-16,-8,2,8 with h!=0.

## Original equations and invertible offsets

`guard_offsets.py` starts from the separately reduced ORIGINAL systems `runs/guard_affine_<line>.json.gz`. Their tau-unit background pivots remain part of the source equivalence. Set h=tau, g=r*tau, z=tau^-2, A=a2/tau^3, B=a3/tau^5. Each active low normal is written as its regular candidate value plus an independent offset, with its weight factored out. The regular candidate numerators and denominators are read from `candidate_regular.json`; none of their low-normal equations is imposed.

The normal weights are2 for s1 and ni2,1 for nr2,3 for nr3, and4 for s2 and ni3. The active normal triples are (s1,nr2,nr3) at r=-16 and (nr2,nr3,ni2) at r=-8,8. At r=2 there are four active normals (s1,s2,ni2,ni3). Every row's exact weighted identity and offset image are retained. Only nonzero rational constants and powers of z are removed as units. Thus these are invertible coordinate changes on the entire original line, without background guards.

## Quadratic and cubic module consequences

`guard_offset_module.py` treats every zero-constant row of offset degree at most d as a coefficient vector of all monomials of degrees1 through d. It eliminates nonlinear columns by polynomial row combinations. Exact gcds are used only to construct polynomial multipliers; row normalization removes only rational*z^k units. Therefore every recorded linear consequence holds even where its pivot coefficients vanish.

For d=2, the resulting maximal minors share a polynomial K of A degree7, B degree3 and z degree9. It has102 terms on r=-16,-8,8 and101 terms on r=2, with an additional z^6 unit factor on r=2. A necessary minor equals K times a parameter unit, so candidate necessity follows off K. The stored quotients specify the exact implication; no multivariate gcd is treated as a unit-ideal certificate.

For d=3 using ONLY the original rows, with no offset-monomial products, the shared K factor disappears. The resulting maximal-minor gcd is1 at r=-16,-8,8, and a selected120-minor subset at r=2 has gcd z^6. The number of distinct linear rows is9,12,20,9 respectively. These facts prove that the rank-drop locus has no hypersurface component on z!=0, but do not prove it empty or give a finite parameter projection by themselves.

All cubic module stages finish in0.3–0.8 seconds below41 MB; the minor calculations take1–4 seconds below56 MB. Full row-operation traces and minors are in `runs/guard_module_<line>_d3.json.gz` and their `_rank` files. The r=2 file is explicitly named `_rank_subset` and does not claim enumeration of every minor.

The larger r=-16 cubic module including products of lower-degree rows reached the authorized light-work memory boundary after28.7 seconds and saved a partial trace. It gives no negative mathematical conclusion. The much smaller no-product calculation above supplied the useful additional linear consequences. Its incomplete competitor is not needed for any current rank statement.

## Exact projection to a small cubic curve

`guard_rank_elim.py` chooses a necessary quadratic-module minor, reduces further cubic-module minors by it, and removes only z powers and rational constants. Exact B-resultants are necessary equations on the (A,z) projection of the rank-drop locus. Minors omitting the smallest matrix rows are retained to avoid an automatic missing case when one anchor row vanishes. Only resultants that change the running gcd are saved in full; the other tested pairs are summarized.

On each of the four lines the selected necessary plane equations have a common gcd Q_r(A,z) with22 terms, A degree3 and z degree6. The exact polynomials, quotient identities, resultants and source indices are in `runs/guard_rank_elim_<line>.json.gz`.

This is not yet a finite parameter container: the curve Q_r=0 can dominate the z-line. Over Q(z), however, the plane equations generate the principal ideal (Q_r) in the PID Q(z)[A], up to a nonzero rational-function unit. Therefore any rank-drop component dominating the z-line must lie on this degree-three A cover. Additional isolated (A,z) points away from Q_r can occur; they have finite z projection and do not affect a generic-z exclusion argument.

The next step is exact arithmetic over Q(z)[A]/(Q_r): reconstruct B from the necessary minors, find the remaining offset kernel, and impose the constant-bearing ORIGINAL rows. An exact generic-z unit certificate would prove only finitely many exceptional parameters on that line. If rational heights become expensive, a finite base model over the DVR Z[z]_(p), combined with projective compactification of the remaining offset scalar and exact arithmetic over F_p(z), can give a sound characteristic-zero generic exclusion by `finite_projective_lift.md`. All monic-cover and infinity checks are required; an arbitrary modular affine unit ideal would not suffice.

The offset-zero original constant equations also need a direct generic-z exclusion or a verified coverage argument. No completeness or parameter-finiteness theorem for these four lines is claimed yet.
