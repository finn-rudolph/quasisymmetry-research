# Candidate generic coordinate reduction: tested and not helpful

The earlier x=nu^2→nu substitution increased degrees, and shifting w without
scaling its y-1 dependence gave little improvement. A distinct possibility
is the invertible change on y!=0,1:

    a=x*(y-1)/y, b=w/(y-1), q=p*y^2,
    h=H*y^hy*(y-1)^hs.

Optionally use s=y-1 instead of y. The original generic guard is equivalent
on this patch to

    a*y*(y-1)*(1+(2-b)*(y-1))*(2-b)*(1-b)
       *(a*(3*y-2*b*(y-1))-1) != 0.

Under the substitution the original product guard equals this one times
y^2. Its factors therefore keep every original pivot and singularity.
The coordinate map additionally requires y!=1; that slice is separately
covered by X30's eta=+-1 result for the intended formal physical problem.
The exporter does not claim that a real-only theorem excludes unrelated
complex solutions on y=1.

Advantages worth measuring before another solver run:

- D2,D3 become unit factors times 2-b,1-b.
- The pressure leading-coefficient divisor E=y-1-3w becomes (y-1)*(1-3b),
  so its exceptional branch is the constant b=1/3.
- Z becomes y*(a*(3*y-2*b*(y-1))-1).
- The pressure scaling q=p*y^2 cancels the y^6 in the cubic coefficient.
- Using s=y-1 can expose cancellations hidden by the old expanded y
  polynomials. Different h scalings change only source-guard units.

`resume_generic_coord_export.py` records every denominator
clearing and guard-factor removal, checks the restoring identity exactly,
and writes only `resume_generic_coord_*` files. The first useful tests are
hy=hs=0 with and without `--shift-y`, then hs=+-1 only if those term/degree
counts improve. No solver run is justified if the polynomial size worsens.

The new pressure/h variable scalings introduce no sign assumption and
are reversible by original guard units on the declared y!=1 patch.

## Bounded test outcome

Both unshifted y and shifted s=y-1 variants, with hy=hs=0, were exported.
The source total degrees 17,16,16,21,23,24 increased to
28,24,24,34,34,40. The better shifted-s model has 829,672,801,2438,2764,4841
terms, compared with 509,465,531,1476,1957,2993 originally. Its input is
290072 bytes versus 177628 for the source. The unshifted form is 346658 bytes.

The inverse substitution, denominator clearing, restoring guard factors and
original-to-new guard identity were independently checked over Q by
`resume_generic_coord_audit.py resume_generic_coord_s_hy0_hs0` in 0.31 seconds.
The audit uses the inverse map, not a repetition of the producer's forward
coefficient formula. Thus the transformed model is exact on the stated
patch, but is larger. No solver run was made. Adjusting h cannot improve
the first pressure-only row, whose degree already rose from 17 to 28;
further h scalings were not pursued.

Separately, `resume_generic_coord_minor_y1.py` checks the five complete
generic module minors modulo 32003. None contains a y-1 factor. After
specialization y=1 and removal of the existing x,w,w-1 guard factors, their
bivariate gcd is exactly 1. Thus there is no shared curve component on
that plane explaining the generic solver difficulty; isolated common
points remain possible. This is a finite-field statement, not a Q
factorization claim. The augmented-y-1 saturation input is saved as
`runs/resume_generic_coord_minors_y1_p32003.ms`, but was not solved.

All these bounded runs ended. The coordinate variant supplies a negative
computational result and an audited model, not an additional exclusion.
