Last updated 2026-11-22 23:27 by X41 (Codex), independent assistant

# Sign extension,37-adic identification, and Galois/product transport

The argument in `rational_rur.md` transporting the checked stage11 quadratic obstruction to all1,612 reconstructed conjugates and every finite a8 is sound. Its inputs are the four exact rational source identities, the irreducibility/source-coordinate data, and the previously checked local incidence and quadratic-obstruction certificates. This does not exclude other nonzero-offset components of full incidence.

## Independent arithmetic

`check_rur_irreducibility.py` independently proved the explicit P806 irreducible, as recorded in `rur_irreducibility_audit.md`. `check_rur_sign_and_seed.py` now replays the additional arithmetic using native Python integers/Fractions rather than FLINT. It verifies that the retained irreducible degree626 factor at101 is one of those independently checked factors, that its norm of t is27, and that27^50=-1 modulo101. Thus t is not a square in that residue field.

The full P algebra over Z_(101) is finite etale because its leading coefficient is a unit and its reduction is squarefree. It is a normal domain inside Q[t]/P. A hypothetical square root of t in that field would be integral over this algebra, hence belong to it, contradicting the nonsquare residue norm. Therefore adjoining g with g^2=t doubles the field degree, and P(g^2) is irreducible of degree1,612.

The same native checker independently clears/cancels the rational coordinate denominators and evaluates the actual retained coefficient lists at t=28 modulo37. It verifies P(28)=0, P'(28)=2, unit coordinate denominators, and (X,Y,H)=(26,29,2). With g=19 this gives(a2,a3,h)=(13,33,1). A numerator perturbation is rejected. Evidence: `runs/check_rur_sign_and_seed.json`, PASS in1.01seconds/65MB.

## Identification and conjugacy

The simple P root and the unit derivative of g^2-t give a unique local37-adic field embedding with that seed. After all four rational source identities, its reconstructed point solves the same four source equations as the independently checked Hensel point in `quadratic37_control.md`. Their invertible four-variable source Jacobian identifies the two lifts uniquely. The low backgrounds and normal vector then agree by the exact incidence reconstruction and its local uniqueness.

Every retained rank minor, Jacobian determinant, and chart unit is the value of a rational function over Q at this algebraic point. A nonzero such value stays nonzero under every field embedding. Irreducibility of P(g^2) makes all1,612 parameter/background points conjugate, so the original rank21/29/30 obstruction, local incidence equality, and smooth-resonance hypotheses transport to every one of them at a8=0. Rank upper bounds use the exact normalized kernel and eight transverse background/parameter directions; they are not inferred from modular ranks alone.

## Exact product in the newest background coordinate

I checked the scope of M64's source: `dict.py` uses the full raw polynomial rows, and `QEngRaw.coef` explicitly asserts degree at most one in each newest variable. The retained `dict_L11.txt` reports(C1)–(C3) for every stage5–11. Its identity at stage11 is

    8*s0*F_s7 = 2*h*F_a8 + s0*F_ni8.

Earlier cumulative rows omit the newest coordinates. The vector field with these coefficients fixes h and s0, so its flow gives the exact polynomial identity on h!=0 under

    Z_s7=s7+4*s0*a8/h,  Z_ni8=ni8-s0*a8/(2*h).

The map is invertible, fixes every lower coordinate and s0, and preserves the symmetric family and the locus s0!=0. It therefore transports the full nonlinear germ, including ramified motion, to every finite a8. Nonvanishing of h at all conjugates follows from its nonzero value at the identified embedding. No uniform neighborhood as |a8| tends to infinity is claimed. This uses the full polynomial identity, not merely the tangent matrix.

## Source computation scope

The retained `rur_exact_source_0123.json.gz` now records all four source rows complete, each with zero exact remainder and multiplication-back verification. The homogeneous integer Horner algorithm and denominator scaling were independently reviewed by the structural assistant; the independent prime controls and the native identification above are separate arithmetic checks. This audit did not rerun the26-minute,4.7GB exact composition. The Galois/product implication is conditional only on those explicitly identified exact-source certificates and the already checked local obstruction inputs, not on the modular solver's reverse inclusion or a total-count assertion.
