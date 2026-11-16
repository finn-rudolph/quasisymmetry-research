# Generic pressure-module reduction and the E=0 complement

Current status: the entire E=0 subchart is now excluded over Q on
its original specialized guard. The L=0 proof is
`resume_generic_E0_l0_proof.md`; the complementary proof is
`resume_generic_E0_main_proof.md`, with a complete independent audit
passing in2.89s. The E!=0 generic system remains unresolved. Sections
below retain the chronology of earlier probes and are superseded by
these exact certificates wherever they describe E0 as undecided.
The finite formal P5, unit circular base, stellarator symmetry, pure mode2,
eta*nu!=0 and particular-beta hypotheses are exactly those of
`scope_chart_cover.md`. All real physical points have x=nu^2>0,y=eta^4>0.

The previously audited generic-h chart has the guard

    g=x*y*D1*D2*D3*Z !=0,
    D1=2y-1-w, D2=2y-2-w, D3=y-1-w,
    Z=x(y-1)(3y-2w)-y.

It consists of a cubic F(p,w,x,y) and five equations
u_i(p,w,x,y)h+v_i(p,w,x,y)=0. The exact coefficients are in
`runs/generic_h.json.gz`; they define F and the five rows without an
unwritten truncation. The pressure leading coefficient is exactly

    lc_p(F)=48*y^6*(y-1-3w)*D3^2.

Thus the only new divisor needed for pressure reduction is E=y-1-3w.
Pressure reduction alone is not a substantial total-degree improvement:
the resulting five equations have pressure degree2, but total degrees
16,16,23,25,24, with465,531,1955,2557,2462 terms. The useful consequence
is a simultaneous elimination of p and h by a small coefficient matrix.

## 1. Six-column module on E!=0

Work over A=Q[w,x,y,1/(gE)] and put a=lc_p(F), a unit of A.
For each original row f_i, ordinary polynomial pseudo-division gives

    a^k*f_i=Q_i*F+r_i,     degree_p(r_i)<=2.

Since F is independent of h, every r_i remains affine in h. The
exporter removes only nonzero rational constants and powers of the
declared guard factors; all such factors are units of A. It verifies
the displayed identities by polynomial subtraction. Consequently
F=0 together with these reduced rows is exactly equivalent to the
original generic-h system on gE!=0. The input is
`runs/resume_generic_reduced.ms`, seven equations in six variables.

Also reduce p*r_i and p^2*r_i modulo F, clearing only powers of a and
the same units. Extract their coefficients in the six monomials

    (h*p^2, h*p, h, p^2, p, 1).

This gives a15-by6 matrix M(w,x,y). At any solution the nonzero vector
(hp^2,hp,h,p^2,p,1) is in its kernel, so every6-by6 minor of M vanishes.
This is a necessary condition with no new geometry-column pivot.
It need not be sufficient: arbitrary kernel vectors need not have the
specified monomial form, and a projective h solution may be at infinity.
For an exclusion by a unit ideal, this weakening causes no problem.

`resume_generic_module.py` saves all exact row identities and the
matrix in `runs/resume_generic_module.json.gz`. At three guarded points
over F_32003, the matrix has rank6 and the row tuple(0,1,2,5,6,4) is
independent. These are exact modular point checks, not an exclusion of
the parameter variety. A next elimination can use a few small minors
in w,x,y; computing every one of the5005 maximal minors is unnecessary.

## 2. Complete E=0 specialization

If E=0, then w=(y-1)/3. Direct identities give

    D1=(5y-2)/3, D2=5(y-1)/3, D3=2(y-1)/3,
    3Z=Zhat=x(y-1)(7y+2)-3y.

Therefore the original generic guard becomes exactly

    g0=x*y*(y-1)*(5y-2)*Zhat !=0.

Substitution uses the constant denominator3, so it discards no finite
point. It specializes every original equation, including all five
geometric rows. The full branch is
`runs/resume_generic_E0simple.ms`, with five variables(sat,h,p,x,y).
The larger original specialized saturation in `resume_generic_E0.ms`
is equivalent to the simpler one because both assert precisely g0!=0;
the saturation variable itself has no physical meaning.

The specialized F has pressure degree2 and leading coefficient

    -36*y^4*(y-1)*(5y-2)*L(x,y),

where

    L=8255*x^2*y^4+5050*x^2*y^3-33090*x^2*y^2
      +23302*x^2*y-3517*x^2+41040*x*y^3-53136*x*y^2
      +5832*x*y-216*x-2916*y^2+972*y.

The split L!=0 / L=0 is retained explicitly. The full L=0 branch is
`runs/resume_generic_E0lc0.ms`; it has the original E0 equations,
the equation L=0(up to a nonzero sign), and saturation only by g0.
No L=0 point is discarded on the grounds that a generic pressure
coefficient was inverted.

