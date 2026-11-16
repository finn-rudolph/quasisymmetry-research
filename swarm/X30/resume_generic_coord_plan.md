# Candidate generic coordinate reduction (prepared, untested)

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

`resume_generic_coord_export.py` is prepared but must not run before the
parent grants the lane's compute slot. It records every denominator
clearing and guard-factor removal, checks the restoring identity exactly,
and writes only `resume_generic_coord_*` files. The first useful tests are
hy=hs=0 with and without `--shift-y`, then hs=+-1 only if those term/degree
counts improve. No solver run is justified if the polynomial size worsens.

The new pressure/h variable scalings introduce no sign assumption and
are reversible by original guard units on the declared y!=1 patch.
