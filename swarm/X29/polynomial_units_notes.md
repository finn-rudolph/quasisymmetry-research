# Explicit h!=0 localization of the a=0 two-parameter chart

`polynomial_units.py` is a separate subclass; the original parametric
exporter's default behavior is unchanged. For the physical map

    a=0, h=2+w, k=1, r=2, t=2s-2, W=4w,

it adds the explicit relation

    (w+2)*iv_poly0=1.

The chart is therefore exactly the open subset s*w*(w+2)!=0 of this
plane. In particular **h=0 is omitted** and must be computed separately.
This is not an exclusion result or a classification of all second jets.

## Proposition: the additional substitutions preserve this open chart

Work over Q, or a field in which every recorded constant denominator is
nonzero. For the normalization below assume additionally characteristic
not two. Let A be the polynomial ring of low coordinates and remaining
kernel coordinates, with all previously declared inverse relations
adjoined. Localizing at f=w+2 is represented exactly by

    A[v]/(fv-1).

This ring represents precisely f!=0; the map to A[f^-1] sends v to f^-1
and is an isomorphism. Thus the new guard removes exactly the f=0 component.

The affine pivot algorithm collects equations e=c*x+q, where x does not
occur in c or q and is neither a protected low coordinate nor an inverse
coordinate. It accepts a coefficient only after exact polynomial quotient
tests express it as a nonzero constant times powers of declared units
(including f). The recorded reciprocal is consequently an inverse in the
localized ring. In the f=w+2 chart the code additionally checks that the
product c*reciprocal reduces identically to one in the exact normal form
proved below. A failed test stops the computation instead of dividing.

For an accepted pivot, e=0 is equivalent to x=-reciprocal*q. Substitution
in all other equations and all reconstructed jet coefficients gives an
isomorphism between the original localized solution scheme and the graph
of this expression over the reduced equations. In particular no component
of the declared open chart is lost. The deleted equation follows from
the inverse relations. The algorithm never substitutes a selected low
parameter, so its projection coordinates remain the specified s,w.

Exact constant-coefficient row reductions preserve the equation ideal.
Top-level symbol reduction and final compatibility mode are inherited from
the audited exporter and are unchanged. Appending all polynomial inverse
relations to the exported equations is essential; the subclass does so,
including every variable appearing in those relations. Thus every later
solver must use those appended equations. All rational denominators and
all affine pivot coefficients/reciprocals are recorded in the metadata.
This proves equivalence on the stated localized chart. QED.

## Lemma: the cached normal form is exact and confluent

Put i=w^-1 and v=(w+2)^-1. In K[w,i,v], use the rules

    w*i -> 1,
    w*v -> 1-2v,
    i*v -> (i-v)/2.

The third relation follows by subtracting v*(wi-1) from
 i*((w+2)v-1); conversely the first two remain among the generators.
Hence all three generate exactly the original inverse-relation ideal.
Each rule strictly decreases total degree, so reduction terminates.
The leading monomials are wi,wv,iv. Their only primitive critical
ambiguity is wiv. Reducing first by wi gives v. Reducing first by wv
gives i-2iv, then v. Reducing first by iv gives (wi-wv)/2, then v.
Thus all pairwise overlaps resolve. Equivalently, all three S-polynomials
reduce to zero, so the rules form a Groebner basis for any graded order
with those leading monomials. The normal form is unique.

The implementation memoizes the expansion of w^a*i^b*v^c by those
three rules. It applies this linear normal-form map term by term.
The other inverse pairs s*iv_s=1 and rankW*iv_rankW=1 involve disjoint
variables, so their reductions commute with these rules. Their union
is again confluent. Consequently a zero output means membership in the
explicit inverse-relation ideal, not a sampled or floating cancellation.
The relation rankW=4w is retained separately; it is not silently used
as a substitute for any inverse relation. QED.

For a single monic linear unit w+c with c nonzero, the code uses the same
proof with the rules wv=1-cv and iv=(i-v)/c. Arbitrary explicitly listed
polynomial units are also allowed, but only Laurent reduction of the
original monomial units is then used; retained polynomial inverse
relations still make all accepted substitutions exact. No claim of a
canonical normal form is made for those more general guards.

## Stage-seven comparison and validation