## 3. Four-column module on E=0,L!=0

On g0*L!=0, repeat the preceding exact pseudo-division, now by the
quadratic F. Reducing each of the five original rows and its product
by p gives a10-by4 matrix N(x,y), in monomials

    (h*p,h,p,1).

Every actual solution gives a nonzero kernel vector, so every4-by4
minor vanishes. The following five minors were computed exactly over Q:

| Rows(zero-based) | Nonzero terms | Total degree after guard removal |
|---|---:|---:|
|0,1,2,3|699|65|
|0,1,2,4|654|63|
|0,1,2,6|724|66|
|0,1,2,8|724|66|
|0,2,4,6|723|66|

The four-column matrices use ordinary polynomial coefficients. The
exporter computes each determinant by fraction-free elimination with
an exact zero-remainder assertion at every division, then removes
only factors of g0*L and nonzero rational content. Removing these
factors preserves the necessary zero condition on the declared chart.
The exact polynomials, full matrix, source-row labels, pseudo-division
identities and removed factors are in
`runs/resume_generic_E0module.json.gz`. The three-variable necessary
system is `runs/resume_generic_E0minors.ms`; its saturation is g0*L.
The complete generation took0.72s. No solve result is asserted here.

These minors are a smaller target than the generic trivariate module:
they involve only x,y and can use the exact resultant/degree-certificate
method already successful on D1,D2 and D3. If the necessary ideal is
nonempty, those points still need testing in the original full branch.
An emptiness result for this chart must be combined with the separately
retained L=0 branch before declaring E=0 excluded.

The separate `resume_generic_audit.py` completed in0.40s. It checks five
initial and fifteen multiplied generic row identities, independently
specializes all seven source equations by a Horner recurrence, verifies
the exact E0 guard relation, checks all ten four-column module identities,
and reconstructs all five determinants by their24 signed products.
Every polynomial equality holds over Q. Its authoritative results are
`runs/resume_generic_audit.json` and `.txt`, with `verified=true`.

## 4. Recommended next work and replay

All commands run from the repository root through `swarm/sw run X30`,
with `PYTHONDONTWRITEBYTECODE=1`; source paths are under X30 only.

1. `resume_generic_module.py` rebuilds the generic matrix, exact
   pressure-reduced main chart and exact E=0 specialization.
2. `resume_generic_E0module.py --minors` rebuilds the E0 charts and
   five bivariate necessary minors.
3. Use `solve_local.py` on `runs/resume_generic_E0minors.ms` and
   `runs/resume_generic_E0lc0.ms`, with independent prefixes and bounded
   time/memory, to decide which branch deserves a Q certificate.
4. The full generic system remains `runs/generic_h.ms`. Its module
   matrix may be used to eliminate p,h simultaneously; no full generic
   determinant or solve was completed in this review.

The unresolved generic set, the zero-transform limit, asymmetric bases
and additional resonant-beta branches are not settled by these reductions.

## 5. Bounded solver probes after the reduction

Both complementary E0 systems report the unit ideal at primes32003 and
65521, and in msolve's rational mode:

| System | Typical elapsed time | Outcome |
|---|---:|---|
|Five necessary minors, g0L!=0|2.2s|reported basis[1]|
|Full source with L=0, g0!=0|0.4s|reported basis[1]|

The authoritative modular runs use prefixes
`runs/resume_generic_E0minors_safe32003`, `_safe65521` and
`runs/resume_generic_E0lc0_safe32003`, `_safe65521`. These explicitly
reduce all coefficients modulo the prime before solver input and verify
every emitted monomial independently. The earlier unreduced `_p32003`
and `_p65521` outputs are obsolete because the installed msolve reader
has a confirmed large-integer finite-field input error; see
`resume_generic_parser_issue.md` for the decisive one-variable example.
The rational-mode outputs have suffix `_Q` and remain solver reports.
This is a CLAIM: verified modular inputs with unit solver output and
rational multimodular solver output. No rational ideal-membership
certificate has yet been produced, so no characteristic-zero E0
exclusion is asserted.
All these solver processes ended normally before this entry was written.

## 6. Further bounded exact-Q attempts and generic modular minors

`resume_generic_lift.py` attempted an exact rational Singular `liftstd`
certificate for the full E0simple input and then the separate E0,L=0
input. Each reached its30s bound without any certificate output. The
logs and status files have prefixes `runs/resume_generic_E0simple_lift`
and `runs/resume_generic_E0lc0_lift`. Their recorded result is rc124,
`verified_identity=false`; neither timeout implies emptiness or a point.

The full generic matrix's five selected6-by6 determinants were then
computed exactly over F_32003 in27.24s, including removal only of declared
gE factors. Their row sets and output degrees are:

