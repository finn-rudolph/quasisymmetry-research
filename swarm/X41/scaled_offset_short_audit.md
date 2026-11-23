Last updated 2026-11-22 20:35 by X41 (Codex), independent assistant

# Independent audit of the C-free K chart

`check_scaled_offset_short.py` independently replays the18KB certificate
using Singular polynomial arithmetic and exact rational coefficient
comparison. It verifies provenance through the stored unconditional
affine11 source, the inverse weighted substitutions of the five selected
rows, and their full offset shifts with denominator12r. Each removed
row content is explicitly a nonzero rational times r or r^2. Thus these
are necessary original-affine equations, including backgrounds with C=0.

For shifted rows f0,f2,f3,f9,f23 the checker verifies, after clearing only
parameter-unit denominators, all three identities

    L0=f2,
    L1=6(f0-f3)/r,
    L2=33[31f23-11f9-2(r+8)(10r-93)f0]/[803(r+8)].

Their coefficient vectors have no offset variables. The independently
computed determinant is exactly

    det(L)=-r^2(r+8)^2*K/5511315456.

The checker also transforms the earlier source K polynomial by its
weight22 coordinate map and verifies equality up to the stored nonzero
rational scalar. A planted constant discrepancy is rejected.
Manifest: `runs/check_scaled_offset_short.json`.

On the original parameter chart z*r*(r+8)*(r+16)*(r-2)*(r-8)!=0,
every solution annihilates these three linear forms. If K!=0, their
matrix is invertible and the three offsets vanish. No C or background
factor was divided out, so the conclusion applies on C=0 as well.
Scheme-theoretically, after localizing at K the offsets belong to the
source ideal by the adjugate identity. Imposing the candidate low-normal
formulas therefore leaves that localized ideal unchanged.

This strengthens the necessary chart but does not settle K=0, the
original parameter guards, or global finiteness of the full projection.
The source audit starts with the stored unconditional affine model;
its prior original-J triangular reduction is used, not reimplemented.