Over Q with s,w nonzero, the unrestricted plane's stage-seven exporter
reported four affine substitutions, three residual equations and 58,976
reconstruction terms. On the additional h=w+2!=0 chart, the reduced
subclass makes six substitutions and leaves only the rank-coordinate
relation W=4w. It has 85,036 reconstruction terms and took approximately
7.7 seconds. This solves two previously retained compatibility equations
but modestly enlarges the expanded reconstruction. It is not a guarantee
that the higher-stage computation will be cheaper.

The earlier no-normal-form trial retained redundant inverse-identity
multiples, giving 155,960 reconstruction terms and three residual rows.
Those data are saved for comparison; the subsequent cached normal form
removes them exactly. The first raw-row audit attempt stopped on an overly
strict check that the normalized rank relation had coefficient exactly
+1 or -1. The equation was merely scaled by another nonzero rational;
the audit was corrected to test exact proportionality. This was an audit
normalization issue, not a change in the model or its scope.

## Reproduction

A higher-stage run, to be scheduled by the root agent as the sole heavy
process, is:

```sh
SW_TIMEOUT=1800 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/polynomial_units.py --stage 11 --pars 0,1,1,2,1 --free s,w --localize s,w --relations 'h=2+w;omega=2-s' --unit-polynomial 'w+2' --prime 0 --span --stop-terms 3000000 --tag a0_sw_hnz_Q > swarm/X29/runs/a0_sw_hnz_Q.txt 2>&1
```

Use prime 32003 or 32009 for separate finite-field models. These are
characteristic-specific computations, not a rational reconstruction.
The standard `parameter_eliminate.py` or `solve_slice.py` tools read the
resulting model, including its appended polynomial inverse relation.

The lightweight raw-row check is:

```sh
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/polynomial_units_check.py > swarm/X29/runs/polynomial_units_check_Q.txt 2>&1
```

The checker reconstructs the full seventh level and independently
reassembles the unfiltered original equations; it does not inspect only
the projected compatibility rows. Its final result and row count are
recorded in `runs/polynomial_units_check_Q.json` when it passes.

The corrected lightweight audit **passed**: all 308 original scalar rows
through stage seven reduce identically to zero over Q. Its JSON record
contains the physical map, explicit guards, remaining rank relation,
statistics and all pivot coefficients/reciprocals. The helper's audit
process ended normally. This validates the localized finite-jet chart;
it remains neither a stage-eleven decision nor a field construction.

## Protected rank-coordinate guards and the fixed umbilic slice

The subclass now also accepts polynomial units involving `rankW`, when
the W chart is enabled. `rankW` is already protected by its inverse pair
and is never an affine elimination target. This does not make W a
second-jet parameter: metadata lists it separately among allowed unit
coordinates. No arbitrary higher kernel coordinate may occur in a guard.
The CLI now accepts `--free ''` for a completely fixed second jet.

For (a,h,k,r,t)=(1,0,1,1,1), the guard `rankW+2` gives precisely the
complement of the separately studied W=-2 fiber, within W!=0. The same
localization proof above applies with w renamed rankW. Its cached normal
form is the identical three-rule Groebner basis for W,W^-1,(W+2)^-1.
The existing inverse pair is reused; no extra rank assumption is hidden.

The minimal extension is audited by `h0_unit_check.py`. Over Q at stage
seven, all 308 independently assembled original rows either vanish
identically (306 rows) or are divisible by the one retained compatibility
polynomial after clearing the explicitly invertible denominators (two
rows). For the latter test, the checker removes W and W+2 factors from
the cleared compatibility polynomial and uses exact polynomial division.
This is membership in its principal ideal after the stated localization.
All accepted reciprocal identities are independently rechecked. W remains
protected. The stage-seven result has five substitutions, one residual,
seven active residual variables and9561 reconstruction terms; it is not
an existence or exclusion result. Output: `runs/h0_unit_check_Q.json`.

A higher-stage command for the root's sole heavy-job slot is:

```sh
SW_TIMEOUT=600 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/polynomial_units.py --stage 11 --pars 1,0,1,1,1 --free '' --localize '' --relations '' --unit-polynomial 'rankW+2' --prime 32003 --span --stop-terms 3000000 --tag h0_Wp2_p32003 > swarm/X29/runs/h0_Wp2_p32003_build.txt 2>&1
```

A result from that command has the explicit hypotheses W*(W+2)!=0.
It must not be reported as covering W=-2 or arbitrary umbilic second jets.
