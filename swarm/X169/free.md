# Pressure slopes without a monotonicity hypothesis

**CLAIM for review**, with an **exact** rational certificate. Write
$$
 g_p=2\left(C-\sqrt{C^2-p^2}\right),\qquad C=p(p+2).
$$
Thus $g_2=16-4\sqrt{15}$ and $g_3=30-12\sqrt6$.

Under the assumptions of [pair.md](pair.md), replace its profile
restriction by
$$
               0\le\lambda\le g_3\qquad\text{on the disk}.
$$
There is **no restriction on the sign of the derivative** of
$\lambda$. Then all the conclusions of pair.md, [inner.md](inner.md),
[tiny.md](tiny.md), [lattice.md](lattice.md) hold with $D_3$ deleted.
In particular common helicities force rotation without size hypotheses,
and different ones require inner line $D_1$ or $D_2$ and the corresponding
outer Robin zero. At positive limiting inner radius they require the
**other** one of these modes to have a Robin zero there. The stronger
fifth-root size conclusion of [fifth.md](fifth.md) applies.
The arguments of [polygon.md](polygon.md), [wave.md](wave.md)
and [transfer.md](transfer.md) apply with only the pair 12 possible,
so neither the cubic nor the reverse stress comparison is needed.

If $0\le\lambda\le g_2$, even $D_2$ is deleted. This proves rotation
for all pairs with positive limiting inner radius and for all pairs
at any positive power size bound in $C^{20}$, as in tiny.md.
Without either hypothesis asymmetric pairs could still have an
inner $D_1$ shrinking to zero, with bending flat compared to the
first oscillatory gradient at the centre.

## Proof

For $0\le\lambda\le g_p$, use the constant barrier $-g_p/2$ for
$v=h'/h$ in [wide §3](wide.md). At that barrier
$$
 p^2-v^2-\lambda(v+C)\ge p^2+g_p^2/4-g_p C=0 .
$$
Scalar comparison, starting sufficiently far to the left with
$v$ near $p$, works even at equality. There is no upward escape
since $p$ is an upper barrier and an initial value just above
$p$ also suffices. Thus there is no zero of $h$ at finite log
radius and $v+C>0$. This deletes the stated kernels on the full
disk and all smaller disks.

It remains to verify the pure-double obstruction of wide.md for
$p=1,2$ without the positive lower bound on $\lambda$ to the
right of the first zero. In fact it holds for $p=1$ up to $.63$
and for $p=2$ up to $.60613>g_3$. Use exactly (1)–(4) of that
file, with these respective upper endpoints for $\Gamma$.
Use only **two constant rows** of the quadratic test, one to
each side of the first selected zero. The matrices are the rows
of PAIRS in [free_cert.py](free_cert.py), same convention as wide.
Both sides now use the full interval $[0,\Gamma]$ for $\lambda$.
The script checks rational enclosures of the two Riccati roots,
the four left corners for (4), the two right corners and two
coefficients at infinity, all after subtracting $9\cdot10^{-6}I$.
It checks $M_{11}=0$ and verifies positive jumps of $K_{11}$
exceeding $.00239$ and $.00093$ respectively. Hence the integral
is strictly positive by wide §4, impossible. See the
[exact log](free_cert.txt). The [float64 search](free_sdp.py)
and [search log](free_sdp.txt) only supplied coefficients.
The same simple optimization did not give a strict margin for
$p=2$ at $.63$, which says nothing about more general tests.

All estimates of pair §1 only use the upper bound $.63$. In
[stress §1](stress.md) the spectrum is also independent of
monotonicity. Its final use of monotonicity at $p=3$ is now
unnecessary since that first signal cannot vanish even once.
The remaining arguments cited above use no profile monotonicity
outside those inputs. In particular the cases with three distinct
kernel indices in the product estimates of wave §§3–4 drop out.
This proves the assertions.

