# Explicit symmetric MHS germs on U

Evidence: **LEMMA, elementary analytic proof**. Modular series checks in
`seeds.py` independently verify every retained M19 equation; the formulas below
are exact fields, not numerical or merely formal constructions. They have
Euclidean symmetry and therefore are not candidates for the main toroidal
search.

## 1. Rotation and screw with a Killing pressure witness

Use cylindrical coordinates `(R,phi,z)` near `(1,0,z0)`, with
`l=log R`, `w=z-h phi`, and constants `a,b,c,h`. Put

    K = partial_phi + h partial_z,
    B_R   = a (R + 2h² l/R),
    B_phi = -hR/2 + (c+2ahw-hb)/R,
    B_z   = R²/2 - 2aw + b,
    p = a(R²+2h²l)w - R⁴/8 - h²R²/4 + hc l
        - bR²/2 - bh²l - p_base,
    C(p)=c, D(p)=0.

Choose `p_base` to make pressure zero at the base point. These functions are
real analytic on a sufficiently small cylindrical coordinate neighborhood.
For rational parameters and rational `z0`, their Cartesian Taylor
coefficients about `(1,0,z0)` are rational.

**Proof of the one-system.** Direct differentiation gives

    div B = a(2+2h²/R²) - 2ah²/R² - 2a = 0,
    (curl B)_R = 2ah/R - 2ah/R = 0,
    (curl B)_phi = -R,
    (curl B)_z = -h.

Thus `curl B=-K`. Also

    K.B = R B_phi+h B_z = c.

The components of `B cross K` are `(h B_phi-R B_z,-h B_R,R B_R)`.
The displayed pressure has `p_w=R B_R` and

    p_R = 2a(R+h²/R)w-R³/2-h²R/2+hc/R-bR-bh²/R
        = h B_phi-R B_z.

Its physical azimuthal derivative is `p_phi/R=-h p_w/R=-h B_R`.
Hence `B cross K=grad p`. Because `B.K=c`, the vector triple-product
identity gives

    (c B + grad p cross B)/|B|² = K.

Consequently `u=K`, `curl B+u+D B=0`, `div B=0`, and `B.grad p=0`.
All M19 equations, including the derived quasisymmetry equation, follow.
The profile `c` is nonzero in the seeds below; hence `J.B=-c` is nonzero.

For `a=1,b=z0=0,c=2`, consider `h=0` and `h=1`. Write `F=|B|²` and
`G=B.grad F`. At the base point the derivatives in `(R,w)` are:

| h | F_R | F_w | G | G_R | G_w |
|---|---:|---:|---:|---:|---:|
| 0 | -5 | -2 | -6 | 20 | 4 |
| 1 | -1/2 | 4 | -9/2 | 72 | -52 |

For completeness these are obtained from

    G = B_R F_R + (B_z-h B_phi/R)F_w,

and ordinary differentiation of the explicit `B` above. The Cartesian
invariant cross products at `(1,0,0)` are respectively

    grad F cross grad G = (0,-20,0),  (0,262,262).

Therefore both seeds lie on `U={G!=0, dF wedge dG!=0}`, have nonzero
pressure gradient and nonzero `C`, and their pressure-normalized witness is
exactly Killing. The first is axisymmetric; the second has nonzero screw
pitch. The invariant cross product also makes the local magnetic symmetry
direction unique, so the screw case is not secretly a translation or a pure
rotation about the same base point.

`seed(L,prime,...)` in `seeds.py` expands the displayed functions using
finite rational series for `log(1+t)` and `atan(t)`, then packs the result in
M19 Cart coordinates. It does not solve or approximately fit equations.

## 2. Magnetic symmetry on U does not imply a Killing pressure witness

Let

    psi = exp(x)+2 exp(y),
    B = (-2 exp(y), exp(x), c),
    p = (9-psi²)/2,
    K = partial_z,
    u = -psi K,
    C(p) = -c sqrt(9-2p),  D(p)=0,

using the positive square-root branch near zero. Take `c!=0`.
This is another exact real-analytic one-system solution on `U`, but its
pressure-normalized `u` is not Killing.

**Proof.** `div B=0` and `curl B=psi K=-u`. Since
`B cross K=grad psi`, one has `B cross u=-psi grad psi=grad p`.
Moreover `u.B=-c psi=C(p)`. The triple-product identity therefore yields
the defining formula for `u`; the full one-system follows. The magnetic
field and pressure are translation-invariant. At the origin,

    B=(-2,1,c),  grad p=(-3,-6,0),  C=-3c,
    G=4,  grad F cross grad G=(0,0,24).

Thus the point is on `U`. Nevertheless

    2 S_u = [[0,0,-1],[0,0,-2],[-1,-2,0]],

which is nonzero. This is ordinary flux scaling of a Killing generator,
not the transverse magnetic-symmetry locus from X5/X7. Its profile identity
is `C'(p)=c/sqrt(9-2p) != D(p)`.

All Taylor coefficients are rational: exponential coefficients are inverse
factorials, and

    [p^n] C(p) = -3c binom(1/2,n) (-2/9)^n.

`scaled_seed(L,prime,c=1)` expands this field and these profiles. The same
formula supports arbitrary nonzero rational exponential amplitudes whose
sum is nonzero, with the corresponding base-pressure shift.

This example refutes the unqualified identification in the X18 brief of
"magnetically symmetric on U" with "pressure-normalized u Killing".
The latter identification requires an additional normalization or strong-QS
condition. It does **not** refute possible rigidity to magnetic symmetry.

## Reproduction and scope

    swarm/sw run X18 swarm/X18/seeds.py --L 6

The saved output `runs/seeds_check.txt` checks all rows exactly at primes
32003 and 32009 for two basic seeds, a generic screw seed, and the
flux-scaled translation seed. It checks `G!=0`, invariant rank two, and
the expected zero or nonzero base strain. The analytic proofs above are
the field-level evidence; modular checks alone are supplementary.
