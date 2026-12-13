# A small final elimination on the two moving families

**Proposition Q (exact internal checks, CLAIM).** Neither geometric
family in [Theorem P](level5.md) satisfies the ten equations on a
nonconstant real arc. This gives a short replay of the conclusions
of [X31 Theorem F](../X31/fifth_theorem.md) and the relevant part
of [X87's half-speed exclusion](../X87/bounded.md). We retain the
free $c_{03}$ and use no gauge choice. The elimination uses the
first left-kernel combination of X31, a different choice of lower
pivots, a scaling and five small resultants.

Write $w=Dk$ and use $a=1,2$ with
$$
 n=a\omega,\quad w^2=\omega^2(2A-k^2-k^{-2}),\qquad
 Dw=\omega^2(-k+k^{-3}),\quad A>1,\quad \omega\ne0,
$$
$$
 \sigma=w/(\omega k),\qquad
 \tau=I+(1-a)A\omega-\omega/k^2,\quad I=I_2 .
$$
In any original row $Y$ write $Y[j,l]=[k^j w^l]Y$, reducing
$w^2$ as above. An identity on the arc forces each coefficient to
vanish. Otherwise $w$ would be rational in $k$ or a nonzero Laurent
polynomial would vanish on an interval. The first alternative fails
because $k^4-2Ak^2+1$ has four simple roots. All calculations take
place on this actual family, so no unknown higher Puiseux jets enter.

## Fifteen lower constants

Build the ten polynomials from [X87's recurrence](../X87/boozer.py),
function ellipse, without specializing any profile. In each column
solve downwards, substituting after each pivot. Entries in the table
are $(Y[j,l],\text{unknown})$. The last six are the same choices.
Each pivot coefficient is a nonzero rational times a Laurent monomial
in $A,\omega$ as printed in [the transcript](ellipse_cert.txt).

| $a=1$ | $a=2$ |
|---|---|
| $Q_2[1,1],b_{11}$ | $Q_2[1,1],b_{11}$ |
| $C_{32}[1,1],c_{21}$ | $C_{32}[1,1],c_{21}$ |
| $Q_2[2,0],b_{02}$ | $Q_2[2,0],b_{02}$ |
| $Q_3[-2,0],b_{20}$ | $C_{32}[2,0],j_2$ |
| $C_{32}[2,0],j_2$ | $Q_3[2,0],c_{12}$ |
| $Q_3[2,0],c_{12}$ | $Q_2[-2,0],b_{20}$ |
| $Q_2[0,0],\mathrm{pp}$ | $Q_2[0,0],\mathrm{pp}$ |
| $C_{32}[0,0],I_4$ | $Q_3[-2,0],c_{30}$ |
| $Q_3[0,0],c_{30}$ | $C_{32}[0,0],I_4$ |
| $C_{43}[0,0],e_{13}$ | $C_{43}[0,0],e_{13}$ |
| $C_{42}[1,1],e_{31}$ | $C_{42}[1,1],e_{31}$ |
| $C_{43}[1,1],e_{04}$ | $C_{43}[1,1],e_{04}$ |
| $C_{42}[2,0],e_{22}$ | $C_{42}[2,0],e_{22}$ |
| $Q_4[2,0],e_{40}$ | $Q_4[2,0],e_{40}$ |
| $Q_4[0,0],\mathrm{pp}_2$ | $Q_4[0,0],\mathrm{pp}_2$ |

At **half speed** ($a=2$) the resulting equations give immediately
$$
 12 C_{52}[4,0]+18\omega C_{53}[3,1]=8\omega^3\ne0.
$$
This calculation never needs the uniqueness of X31's real point.

## Full speed

Take $a=1$. If $I=0$, the necessary equation
$$
 Q_4[-2,0]=(A-1/A)\omega^4+3\omega^2/2=0
$$
fails. Hence $I\ne0$. Use just four additional polynomials. Form
$$
\begin{aligned}
 F_0 &=\frac{A}{\omega I^2} Q_4[-4,0],&
 D_0&=A C_{42}[0,0],\\
 H_0 &=\frac{A}{\omega} Q_5[-4,0],&
 K_0&=A^2\omega\left(-\frac{C_{52}[0,0]}{4A}
 -\frac{\omega C_{53}[1,1]}4+\frac{C_{54}[0,0]}{2A}+C_{54}[2,0]\right).
\end{aligned}
$$
All free coefficients cancel, including $c_{03}$. Put $r=\omega/I$,
$x=I^2$. Substitute $\omega=r I$, divide the first three expressions
by $I$, then replace the remaining even powers of $I$ by powers of
$x$. Take primitive parts in $\mathbb Q[A,x,r]$. In graded reverse
lexicographic order $A,x,r$ leave the first two polynomials unchanged,
replace the third by its ordinary division remainder by the first two,
then the fourth by its remainder by the three available polynomials.
These operations impose necessary equations by direct multiplication.

Now take
$$
 R=A^2,\quad u=A I^2,\quad v=\omega/(A I).
$$
On substituting $x=u/A,r=A v$, all powers of $A$ within each
polynomial have common parity. Divide by the smallest occurring
power of $A$ and use $R$. In this and all remaining steps remove
only powers of $R,v,u,R-1$ and nonzero numerical constants. The
resulting $F,D,H,K$ in $R,v,u$ have $12,22,11,46$ terms respectively,
listed in [the output](ellipse_cert.txt). Their degrees in $R$ are
$2,3,1,4$.

Let $[a,b]$ denote the resultant in $R$ with the allowed factors
removed. Form
$$
 P=\mathrm{Res}_v([F,H],[F,D]),\qquad
 Q=\mathrm{Res}_v([F,H],[H,K]).
$$
After the same removals these have degrees $72,85$ in $u$ and
gcd one. Thus there is no simultaneous solution. Even if a leading
coefficient drops under specialization, a common finite root makes
the original Sylvester determinant zero.

## Exact check

From the repository root run
```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/ellipse_cert.py
```
[Coefficient extraction and pivots](ellipse_direct.py) ·
[elimination](ellipse_cert.py) · [transcript](ellipse_cert.txt).

The checker re-evaluates every original coefficient after the fifteen
pivots. For each resultant it checks the full polynomial against direct
Sylvester determinants. For degrees $m,n$ in the eliminated variable,
the bound in **each** remaining variable $z$ is
$n\deg_z f+m\deg_z g$ by the row counts. The proposed polynomial is
checked against this bound and agrees on a Cartesian grid with one
more point than the bound in each variable. Thus these checks are
identities over $\mathbb Q$. The five matrix sizes are $3,5,5,15,18$,
with $70,208,266,115,151$ determinants respectively. The final
univariate Bézout relation is checked by multiplication in
$\mathbb Q[u]$ with multiplier degrees $84,71$. There is no
dependence on stored rows, a Gröbner basis, or an assumed symmetry
of the profile constants.

For a comparison with the M23/X31 recurrence at both frequencies
before any pivots, see [ellipse_audit.py](ellipse_audit.py)
and [its transcript](ellipse_audit.txt). This comparison also
checks the final equations with the additional modes in
[Proposition R](quartic.md).