| Rows | Terms | Degrees(w,x,y) |
|---|---:|---|
|0,1,2,5,6,4|8179|(27,22,37)|
|1,2,3,6,7,4|14014|(32,26,44)|
|2,3,4,7,8,9|27019|(41,32,56)|
|0,5,10,1,6,11|15731|(37,26,47)|
|0,1,2,5,6,7|11562|(31,24,42)|

The choices include a group omitting the first source equation and
another omitting both first source equations. They therefore do not
all depend on a common first row. This does not establish that their
vanishing is sufficient for the original system.

`runs/resume_generic_minors_p32003.ms` is the resulting four-variable,
six-equation necessary system, with all five minors and saturation by
gE. Its size is1638185bytes, below the2MB artifact limit. Individual
compressed files use prefix `runs/resume_generic_minor_` followed by
their row indices and prime; they record every removed guard power.
`resume_generic_determinants.py --prime 32003 --batch` reproduces them.
Each fraction-free division was checked exactly for zero remainder.
No characteristic-zero determinant lifting is inferred from this run.

The independent `resume_generic_minor_samples.py` is prepared to check
the arbitrary-precision coefficient reduction of every matrix entry
and all five minors, and to compare105 determinant values at21 guarded
points using a distinct scalar matrix determinant. Those point checks,
even if they pass, are only sample checks and are not a full multivariate
polynomial identity certificate. The preceding full module row-identity
audit remains exact over Q. No new solver result for this four-variable
system is asserted by this document.

## 7. Exact L=0 exclusion and the remaining E0 main impasse

The E=0,L=0 subchart is now **excluded over Q**, superseding its earlier
uncertified solver reports and lift timeout. Complete proof:
`resume_generic_E0_l0_proof.md`. Two exact pressure/x resultants force
y=1/3 by a degree-preserving modular Bezout identity. The remaining
nonzero-x rational specialization gives a nonzero geometric determinant.
No pressure leading coefficient was inverted before its nonvanishing
was proved at the final point. The independent quadratic-norm and
source/boundary audit passes in0.147s; its certificate is
`runs/resume_generic_E0_l0_certificate.json`, `verified=true`.

The complementary E=0,L!=0 branch remains undecided over Q. A bounded
exact projection attempt `resume_generic_E0_main_project.py` reached
its35s cap while computing its first Res_x, without producing a
resultant. Its five source bidegrees(x,y) are(24,41),(23,40),(24,42),
(24,42),(24,42). The first classical resultant degree bound in y is
24*40+23*41=1903, explaining why the L0 quadratic-norm shortcut does
not transfer directly. Logs/status are
`runs/resume_generic_E0_main_project.txt` and `.status.txt`; the
partial metadata `runs/resume_generic_E0_main_x_summary.json` has no
completed resultant record. This timeout establishes no zero or
nonexistence conclusion.

For continuation, `resume_generic_E0_pair_gcds.py` is a prepared cheap
pair-factor diagnostic before another costly projection. If the first
pair has a common factor, use a coprime pair or a generic linear
combination rather than repeating the zero-resultant computation.
Otherwise the source and bounded projection exporter are ready for a
longer approved job. The exporter checkpoints large exact coefficients
in chunks below2MB, retains every original g0L guard, and would reduce
the system by any certified common univariate projection factor.

## 7. Subsequently completed E=0,L=0 certificate

The L=0 pressure-degree-drop chart is now excluded over Q on precisely
g0!=0. The proof in `resume_generic_E0_l0_proof.md` uses homogeneous
linear-pressure resultants without dividing their leading coefficient,
then independently reconstructed quadratic-norm resultants and an
exact rational boundary check. `resume_generic_E0_l0_audit.py` passes.
Earlier statements above describing this certificate as missing are
chronological records of the solver probes. The E=0,L!=0 chart and the
full generic E!=0 chart remain unresolved over Q.

The minor sample audit completed successfully in1.11s, checking all90
matrix entries, five coefficient dictionaries and105 scalar determinant
comparisons. Its evidence remains sample verification as described above.

## 8. E0 main modular projection forecast

The exact support bound is substantially sharper than the first
classical bound1903. `resume_generic_E0_mod_projection.py` computes
Sylvester assignment bounds with integral primal/dual certificates,
then constructs each modular polynomial by arbitrary-precision
coefficient reduction. This bypasses the defective msolve reader.
For pairs01,12,13,14, the resultant degrees over F32003 are respectively
1483,1506,1506,1506, exactly attaining their characteristic-zero upper
bounds. Thus these four degrees are preserved. Their modular valuations
at y=0 exceed the proved support lower bounds by18,15,13,18 respectively;
the missing vanishing coefficients are not yet certified over Q.

