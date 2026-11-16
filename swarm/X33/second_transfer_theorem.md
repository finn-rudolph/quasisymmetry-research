# X33: exact second-transfer degeneracy at level n=6

Evidence: exact-Q polynomial matrix extraction, supplemented here by a
complete elementary rank proof. The theorem concerns one fixed rational
second jet and the level-6 to level-8 homogeneous extension map. It is not
an all-n transfer theorem or an existence/nonexistence decision for fields.

## 1. Fixed data, coordinates, and extraction scope

Fix X24's generic second jet:

```
p=x+x^2+2xy+3y^2-xz-yz-z^2+higher,
B=(x+y+2z,-4x-2y+2z,1+x+2y+z)+higher,
C=2+p+higher, D=3+higher.
```

Use the exact polynomial Z5 chart in
`swarm/X24/runs/chart29_generic.json`, with its named coordinates. Set

```
a = k3_6, b = k3_7,
L = a-4b-42,
W = 216-8a+16b.
```

Here W is the rank-two guard `det(grad F,grad G,B)(0)`. The fixed values are
G0=2 and normalized strain H=[[4,-1,0],[-1,-4,0],[0,0,0]]. The other seven
level-3 chart parameters do not occur in the matrix below, although they
and the higher parameters can occur in the inhomogeneous compatibility
equations.

Construct the constant-pivot model with

```
Model(stage=9, prime=0, compact=True, latest=True,
      gauge=False, span=False)
```

and perform steps 6,7,8. Its retained compatibility counts are 1,5,13.
At stage 7, first-transfer elimination leaves seven level-6 junk coordinates:

```
(k6_0,k6_1,k6_2,k6_3,k6_4,k6_5,k6_11).
```

The first five retained conditions at stage 8 are independent of these
coordinates. The eight new retained stage-8 conditions are jointly affine
in them. Their derivative is the 8-by-7 matrix M(a,b) saved exactly in
`runs/second_transfer_Q.matrix.json`. Every entry is affine in a,b.
The extraction is reproduced by `second_transfer.py`; it uses no parameter
pivot or numerical rank threshold. The saved nullspace and maximal-minor
files independently retain all coefficients used in the computation.

The model's geometric interpretation uses M19's complete extension lemma
inductively: on the common zero set of the earlier compatibility conditions,
the eight new conditions are exactly the remaining stage-8 extension
conditions after first-transfer absorption. Variations of the seven
coordinates preserve the earlier five retained conditions, which are
independent of them. Thus M is the reduced second-generation transfer on
such earlier-compatible backgrounds. The matrix exists algebraically at
all chart parameters, whether or not those parameters admit an earlier
compatible background. The rank statement below is an unconditional
identity for that explicitly defined matrix.

## 2. The rank theorem

**Theorem ST6.** Over any characteristic-zero field, for every a,b,

```
rank M(a,b) = 6 if L!=0,
rank M(a,b) = 5 if L=0.
```

There is no additional rank drop anywhere on L=0. The kernel is

```
L!=0: span{e},
L=0:  span{e,v},

e = (1,0,0,0,0,0,12),
v = (0,1,5/2,10/3,5/2,1,-2).
```

The vector e is the constant pressure-tail direction in these coordinates.
The following two identities hold as polynomial identities in a,b:

```
M e = 0,
M v = L*(80,240,0,240,0,80,0,0)^T.                 (1)
```

**Proof.** Number rows from 0 to 7 and write the argument of M as

```
(q,x1,x2,x3,x4,x5,r).
```

The only nonzero entries of column q and column r lie in row 0 and are
1536 and -128, respectively. Thus `M e=0`. Subtracting q times e sets q=0
without changing M's value. In this quotient, row 0 determines r uniquely
from x1,...,x5, since its r coefficient is the nonzero constant -128.

Rows 4 and 2 are, respectively,

```
-960*x1+960*x5,
-480*x1+384*x2-288*x3+384*x4-480*x5.
```

Consequently they vanish exactly when

```
x5=x1=t,
s=x2+x4, d=x2-x4,
x3=(4/3)*s-(10/3)*t.                              (2)
```

The change from x2,x4 to s,d is invertible in characteristic zero. Row 6
is the negative of row 2, and row 7 is zero. It remains to impose rows
1,3,5. Direct substitution of (2) gives these three rows exactly as

```
48*L*s - 1152*d,
5760*t + 48*(L-24)*s,
16*L*s + 384*d.                                   (3)
```

For an explicit check of the parameter arithmetic, the s coefficients
before identifying L are `48a-192b-2016`, `48a-192b-3168`, and
`16a-64b-672`. The t coefficients are 0,5760,0, and the d coefficients
are -1152,0,384. These follow by collecting the corresponding saved
matrix entries after `x2=(s+d)/2`, `x4=(s-d)/2`.

After division by the nonzero constants 48,48,16, equations (3) are

```
L*s-24*d=0,
120*t+(L-24)*s=0,
L*s+24*d=0.                                       (4)
```

If L!=0, the first and third equations force s=d=0, and the second then
forces t=0. Equations (2) give x1=...=x5=0, and row 0 gives r=0 in the
q=0 quotient. The original kernel is therefore exactly span{e}; its
dimension is one and the rank is six.

If L=0, equations (4) instead force d=0 and t=s/5. This is precisely
one free direction in the q=0 quotient, with no further loss of rank.
Choose s=5, so t=1. Then

