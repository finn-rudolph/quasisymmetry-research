# X152 brief notes

**Closest work.** [S6](../../rounds/R22/strategy/strategy.tex#L1034),
checked by [Q5 §§4b, 6c, 13c](../../rounds/R22/strategy/REVIEW.md),
derived the forced lower equations and a sufficient contact test.
[M23 Thms 6–7](../M23/theorem.md#L161) and [X31 §§1, 4](../X31/result.md)
treated the particular branch, including three certified closed axes.
[X148](../../knowledge/graph/d4dd018b.md) achieved angular QS on an
isolated active torus. X152 asks about nonzero homogeneous data on an
entire filling.

**First test, exact algebra, internally checked.** From the root run
`PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 swarm/sw run X152 swarm/X152/brief/pilot.py`.
[Script](brief/pilot.py) using Q5's disk, [output](brief/pilot.txt).
On M23's zero-quadrupole family use $A>1$ for its shape parameter,
$k^2=A+\sqrt{A^2-1}\cos(2\nu l)$, $\sigma=k'/(\nu k)$,
$\tau=I_2-\nu/k^2$. Put $K=k^2-A,\ Y=k^2\sigma$,
$(u,v)=(\cos\theta,\sin\theta)$. With $j$ the **old** transform
coefficient $j_2$ per unit arclength, the replacement
$$
j_2\mapsto0,\qquad I_4\mapsto I_4-Aj,\qquad
\beta_2^{\rm osc}=j\{Y(u^2-v^2)+2Kuv\}
$$
preserves $Q_2,C_{32},Q_3$ identically for free lower profiles.
Indeed $K'=2\nu Y,\ Y'=-2\nu K$. With $j=\nu(1-2AI_2^2)/4$ and the
other M23 constants this gives a genuine nonzero harmonic through L4
on all three X31 controls, $w=3/2$.

For necessity at $q=1$, the first harmonic contributes $2\nu b/3$
to $Q_2$. Under $l\mapsto l+\pi/|\nu|$ that term changes sign while
the rest is unchanged. Thus $b=0$ and $a=b'/\nu=0$. For the second
write $(c,d)=(UK+VY,-UY+VK)$ in S6's basis. The printed Laurent rows
are independent coefficient tests since opposite signs of $\sigma$
occur at each interior $k$. $Q_2$ gives $b_{11}=0,\ b_{20}=b_{02}+1/2$.
The $k^{-2}$ row of $Q_3$ gives $b_{02}+p_\psi(0)/2=j/\nu$.
The $k^2\sigma,k^2$ rows of $Q_3,C_{32}$ then give $U=0,V=j$.
This recovers the old lower equations by the inverse replacement.

**Likely failure.** At L5 the $k^{-4},k^{-2}$ coefficients of $Q_4$
are still $2\nu I_2^2F_4/(5A),\ \nu(2AI_2^2-5)F_4/(10A)$ with M23's
$F_4$. Thus the three closed controls still fail by X31's bounds.
At $q=2$ degree three has no allowed mode. At $q=1$ those odd modes
are antiperiodic and cannot change the periodic obstruction.
Yet the projection in the script annihilating the upper columns shifts by
$\nu(2AI_2^2-1)(3AI_2^2-1)/5$. Transferring all particular exclusions
would be unsafe.

**Launch.** The pilot exhibits a new way for the angular freedom to
survive on a real closed axis and a precise failure at the next order.
Keep S6 §7.3 open to either construction or obstruction, with Q5's
degree and shear corrections. Neither general moving axes nor other
members with $F_4=0$ are decided by this test.