The five original pair resultants01,12,13,14,23 have normalized common
modular factor of degree162. Removing only known y=1 and y=2/5 guard
factors leaves degree102, factoring over F32003 into degrees1 (power3),
2,5,92. Additional mixed pairs05 and56, with minor5=minor1+minor2 and
minor6=minor3+minor4, leave this common factor unchanged. The complete
mixed run finished in1.12s and its process closed normally; log
`runs/resume_generic_E0_mod_projection_mixed.txt`, per-pair exact finite
field data `runs/resume_generic_E0_mod_<pair>_p32003.json`, and summary
`runs/resume_generic_E0_mod_projection.json`. The first summary is
preserved separately with suffix `_initial.json`.

These are exact finite-field computations and degree bounds, not an
E0 exclusion over Q. A continuation must identify the residual factors
(possibly projected L=0 or Zhat=0 points), certify any required valuation
cancellations, and keep all original guards. A separate bounded exact-Q
lift on the smaller three-variable necessary input
`runs/resume_generic_E0minors.ms` is prepared via
`resume_generic_lift.py`; the earlier lift timeouts used the five-variable
full source inputs, not this smaller ideal.

The smaller exact attempts are now completed, also without a
certificate. `resume_generic_E0_guard_power.py` forms a bivariate
`liftstd` trace and would test powers1,2,4,8,16 of the full original
g0*L guard; its10s attempt ended before a basis was returned. The
three-variable `resume_generic_lift.py` attempt on E0minors ended at30s.
Their status files both record rc124 and `verified_identity=false`:
`runs/resume_generic_E0_guard_power.status.json` and
`runs/resume_generic_E0minors_lift.status.json`. Both subprocesses are
closed. These bounds establish neither an ideal-membership relation
nor failure of one.

The D2 helper's separate exact guard diagnosis in
`runs/resume_generic_coord_E0guards.json.gz` identifies x=0 and L=0
boundary projection polynomials of degrees2 and100; their reductions
cover101 degrees of the102-degree modular residual. The last degree
is reported as a repeated linear multiplicity. Zhat's common guard
projection is1. This is a useful forecast, but it does not yet show
that an arbitrary solution sharing one of those y values must itself
have x=0 or L=0. It is not used to assert an E0 main exclusion.

## 9. Varied-row minors remove the degree100 artifact

`resume_generic_E0_more_minors.py` adds row groups(2,3,4,5),
(2,3,6,7),(4,5,6,7), each omitting both first rows. Their exact-Q
bidegrees are(29,48),(30,50),(35,59), with1009,1066,1491 terms.
For each, a Bareiss determinant agrees identically with an independent
sum of all24 signed permutation products. Removed factors are checked
by exact multiplication and belong to the same original g0*L guard.
The original five-minor file is unchanged.

The first new minor already reduces the common normalized modular
projection degree162 to62. Removing y=1 and y=2/5 guard factors now
leaves degree2, rather than102. The other two varied-row minors retain
degree2. D2's exact x=0 projection is(3y-1)^2, providing a simple
candidate remaining boundary instead of the degree92 number field.
This is still a finite-field projection forecast, not a rational
classification. Exact valuation/factor certificates are still needed
before that candidate boundary is forced over Q.

The completed run took2.50s; its exact minor and modular projection
coefficients are in `runs/resume_generic_E0_more_minors.json.gz` and
its log is `runs/resume_generic_E0_more_minors_retry.txt`. The first
attempt stopped on a JSON serialization type error after0.6s; its log
is retained, the scalar was converted to an integer, and the complete
rerun independently repeated every determinant check. All processes
were closed before this entry.

## 10. Complete characteristic-zero E0 decision

The varied-row minor permits a compact exact certificate. Take
R=Res_x(P1,P3) and T=Res_x(P1,N0), where N0 is the new minor on
rows(2,3,4,5). R has exact degree1506, attained modulo32003.
Exact rational truncated kernels give valuations238 at y=0 and69
at y=1; a support bound gives valuation3 at y=1/3. Dividing R by
y^238*(y-1)^69*(3y-1)^3 gives an integer polynomial H of degree1196,
preserved modulo32003. Explicit stored field multipliers satisfy
U*H+V*T=1. Degree preservation lifts coprimality to Q.

The remaining y=1/3 specialization has exact univariate gcd x across
the eight minors. A rational guard-membership identity is separately
verified with Fraction arithmetic. The complete source/module/minor,
local-kernel, degree and modular-grid audit
`resume_generic_E0_main_audit.py` passes in2.89s. It verifies the two
modular resultants on full fixed-size Sylvester determinant grids of
1927 and2265 points, so these are complete polynomial identities,
not point samples. The certificate is
`runs/resume_generic_E0_main_audit.json.gz`, `verified=true`.

The full written proof is `resume_generic_E0_main_proof.md`. Combined
with the earlier L=0 proof, it excludes every E=0 point of the
generic-h chart under exactly g0!=0, including all pressure-degree
drops. The only undecided generic branch has gE!=0. No full all-eta
nonexistence theorem or convergent-field conclusion is asserted.
