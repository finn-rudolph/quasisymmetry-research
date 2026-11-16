# Exact deletion of redundant quartics in the umbilic W=-2 fiber

This is a generator-reduction lemma. It establishes no exclusion by
itself. Source equation indices below are zero-based in
`runs/restart_cert_h0_Wm2_Q_L10.json`, whose ordered equation-list SHA256
is `39a3d0ec827a69cd107785d52e46da4e0443f2fd0840f023694c00dab995744e`.
The physical scope remains `(a,h,k,r,t)=(1,0,1,1,1)` with the **additional
third-jet constraint W=-2**.

Let f_i denote those 22 source polynomials over Q. The last two, f_20
and f_21, have degree three; f_12,...,f_19 have degree four.
Four explicit identities, checked literally by the completed run, are

    f_15 = k4v4 * f_20,
    f_17 = k3v2 * f_21,
    f_18 = (k3v3-27/16) * f_21,
    f_19 = k4v4 * f_21.                              (1)

The tiny rational linear solve places all remaining quartics in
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
and 32009. Finite-field span comparisons use the fixed Q-source degree
bounds, as in `restart_macaulay.py`; no assumption that polynomial
degrees survive reduction is needed. There is no polynomial division, parameter inversion, new
guard, or affine-variable specialization. The seven original variables
and the geometric scope remain unchanged.

## Completed certificate and measured resource effect

The completed exact-Q solve has 144 monomial rows and 16 independent
basis columns. **All eight quartics passed**, with every reconstructed
membership verified literally and every multiplier of degree at most
one. Both primes 32003 and 32009 passed the denominator checks. The
saved model has 14 equations in the same seven variables; rows 12
through 19 are exactly the deleted rows.

At D=9 in seven variables, each quartic contributes
`binomial(7+5,7)=792` multiplier columns. Removing all eight lowers the
measured column count from 11236 to 4900. The actual reduced census
retains 9619 monomial rows, about 47.14 million augmented entries and a
1.467 GB planning estimate, passing the original gates. This preserves
the entire degree-nine certificate space by the lemma; it is not a
restriction to a smaller certificate ansatz. The degree-ten planning
estimate is about 4.772 GB and fails the gate. These estimates remain
scheduling heuristics under the runner's actual 4 GB cap.

Reproduce the completed exact deletion checks with:

```sh
SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_h0_redundancy.py --tag restart_h0_redundant_reduced > swarm/X29/runs/restart_h0_redundant_reduced.txt 2>&1
```

Root executed these checks successfully. The exact reduced Q model is
`runs/restart_h0_redundant_reduced.json`; its accompanying
`.certificate.json` contains every literal membership identity, source
index, degree/denominator check, and hash. Its readable execution log
is `runs/restart_h0_redundant_reduced.txt`. Root also reran the cleanup
successfully against the final script. The subsequent degree-nine
Macaulay rank calculation is separate evidence: at 32003 it returned
rank 4608 and augmented rank 4609, so this degree-nine support has no
identity over that prime. The equality of column spans proved above
transfers that bounded-support result to the original 22-generator
model. It is neither a Q rank comparison nor an ideal nonunit proof.
No rational ideal exclusion follows just from this generator reduction.
