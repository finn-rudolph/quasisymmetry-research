# Eta = +/-1, curvature-nonzero modes3 and4: exact reductions

Status: exact equivalent reductions and two-prime inconsistency evidence;
**no characteristic-zero exclusion yet**. This extends the saved mode3/4
raw models into small usable systems. It does not transfer the proved
mode2 exclusion to other modes by a change of frequency.

Use X28's finite formal near-axis P5 system, unit circular base B0=g=1,
sigma0=0, stellarator symmetry, real nu!=0, eta=+/-1, and the
phi-independent particular beta branch through radial degree3. Normalize
first curvature to cos(n phi), first torsion to nu*w*cos(n phi), where
n=3 or4. Put x=nu^2. The sign of eta is a coordinate gauge as proved
in `scope_audit.md`. All statements below concern the retained base,
first-harmonic and doubled-second-harmonic equations. Scalar profile
changes and arbitrary other second-order axis modes do not affect
these retained doubled harmonics. Consistent coefficients alone would
not establish closure, convergence, or an exact equilibrium.

## Generic chart, x*w*(w-1)!=0

Specializing the audited raw mode source to y=eta^4=1 gives the same
first-order coefficient blocks as mode2, with the known rational
row scales. The order2 solve is explicitly

    c20 = 5/4-x/2-p/2-p/(2x),
    c2c = [n^2+2p(w-2)+x(1-w)]/[12x(w-1)].

The successive scalar-block determinants in the source order are

| n | order2 | order3 | first four order4 rows |
|---|---|---|---|
|3| -48x^2(w-1) | -7962624w*x^4 | -7644119040w*x^3 |
|4| -48x^2(w-1) | -7962624w*x^4 | -955514880w*x^3 |

They are units on the declared chart. Solve all ten scalar unknowns
by these blocks and retain the unused order4 row F(x,p,w)=0. Substituting
into the six quadratic equations leaves a six-by-three augmented
matrix(A_i,B_i,C_i), with geometry equations A_i*K2+B_i*T+C_i=0.
The first-row global pivots, in the primitive normalization of the
export, are

    n=3: A0+w*B0 = 972(w-1),
    n=4: A0+w*B0 = 768(w-1).

Hence the substitution h=T-w*K2 and
K2=-(B0*h+C0)/(A0+w*B0) is globally reversible on this chart, including
where any two-row coefficient minor vanishes. The remaining five
quadratic equations are affine in h. F is cubic in pressure, with
leading coefficients respectively -72w^3 and -9w^3. They are also
units on the same chart, so exact pressure pseudo-remainders reduce
the remaining five equations to pressure degree at most2, without
excluding any new divisor. The final system has seven equations in
(sat,h,p,w,x), including the expanded saturation
sat*x*w^2-sat*x*w-1.

The full rational substitutions, determinants, six geometry rows,
pressure pseudo-division quotients, and scalar factors are saved in
`runs/resume_modes_eta1_n{3,4}_raw.json` and `_h.json`. Matching `.ms`
files contain only expanded integer polynomials. Generation is
`resume_modes_eta1_export.py`; it took11.08s and10.92s.

Proof of equivalence is the successive invertible linear solves,
followed by the displayed invertible geometry coordinate change and
pressure pseudo-division identities with invertible leading coefficient.
All discarded factors are constants or powers of x,w,w-1. An independent
ordinary-polynomial implementation, `resume_modes_eta1_audit.py`, checks
all17 original source rows, every pivot determinant, every discarded
factor, every geometry identity, every pressure pseudo-division identity,
and the literal solver input. Both audits passed (~1s each); their JSON
and text outputs use `_audit` suffixes.

## Exceptional charts w=0 and w=1, with sole x!=0 guard

These were derived afresh from each mode-specific source. In particular
w=1 forces p=n^2/2, so the old mode2 pressure p=2 cannot be reused.

At w=1, c2c is a free coordinate q; the remaining order2 row fixes c20.
The order3 block and first four order4 rows then determine all other
scalar data, with only powers of x in denominators. The unused order4
row plus six quadratic rows and sat*x-1 give eight equations in five
variables(sat,K2,T,q,x).

