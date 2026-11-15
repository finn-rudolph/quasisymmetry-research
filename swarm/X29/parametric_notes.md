# Selected-parameter exporter for X29

`parametric_model.py` builds the invariant vacuum witness equations with
specified subsets of second-jet parameters free. It is a descendant of
X27's exact assembler and symbolic-a symbol solver. All its output paths
are in X29. It is an exporter, not a decision algorithm or a proof of
emptiness. Computational checks and actual decisions must be recorded
separately; this note itself records no completed solver run.

## Usage

Run only through `swarm/sw run X29`. For the first strain line through the
baseline second jet, one can use:

```sh
SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/parametric_model.py --stage 11 --pars 1,1,1,1,1 --free s --localize s --prime 32003 --span --tag line_s_p32003 > swarm/X29/runs/line_s_p32003.txt 2>&1
```

Here `pars` always means `(a,h,k,r,t)` in the original normalization.
When a free parameter is `s` or `omega`, the last two coordinates are
replaced by `s=(r+t)/2, omega=(r-t)/2`, so the example has
`a=h=k=1, omega=0` and free nonzero `s`. This explicitly omits the
zero-strain component. The two-parameter version is
`--free h,s --localize h,s`; the h=0 component is separate.

Raw coordinates are also supported: `--free r` fixes `t=1` on the baseline
and includes the strain-zero point `r=-1`. No nonconstant coefficient
such as `r+1` is inverted. This is exact but may produce a larger model.
`--free h,r` handles the corresponding two-parameter plane. A subset of
`a,h,k,s,omega` or a subset of `a,h,k,r,t` is allowed; mixing the two
coordinate systems is rejected.

`--free a` uses X27's exact symbol over Q(a), including an explicit inverse
of a. It **does not cover a=0**. Fixed a=0 uses the separate constant symbol.
`--free k` with W localized automatically introduces an inverse of k;
this loses no rank-two point, because W=2kg. Optional `--localize name,...`
adds exactly the named nonzero low parameters and records inverse relations.
Default is W!=0; `--allow-rankone` omits that condition.

## Preservation of the parameter projection

All selected free low parameters are protected from the affine elimination
algorithm. This differs from an unrestricted `free2` run, where a low
parameter might itself be solved away without an exported reconstruction
relation. A selected parameter absent from all final equations is still
retained in the exported variable list: it is unrestricted in the projected
solution locus, not silently fixed.

Every substitution uses a coefficient that is a nonzero constant times a
monomial in explicitly localized units. Metadata records the solved
variable, coefficient, reciprocal, level and RHS term count. Symbol RREF
constant denominators are recorded at each level; for symbolic a the
converter accepts only constant multiples of powers of a. A different
symbol denominator causes an explicit failure instead of a hidden exclusion.
The rank coordinate is imposed by W-rankW=0 and rankW*iv_rankW=1. When no
rank-coordinate pivot is available (e.g. W already constant at a=0), the
first relation is retained literally.

The `--span` option uses exact constant-coefficient row reduction. Its
row-space transformation does not enlarge or shrink the ideal. Top-stage
compatibility mode eliminates the top symbol by its complete exact
cokernel and discards unused reconstructed high coefficients; it therefore
asserts extendibility of the lower jet, not a particular zero high tail.

The export metadata overrides X27's broad-chart labels with exact
`low_parameter_names` and `fixed_parameters`; use those fields when stating
a result. All inversion records are under `invariant_chart.pivot_records`.

## Solver cautions

For projection, use actual Groebner polynomials and an elimination order.
`msolve -g 1` saves a leading ideal, enough for a unit-ideal decision but
not for the equations of the projected locus. `-g 2` requests the actual
basis; its `-e N` option can request a two-block elimination. Confirm variable
order against the local installed tool help before exporting. A non-unit
ideal at a prime does not prove real or rational points. A unit ideal at one
or several primes alone is not a characteristic-zero exclusion.

A unit ideal on the nonzero-strain line is compatible with the proved
Killing-witness extension of its s=0 point; there is no contradiction.

## Implementation check status

