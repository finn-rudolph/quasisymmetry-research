# Exact finite-field witness: the projected Z0 ideal is not unit at 32003

**LEMMA, exact arithmetic modulo 32003.** The six-equation input
`runs/resume_z0_project120_p32003.ms` has the finite-field zero

    (sat,y,x)=(6222,17860,22119).

Its non-saturation guard factors are

    x,y,y-1,G1,G2,G3 = 22119,17860,17859,25535,5151,1420

modulo 32003, all nonzero. Their product is 26484 and
6222*26484=1 modulo 32003. Direct evaluation of the five necessary bivariate
equations and the saturation equation yields

    (0,0,0,0,0,0).

`resume_z0cert_witness_literal.py` verifies these statements using only
Python integer arithmetic and a literal monomial parser. It does not import
FLINT, SymPy or a solver. The exact source file has SHA256
`f92353e2824bf0bcfbd71e82e6eb22b9d724ec6eb94c64845250323e2021fe1c`.
The output is `runs/resume_z0cert_witness_literal.json`, with
`verified: true`; its log is the matching `.txt` file. A separate FLINT
evaluation in `resume_z0cert_witness.py` gives the same six zero residuals.

Consequently the `[1]` output reported by msolve for this literal input
does not compute the ideal defined by its written polynomials. Its reason
has not been established by this note. A suspected issue is the passing
of huge integer coefficients without prior reduction to a finite-field
parser; a fresh input with every coefficient reduced modulo 32003 is the
appropriate next diagnostic. No exact-Q theorem in this lane used that
uncertified solver output as proof.

## Discovery and limitations

The invertible coordinate b=x*(y-1)/y gives b=13325 at the witness.
At y=17860 the five transformed bivariate necessary polynomials have
common gcd b+18678 in F_32003[b]. This explains one of the persistent
degree-46 factors in the pairwise projected gcd. Extra pairwise
projections retained this factor because it is an actual common finite
zero of the bivariate system, not a pure projection artifact.

The witness is a point of the **necessary bivariate resultants**, not yet
of the full seven unsaturated Z0 equations. Eliminating pressure separately
in several resultants can introduce common points that use different
pressure roots. Nor does a finite-field point prove a real or rational
solution. The original Z0 chart, its real locus and its characteristic-zero
status remain undecided by this calculation.

The subsequent specialized pressure check identifies the precise defect here:
all ten augmented minors containing row 0 vanish at the **same** pressure
p=23023, whereas every augmented minor omitting row 0 is nonzero there.
Thus the augmented row 0 is zero, but the other augmented rows span dimension
3, making the geometry equations inconsistent. The five original bivariate
resultants all used row 0, so they missed this degeneration. This is checked
exactly in `resume_z0cert_pressure_slice.py` and its JSON output. It is not
the different-pressure-root phenomenon in this particular witness.

Adding the necessary resultant `Res_p(F,M123)` removes this witness. In the
full modular projection, `Res_b(G012,G123)` removes the entire unexplained
degree-46 common factor; the remaining nonguard gcd is
`(y-3)^8*(y+2)^65` modulo 32003. This is a modular reduction, not yet its
characteristic-zero certificate. See `runs/resume_z0cert_project123.txt`.

Reproduction:

    PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X30 swarm/X30/resume_z0cert_witness_literal.py
