"""Write the reader-facing comments on the top statement and its dependencies."""
from project import *
from compare import comments, code
def write(name, *docs):
    path='QS/'+name+'.lean' if name else 'QS.lean'
    src=(SRC/path).read_text()
    spans=list(comments(src))
    assert len(spans)==len(docs), (name,len(spans),len(docs))
    new=src
    for (a,b),text in reversed(list(zip(spans,docs))):
        assert src[a:a+3] in ['/-!','/--']
        if text is not None:
            new=new[:a]+src[a:a+3]+' '+text+' -/'+new[b:]
    assert code(new)==code(src)
    if (ROOT/path).read_text()!=new:(ROOT/path).write_text(new)
write('',"""Rigidity of quasisymmetric magnetohydrodynamic equilibria in a solid torus.
See `QS.Statements.Rigidity` for the statement, `QS.Proofs.Rigidity` for the proof and
`PROOF.md` for a guide to the argument.""")
write('Statements/Rigidity',
"""Rigidity of quasisymmetric equilibria with nested flux surfaces.
`QS.Rigidity.proof` in `QS.Proofs.Rigidity` proves the proposition below.
See `statements/Rigidity.md` for the mathematical statement and the winding conventions.""",
"""In a quasisymmetric filling, the magnetic axis is a circle. All rotations about the
normal through its centre preserve the domain, carry the field to itself and preserve each
flux surface. The field strength varies on every sufficiently small positive level of `s`.

Where the strength varies, each primitive representation with phase `Mθ - Nφ` has
core winding pair `±(M, -N)`. Preferred angles exist there and have `M = ±1`, `N = 0`.
Levels of constant strength also admit preferred angles. If `curl B = μ B` throughout
the domain, then off the axis `μ` is a smooth function of `s`.""")
write('Defs/Space',
"""Oriented Euclidean three-space. Components are numbered 0, 1, 2 in a right-handed basis.""",
"""Real Euclidean three-space with its usual norm and inner product.""",
"""The right-handed cross product on `E3`, with `e₀ × e₁ = e₂`. The conversion to functions
on `Fin 3` lets us use Mathlib's `crossProduct`.""",
"""The partial derivative `∂ⱼFᵢ(x)`. The direction index `j` precedes the component index `i`.""",
None,None)
write('Defs/Curves',
"""Closed curves and the magnetic axis of a filling.""",
"""A C¹ parametrization with positive period `L` and nowhere vanishing derivative.
It traverses the curve once without self-intersections on `[0, L)`.""",
"""The set `Γ` lies in `U` and is the entire image of a single closed field line.
Its time parametrization satisfies `γ'(t) = B(γ(t))`.""")
write('Defs/Equilibrium',
"""Scalar-pressure force balance and the profile of a force-free field.""",
"""A smooth magnetic field `B` and pressure `p` on an open set `U`. The field never
vanishes, has zero divergence and satisfies `(curl B) × B = ∇p`.""",
"""For any function `μ` with `curl B = μ B` on `U`, there is a function `L` smooth on
the label interval `I` with `μ = L ∘ s` off the axis `Γ`. No regularity of `μ` is assumed
and no value of `L` at the axis is prescribed.""")
write('Defs/LeafAngles',
"""Boozer angles on a single flux surface and the phase of a varying field strength.
The map `X` sends lifted angles to points in space.""",
"""Equality of two angles modulo `2π`, measured in radians.""",
"""In the angle direction `v`, the two Boozer one-forms have constant coefficients
`b` and `c`. At each `x = X(u)` and `w = DX(u)v` these are `B · w` and
`∇s · (B × w) / ‖∇s‖²`, respectively.""",
"""Boozer angles on `S`. The C¹ immersion `X` covers exactly `S` and identifies points
precisely modulo `2π` in both coordinates. Both one-forms have constant coefficients in
both coordinate directions. Neither coordinate has a prescribed winding.""",
"""The strength in the chart `X` is `b(Mθ - Nφ)`, where `M` and `N` are coprime integers
and `b` is nonconstant and `2π`-periodic. No regularity of `b` is assumed here.""",
"""A primitive representation of the strength on `S`. The same map `X` supplies the
Boozer angles and realizes the nonconstant profile in the phase `Mθ - Nφ`.""")
write('Defs/Filling',
"""The solid torus, its levels and the angular filling used on the inner solid.
The hypotheses of `Rigidity` itself are in `QS.Defs.QuasisymmetricFilling`.""",
"""The product of a real longitude coordinate with the open unit disk.""",
"""A smooth parametrization of `U` by longitude and disk coordinates, with invertible
differential. Its only identifications are shifts of the longitude by multiples of `2π`.
The parametrization need not follow the magnetic axis or the flux surfaces.""",
"""The full level set of `s` at `t` in the regular region `V`.""",
"""The axis together with all points of `U` off the axis whose label is at most `t`.""",
"""A smooth label `s` on the open region `V` with image a nonempty open interval `I`.
Its gradient never vanishes and is perpendicular to `B`. Every level is compact and
connected, and the pressure is constant on it.""",
"""An equilibrium in an open solid torus with axis `Γ` and regular levels enclosing
the axis. The closed sublevels together with the axis are compact neighbourhoods of `Γ`
that shrink to it. Each level has its own Boozer angles and primitive representation
with nonconstant strength.""")
write('Defs/Rotation',
"""The circle and the group of rotations in the rigidity conclusion.""",
"""The set `Γ` is the whole circle of positive radius `r` centred at `o` in the plane
with unit normal `e`.""",
"""Rotate a vector `y` by `v` radians about the unit direction `e` by Rodrigues' formula.""",
"""Rotate a point `x` by `v` radians about the line through `o` in the unit direction `e`.""",
"""For every angle, rotation about the line through `o` in direction `e` maps `U` and
each level with label in `I` onto themselves. The field at the rotated point is the
rotated field vector.""")
write('Defs/Marking',
"""The winding convention for a circular magnetic axis. The preferred coordinates are
a meridian and a longitude oriented using the field on the axis. See `statements/Rigidity.md`.""",
"""The planar loop `h` is continuous and avoids zero on `[0, 2π]`. It closes up, and
a continuous argument changes by `2πk` along it.""",
"""The images under `w` of the coordinate loops `X(u, 0)` and `X(0, u)` have windings
`m` and `n` about zero, respectively.""",
"""For a circle with centre `o`, unit normal `f` and radius `r`, return cylindrical
radius minus `r` and signed height. This pair vanishes exactly on the circle.""",
"""Project `x - o` onto the ordered directions `d` and `f × d` to measure winding about
the line through `o` in direction `f`.""",
"""Orient the circle by choosing `f = ±e` so that `f × d` points along `B` at `o + r • d`.
The two coordinate loops have winding pair `(-1, 0)` under `coreProjection` and `(0, 1)`
under `azimuthProjection`. Thus the first is a positive meridian and the second a longitude
with zero linking number with the circle.""",
"""A primitive representation exists in the preferred marking. In every primitive
representation the core winding pair for `e` is `(M, -N)` up to overall sign. In every
preferred one the helicity satisfies `M = ±1` and `N = 0`.""")
write('Defs/QuasisymmetricFilling',
"""The hypotheses of `Rigidity` and its conclusion for constant-strength surfaces.
See `statements/Rigidity.md` for the equations in ordinary mathematical notation.""",
"""The norm of `B` is constant on `S`.""",
"""A smooth field `B` and pressure `p` on an open set `U`, with `div B = 0` and
`(curl B) × B = ∇p`. The filling hypothesis imposes nonvanishing separately.""",
"""Off the axis `Γ`, the label `s` is smooth, positive and bounded above, with nonzero
gradient perpendicular to `B`. Each attained level is compact and connected. The axis and
all levels up to and including that level form a compact neighbourhood of `Γ`.
Arbitrarily small labels occur, and all sufficiently small levels lie in any given open
neighbourhood of `Γ`. The values of `s` on the axis play no role.""",
"""In some Boozer angles `(θ, φ)` on `S` the strength is `b(Mθ - Nφ)`, where the integers
`M, N` are coprime and `b` is smooth and `2π`-periodic. A constant `b` is allowed.""",
"""A smooth scalar-pressure equilibrium with nowhere-zero magnetic field on an open
solid torus. The flux surfaces surround the closed field line `Γ` and shrink to it.
Each surface admits its own Boozer angles, coprime pair and strength profile. No
compatibility of these choices across surfaces or pressure law in `s` is assumed.""",
"""Some Boozer angles on `S` have the preferred winding pairs and express the strength
as a `2π`-periodic function of the first angle alone. This includes constant strength.""")
