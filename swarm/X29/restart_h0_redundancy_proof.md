# Exact deletion of redundant quartics in the umbilic W=-2 fiber

This is a generator-reduction lemma. It establishes no exclusion by
itself. Source equation indices below are zero-based in
`runs/restart_cert_h0_Wm2_Q_L10.json`, whose ordered equation-list SHA256
is `39a3d0ec827a69cd107785d52e46da4e0443f2fd0840f023694c00dab995744e`.
The physical scope remains `(a,h,k,r,t)=(1,0,1,1,1)` with the **additional
third-jet constraint W=-2**.

Let f_i denote those 22 source polynomials over Q. The last two, f_20
and f_21, have degree three; f_12,...,f_19 have degree four.
Four explicit proposed identities, checked literally by the script, are

    f_15 = k4v4 * f_20,
    f_17 = k3v2 * f_21,
    f_18 = (k3v3-27/16) * f_21,
    f_19 = k4v4 * f_21.                              (1)

The optional tiny rational linear solve seeks the remaining quartics in
the span of the 16 polynomials `m*f_20,m*f_21`, with m equal to one or
one of the seven variables. Each successful solve is accepted only
after the reconstructed polynomial identity is independently checked
in FLINT over Q. Failed membership attempts leave the target generator
in place. Every successful multiplier is explicitly stored and verified
to have degree at most one. No field value is sampled.

## Lemma: ideal equality and preserved finite-degree certificate power

Suppose a subset J of these quartics satisfies verified identities

    f_j = ell_(j,20) f_20 + ell_(j,21) f_21,
    degree ell_(j,i) <= 1,       j in J.              (2)

Delete precisely the rows in J and retain every other source row,
including f_20 and f_21. Then the generated ideals over Q are equal.
Moreover, for every D>=4, the total-degree-D Macaulay column span formed
with bounds `degree(h_i)<=D-degree(f_i)` is unchanged.

Proof. The reduced generators are a subset of the original generators,
so their ideal is contained in the original ideal. Every deleted row
belongs to the reduced ideal by (2), proving reverse containment.
For a deleted degree-four row and any multiplier m with degree at most
D-4, identity (2) expresses `m*f_j` using the retained cubic rows with
multipliers `m*ell_(j,i)` of degree at most D-3. These are allowed in the
retained degree-D Macaulay space. Hence every deleted column is in the
reduced column span; the reverse containment is immediate. QED.

All identities also hold at primes not dividing any source or witness
denominator. The script explicitly verifies this condition for 32003
and 32009. There is no polynomial division, parameter inversion, new
guard, or affine-variable specialization. The seven original variables
and the geometric scope remain unchanged.

## Expected resource effect, conditional on verified deletion

At D=9 in seven variables, each quartic contributes
`binomial(7+5,7)=792` multiplier columns. The four identities (1) would
remove 3168 columns from the measured 11236-column matrix, leaving
8068. If all eight quartics pass the affine-span test, only 4900 columns
remain. The monomial row count cannot grow from its measured bound 9619.
Both outcomes fit beneath the original 90-million-entry gate without
weakening the degree-nine certificate search.

The root must execute the checks before reporting which deletions pass:

```sh
SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_h0_redundancy.py --tag restart_h0_redundant_reduced > swarm/X29/runs/restart_h0_redundant_reduced.txt 2>&1
```

The helper implementing this script has not run it. Success creates an
exact reduced Q model and `*.certificate.json` containing every literal
membership identity, source indices, degree checks, denominator checks,
and hashes. A subsequent Macaulay computation still requires its own
completed rank/identity evidence.
