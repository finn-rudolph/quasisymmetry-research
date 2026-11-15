# Independent mathematical audit of the low-sixth-jet exclusion

Auditor: X27 degenerate-geometry helper. Inspected
`lowjet_certificate.py`, the saved `runs/lowjet_certificate.json`,
X12's `rational.py` and `compatibility.md`, and M18's symbol/transfer
formulas. This audit did not rerun the heavy calculation.

## Conclusion

The augmented-minor argument is valid on the real invariant Z2 stratum
where B0 and u0 are independent. The certified coefficient box should
explicitly be checked to stay in that stratum; M18's center has this
property by its reported normal form. Any hypothetical stage-11
extension of a boxed low-sixth-jet is automatically in Z2, so there is
no need for every point of the raw interval box to satisfy low equations.

The homogeneous high-block kernel argument needs only the second jet,
not a previously known stage-10 point. It therefore supports exclusion
with *all* levels 7 through 11 free.

## Structural rank bound

After an orthogonal rotation preserving the fixed x-line and a magnetic
scaling, write B0=e_z and u0=(0,a,1), with a!=0. Let D=a d_y+d_z.
For level n=10 or 11, the invariant symbol kernel is the direct sum of:

* stream: chi=0, u=(psi_y,-psi_x,0), where psi(x,y) is degree n and
  even in y;
* A: chi=f(x,y), with f harmonic, degree n, odd in y, and
  u=(az f_xy,az f_yy,-a f_y);
* B: chi=g(x,y-az), where g is harmonic as a three-dimensional
  polynomial and is odd under (y,z)->(-y,-z), with u=0.

Each of A and B has one real dimension. The stream has six dimensions
at both n=10 and n=11. Independence follows from a!=0 and n>=2; the
usual total-symbol theorem and parity give exhaustiveness. Thus both
invariant kernels have dimension eight.

The level-11 transfer from K10 into genuine conditions has image of
dimension at most five. Indeed the stream image and A image lie in the
four-dimensional space of degree-seven polynomials in (x,y) odd in y.
This follows directly from M18's transfer formula and H23=0 in the
invariant second-jet normal form. The B summand adds at most one
dimension. Hence ker T11 has dimension at least three.

Every vector of this transfer kernel can be completed with a level-11
response. X12's all-level compatibility theorem says that the full
symbol cokernel is exactly its divergence syzygy plus the Phi map.
The Phi condition is zero by definition of ker T11. The divergence
syzygy is automatic using only Z2: the varied terms start at level10,
the degree-eight syzygy being tested contains the background div-u
constant (zero on Z2), and higher background residuals enter too late.
Equivalently this follows by linearizing

    div[u,B] + B.grad(div u)=0

at the invariant second jet, since B is represented by a harmonic
potential. Averaging any real level-11 response under the involution
gives an invariant response.

These three completed tails are independent of the eight pure K11
tails, by their first nonzero level. Therefore the levels7..11 block
has nullity at least eleven and rank at most 396-11=385. Only levels10
and11 were needed to construct this universal subkernel; lower high
levels are simply set to zero.

## Interval and assembly logic

The equations at stage11 are quadratic and their weighted level is the
sum of the two input levels minus one. Therefore two inputs of levels
at least7 cannot interact at stage11 (7+7-1>11). The high system is
exactly A(low6) high+b(low6)=0.

The script chooses row/column indices using floating arithmetic but
reassembles the chosen 386-by-386 augmented minor from X12's exact
Fraction coefficient lists. Every center decimal is put into an Arb
ball and enlarged by the requested raw coefficient radius. The saved
radius 1e-12 determinant enclosure excludes zero. No floating
rank decision is used in the final contradiction:

    rank[A b]>=386,     rank A<=385.

Thus all invariant stage-11 jets whose low sixth jets lie in the
certified box are excluded, irrespective of the sizes or values of
levels7..11. The argument neither classifies the other stage-10
components nor excludes stage11 globally.

The exact M18 contraction point lies within radius1e-40 of the same
decimal center, so it is contained in the larger excluded low6 box.
This conclusion uses M18's accepted contraction certificate; merely
rounding the decimal center to a solution would not suffice.
