# Twenty direct necessary final conditions

`restart_genuine.py` can resume an exact non-final stage-10 checkpoint
and replace the final stage-11 cokernel calculation by twenty natural
conditions. It retains every lower-stage residual and every declared
inverse relation. Its exported contract is **NECESSARY ONLY**: a unit
ideal excludes a full invariant stage-11 completion, while a nonunit
result by itself does not produce one.

## Lemma (necessity, no rank assumption)

Let the level convention and invariant parity be those of X27. Normalize
`B(0)=e_z`, take a harmonic potential chi, and write

    e_dot = u . grad chi - 1,
    e_br  = [u,grad chi].

For a fixed invariant jet through level L-1, every full level-L
completion satisfies all odd degree-(L-4) coefficients of

    C_L(E_L) = Delta(partial_z (e_dot)_(L-1)
                      + (e_br,z)_(L-2)) = 0.              (1)

These coefficients do not depend on the still-unknown level-L
coefficients. At L=11 there are twenty of them.

Proof. A complete jet sets both residuals in (1) to zero at the indicated
degrees, so (1) is necessary. To prove independence of the top unknowns,
write their increments as a homogeneous harmonic polynomial h=chi_L
and a homogeneous vector polynomial v=u_(L-1). Let
`D=u(0).grad`. Their symbol residuals are

    delta e_dot = D h + v_z,
    delta e_br,z = D partial_z h - partial_z v_z.

Applying C_L gives

    Delta(partial_z(Dh+v_z) + D partial_z h-partial_z v_z)
      = 2 D partial_z Delta h = 0.

Thus one may compute (1) with the top coefficients set to zero. This is
valid for every first jet u(0), including a=0; it uses no division or
nonzero-strain, rank-two or regular-flux hypothesis. In characteristic
zero the displayed calculation is literal; in positive characteristic
it is still a polynomial identity.

The involution makes e_dot even and e_br,z odd, so (1) is odd. Among
degree-seven monomials x^a y^b z^c, odd parity means b+c odd. The count
is 2+4+6+8=20. QED.

The complete-extension theorem of M18/X12 explains why these are the
genuine compatibility conditions modulo lower-stage equations and
divergence identities. This implementation does not rely on that
sufficiency theorem: the necessity lemma alone justifies an exclusion
obtained from its ideal.

## Sparse formula and implementation

For target monomial m=(a,b,c) and coordinate i, the bracket part uses the
raw z-component bracket row at m+2e_i with coefficient

    (m_i+2)(m_i+1).

The dot part uses its raw row at m+2e_i+e_z. Its coefficient is
`(m_i+2)(m_i+1)(c+1)` when i differs from z, and
`(c+3)(c+2)(c+1)` when i=z. Thus each target uses six raw rows.
The script builds these integer derivative maps directly from the
monomial labels, combines their bilinear coefficients before expanding
the reconstructed lower jet, and never forms the full raw residual
array or the many extra divergence-syzygy rows.

`--audit` independently assembles the full top symbol from the original
bilinear coefficient dictionary, multiplies it by these integer maps
over Q, and asserts that every entry is zero. This is a small exact
coefficient calculation, not a sampled rank or float residual test.

Example commands, to be run only in the root's sole heavy-job slot:

```sh
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_genuine.py --audit --tag restart_genuine_Q > swarm/X29/runs/restart_genuine_Q_audit.txt 2>&1
SW_TIMEOUT=300 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_genuine.py --resume swarm/X29/runs/restart_compact_s_p32003_L10.checkpoint.json --tag restart_genuine_s_p32003 > swarm/X29/runs/restart_genuine_s_p32003_build.txt 2>&1
```

Use the actual checkpoint filename from the chosen run. The resumed
model inherits all its physical parameter values, localizations and
coefficient characteristic. No genericity or characteristic-zero claim
may be inferred just from this change of final equations.