At w=0, solve the invertible order2 block. The order3 block has rank3;
retain its kernel coordinate K and pressure p, solve the first three
rows for(c31,c33,J), and retain its unused row. Solve the last four
order4 rows for(c40,c42,c44,Q), retaining the unused row. This preserves
the entire possible combined-profile rank-drop locus. The two retained
compatibilities plus six quadratic rows and sat*x-1 give nine equations
in six variables(sat,K2,T,K,p,x). Only powers of x are inverted.

Generation is `resume_modes_eta1_exceptional.py n w`; the full saved
substitutions, determinant chains and models are
`runs/resume_modes_eta1_n{3,4}_w{0,1}.json` and `.ms`. The independent
`resume_modes_eta1_exceptional_audit.py` checks every original source row
and each global pivot, including the pressure compatibility at w=1.
All four audits passed in1.0-1.1s. Thus these two exceptional charts
and the generic one exhaust curvature-nonzero eta=+/-1 mode3/4 data
with x!=0. All four boundary models subsequently returned the unit ideal at both
32003 and65521; characteristic-zero exclusions remain unproved.

## Solver evidence, separate from the exact reductions

For each generic h model, msolve returned the reduced basis[1] modulo
32003 and subsequently65521, in0.62s(n=3) and0.82s(n=4). `solve_local.py` first reduces every
integer coefficient with arbitrary-precision arithmetic and checks the
emitted polynomial with an independent literal parser, avoiding the
known external-parser overflow issue. The solver inputs, answers,
coefficient audits, statuses and logs are
`runs/resume_modes_eta1_n{3,4}_probe_p32003.*`.

**Evidence level: CLAIM, exact mod32003 and65521 only.** This does not
prove emptiness in characteristic zero. No rational-mode probe or
characteristic-zero certificate was attempted. No nonsymmetric formal
candidate was obtained.

`resume_modes_eta1_resultants.py` completed both mode projections: it eliminates h
by selected two-row minors, reduces pressure by its already invertible
cubic leading coefficient, and computes exact first resultants in p.
It retains all potential rank losses and removes only the declared
unit factors. A subsequent certificate would still need to eliminate
the remaining(x,w) variables with a characteristic-zero argument and
separately handle the two exceptional charts. The all-eta generic
problem remains open independently of this slice.

## Final bounded probe update

The final batch adds a second prime, probes every boundary chart, and
computes the first exact pressure projections.
`resume_modes_eta1_probes.sh` completed all ten requested followups in3s,
without reaching any resource bound. The generic n=3 and n=4 h systems
both return[1] modulo65521 as well as32003. All four exceptional
(n,w)=(3,0),(3,1),(4,0),(4,1) systems also return[1] at both32003 and65521.
Each call uses the safe arbitrary-precision coefficient reduction and
literal-parser audit in `solve_local.py`. Detailed records use
`runs/resume_modes_eta1_n{3,4}_probe_p65521.*` and
`runs/resume_modes_eta1_n{3,4}_w{0,1}_probe_p{32003,65521}.*`;
the batch log is `runs/resume_modes_eta1_probes.txt`.

Consequently the entire finite chart cover for nonzero-curvature
eta=+/-1 mode3 or4 is inconsistent at both primes. **Evidence remains
CLAIM, exact mod p only; no characteristic-zero exclusion follows
without a separate certificate.** The pure-torsion charts are already
excluded over Q by `resume_modes_torsion_theorem.md`.

The optional `resume_modes_eta1_resultants.py` computation also completed,
in about0.08s per mode. It constructs the necessary h-pair minors for
pairs01,02,03,04, records and verifies exact pressure pseudo-division
identities, and computes four exact pressure resultants. After removing
only constants and powers of x,w,w-1, their bidegrees(w,x) for both
modes are respectively

    (35,24), (39,28), (43,30), (43,30).

The saved polynomials and identities are
`runs/resume_modes_eta1_n{3,4}_resultant_p_{01,02,03,04}.json`, with
bivariate solver inputs `_resultants.ms` and provenance manifests.
These exact necessary projections are ready for a later bounded
certificate search. No second projection, exact generic Q certificate,
or independent Sylvester reassembly of these first projections was
attempted in this final batch. All processes have ended.