A wrapper-run AST syntax check passed and is saved in
`runs/parametric_syntax.txt`. At the time this note was written, the helper
had run no symbolic model or solver process; the root agent owns the single
heavy-job slot. A stage-six exact residual audit and actual stage-eleven
runs are therefore still required before claiming a computational result.

Update: the root authorized a lightweight exact stage-six check.
`parametric_check.py` passed over Q for the nonzero-s line, the nonzero-h/s
plane, and the symbolic nonzero-a line. Each case independently reassembled
all 196 original (unfiltered) scalar rows and obtained exact zero after
reducing only the declared inverse pairs. All selected low parameters
remained protected. Records: `runs/parametric_check_s_p0.json`,
`runs/parametric_check_hs_p0.json`, and `runs/parametric_check_a_p0.json`.
All these checks ended; they are validation of the stage-six algebra, not a
stage-eleven existence or exclusion result.

## Affine low-coordinate relations (added for the a=0 chart)

The exporter now accepts rational affine relations among the selected
coordinates via `--relations`, with semicolons between multiple relations.
Targets must be fixed coordinates, cannot be a, and may depend only on the
chosen independent free parameters. For example,

```sh
--pars 0,1,1,2,1 --free s --localize s --relations omega=2-s
```

has the exact physical low map

    a=0, h=1, k=1, r=2, t=2s-2.

Here `s=(r+t)/2` is the genuine strain coordinate; `omega=2-s` is derived
and is not counted as free or fixed. The chart covers precisely the
nonzero-strain part of the raw t line, namely t != -2. Its rank is
W=4k^2(h-r)=-4, so rank two is automatic in characteristic zero and odd
characteristics. The original raw line `--free t` remains available and
includes the Killing point t=-2.

The two-parameter variant `--free h,s --localize h,s --relations omega=2-s`
has physical a=0,k=1,r=2,t=2s-2 and W=4(h-2). It excludes h=0 and s=0
explicitly, and W localization additionally excludes h=2. To retain h=0,
use only `--localize s`; this may have larger expressions.

Metadata gives `affine_coordinate_relations` and the authoritative
`physical_low_map` for all five physical low coordinates. Derived
coordinates are removed from `fixed_parameters`. Every selected free
coordinate remains protected during elimination. Mapping a is rejected
because the current symbol solver would otherwise need a different first-
jet parameterization. Direct localization of a mapped coordinate is also
rejected; it requires a polynomial inverse chart not implemented here.

Lightweight exact-Q stage-six checks passed for both the one-parameter
line (`a0s`) and the two-parameter plane (`a0hs`). All 196 original
unfiltered rows vanish identically. The only retained algebraic equation
is the rank-coordinate relation W=-4 or W=4(h-2); substituting that exact
relation removes it. Audit records are
`runs/parametric_check_a0s_p0.json` and
`runs/parametric_check_a0hs_p0.json`. All audit processes ended in less
than a second of computation per chart.

## Auxiliary affine coordinates: the complete h-plane at a=0,r=2

Auxiliary independent low coordinates such as `w` are now allowed. They
enter the physical second jet through the declared affine relations.
Internal kernel/inverse names are reserved, and mixing raw r/t with
physical strain s/omega is still rejected. For the rank-adapted plane:

```sh
--pars 0,1,1,2,1 --free s,w --localize s,w --relations 'h=2+w;omega=2-s'
```

The physical map is exactly

    a=0, h=2+w, k=1, r=2, t=2s-2, W=4w.

Thus `s*w!=0` excludes only zero strain and rank one in this plane;
it **includes h=0** at w=-2. Both s and w are protected independent
coordinates. Neither mapped h nor mapped omega is counted as fixed or
free. Metadata distinguishes `independent_low_coordinates` from
`auxiliary_low_coordinates` and records the complete `physical_low_map`.
The physical second-jet map is injective on these two coordinates.

An exact-Q stage-six audit passed for this chart: all 196 original
unfiltered scalar rows vanish identically, with only the recorded
W=4w rank-coordinate relation retained. In the audit, its inverse is
consistently `iv_rankW=iv_w/4`. The computation ended in under one second
and used the wrapper's 30-second/1GB limits. Records:
`runs/parametric_check_a0sw_p0.json` and
`runs/parametric_check_a0sw.txt`. No stage-eleven conclusion follows from
this low-stage validation alone.