```
(x1,x2,x3,x4,x5)=(1,5/2,10/3,5/2,1).
```

At these values, the part of row 0 independent of q,r is

```
80a-320b-3616 = 80L-256.
```

At L=0 the row is `-256-128*r`, so r=-2. This gives v, proves the
claimed two-dimensional kernel, and proves rank five throughout L=0.
For arbitrary L, the same substitution with r=-2 gives row 0 equal to
80L, while (3) gives rows 1,3,5 equal to 240L,240L,80L. The other rows
vanish. This proves the second identity in (1). QED.

## 3. Exact maximal-minor certificate

Deleting column k6_0 preserves the rank at every parameter value: column
k6_0 equals -12 times column k6_11. For the remaining six columns in the
order

```
(k6_1,k6_2,k6_3,k6_4,k6_5,k6_11),
```

there are 28 maximal row minors. The two nonzero minors have row sets

```
(0,1,2,3,4,5), (0,1,3,4,5,6),
```

and both are exactly

```
-15028949562163200 * (a-4b-42).                     (5)
```

All other maximal minors are zero. These identities are saved in
`runs/second_transfer_Q.minors.json` and
`runs/second_transfer_Q.factors.json`; they were computed over Q using
division-free exterior products. They agree with the elementary proof.
In particular, the ideal of the six-column maximal minors is exactly
the principal ideal (L) over Q. This is stronger than knowing only their
gcd: it excludes a hidden higher-codimension rank-drop locus off L=0.
The elementary proof additionally excludes any rank below five on L=0.

## 4. The new divisor is distinct from the rank-two boundary

On L=0 one has a=4b+42 and

```
W=-16b-120=-8*(2b+15).
```

Thus the transfer-degeneracy divisor meets the regular rank-two set W!=0.
For example a=42,b=0 gives L=0 and W=-120. These are legitimate low-chart
parameter values because X24's Z5 chart is polynomial with constant
pivots. The statement does not assert that this choice solves the later
stage-6 or stage-7 consistency conditions.

The intersection L=W=0 is the single pair

```
(a,b)=(12,-15/2)
```

in these two coordinates. In particular, excluding W=0 does not justify
inverting L. A rational elimination using (5) must either retain the
additional guard L!=0 or treat L=0 as a separate branch. Simply dropping
that branch could lose regular rank-two finite jets.

### A scalar expression in this fixed normalization

There is a useful geometric expression for L at precisely the fixed second
jet above. Put F=|B|^2, G=B.grad F, and P=p+F/2. Then

```
L = (G0^2 - B0 . (grad P0 cross grad G0))/4.        (6)
```

This is a fixed-seed identity, not a proposed universal second-transfer
formula. The numerical coefficients and the appearance of G0^2 here use
the displayed normalization and second-jet data.

**Direct verification.** The saved Z5 chart gives the quadratic part of
B_z as

```
(B_z)_2 = (-5b-83/2)x^2 + (2a-40)xy + a*xz
          + (4b+51/2)y^2 + (4b+33)yz + b*z^2.
```

Write B=B0+B1+B2+... in homogeneous spatial degree. The fixed linear field
has

```
|B1|^2 = 18x^2+22xy-10xz+9y^2+9z^2,
F1 = 2x+4y+2z,
F2 = 2*(B_z)_2+|B1|^2.
```

Hence G0=2, and the linear part
`G1=B1.grad F1+partial_z F2` is

```
G1=(2a-22)x+(8b+64)y+(4b+32)z.
```

Also `grad P0=grad p0+grad F0/2=(2,2,1)`. Since B0=e_z,

```
B0 . (grad P0 cross grad G0)
  = 2*(8b+64)-2*(2a-22)
  = 172+16b-4a
  = 4-4L.
```

Together with G0^2=4 this proves (6). All six quadratic coefficients were
checked directly against the saved chart, and the differentiation above
is elementary. The expression shows how to recognize this divisor from
the field and pressure derivatives within this fixed family. It supplies
neither a corresponding formula at other second jets nor an all-n rank
statement.

## 5. What follows, and what remains unproved

- On L!=0, six of the seven level-6 junk variables can be solved rationally
  from six independent stage-8 conditions. Their pivot is a nonzero
  constant times L. The pressure-tail coordinate remains free at this
  second-generation step. The other two stage-8 rows yield consistency
  conditions on the remaining coefficients.
- On L=0, only five such variables are determined, and the extra leading
  direction v survives this second-generation transfer. There are three
  residual stage-8 consistency conditions. This does not say that any
  inhomogeneous stage-8 system on that branch is solvable.
- The result is **n=6 only**: level-6 junk, after first transfer at stage 7,
  tested at stage 8. No all-degree formula has been proved. Even a matching
  rank calculation at another n would remain a finite-level result until
  an all-n identity is established.
- Survival of v through this step does not imply survival through stage 9
  or 10. It does not imply that X24's stage-10 finite-type minor vanishes
  on L=0. A later transfer may kill the extra direction.
- The result does not decide the 29-parameter stage-10 core, produce a
  formal solution, or establish a toroidal equilibrium. It gives an exact
  useful branch divisor for subsequent elimination.

The extractor, matrix, constant nullspace, minors, factorization, and log
are respectively `second_transfer.py` and the files
`runs/second_transfer_Q{.matrix,.nullspace,.minors,.factors,}.json` and
`runs/second_transfer_Q.txt`. The internal structure audit performed the
rank proof above by hand from the saved matrix and ran no additional job.
