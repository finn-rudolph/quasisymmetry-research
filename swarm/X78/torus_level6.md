# Two-dimensional position projections tested on five-dimensional sections

The first cluster run at 65537 reached its 2,100-second solver cap after two preemptions and gave no basis. Its linear position pencil expresses \(d\) as an affine function of \(c\); the numerators of \(\Psi,N_u,N_v\) have total degrees 26,31,31. I replaced a longer retry with five-dimensional tests in which an inverse position is an explicit coordinate. [SL37 record](../../rounds/R15/cluster_out/X78_SL37/SL37_31497974.txt), [original input](cluster/README.md).

Fix \(\delta=1\), lower tuple \((21788,6888,19272,13681,21986,33157,57281)\), and \(t=7633\), as on the cluster pencil. Let \(c_0=44486,\ d_0=52806\). The first section has \(cd=c_0d_0\), the second \(c=c_0\). In each, both \(t\) and a second position function are fixed and four velocities are free. For the product section the ambient equation is \(cd=S\ne0\); for the coordinate section the ambient equation is \(y\bar y=1\), \(d=y\). All are over the indicated finite field or its algebraic closure.

For a polynomial in the velocities \(a,u,v,e\) and the free torus parameter \(y\), multiply each row by \(y^{-s}\) and use \(y\bar y=S\) to express positive and negative powers in distinct variables. Here \(S=c_0d_0\) in the product case and 1 in the coordinate case. If a monomial has velocity degree \(m\) and \(y\)-power \(k\), its total degree becomes \(m+|k-s|\). The minimizing shift is the midpoint, rounded down, between \(\max(m+k)\) and \(-\max(m-k)\). Both variables are units throughout the section. The input therefore has the same zero set there as the set of original Laurent rows. Suppressing the optional recovery guard enlarges the test set, so a unit on the enlarged section is sufficient. The three level-six total degrees on the product section are 14,17,17. [Generator](torus_level6.py).

The hybrid test uses the four level-five constancy equations \(G\), the genuine middle quartic consistency and two outer quartic derivative rows, and \(D^k\Xi\) for \(2\le k\le8\). An invariant component satisfying \(G=0\) must satisfy every \(D^k\Xi=0\). For these scalar iterates the code imports X64's independently derived nine-coordinate Bishop field, differentiates there, and only then specializes the positions. In the X78 chart \(J=cd\,e/i\). The independently constructed \(D\Xi\) is compared with the first row of \(G\), up to a Laurent monomial unit. The latter rows are generated from the X78 raw level-six export. A result using the additional Lie derivatives measures the invariant part on the section; no implication from \(D\Phi_6=0\) alone to \(D^2\Xi=0\) is assumed.

For any hypothetical complex invariant component whose image in positions has dimension at least two, \(t\) is nonconstant and at least one of \((t,c)\), \((t,cd)\) is algebraically independent on that component. If both \(c\) and \(cd\) were algebraic over \(\mathbb C(t)\), then so would \(d\). A complete function-field exclusion for both projections would therefore preclude such a component. Fixed sections over finite fields can miss exceptional fibres of dominant affine maps. Results below refer to the specified sections. [Projection criterion](invariant_bounds.md).

## Two projection tests

| Section | Prime | Full dimension before the equations | Invariant subset | Solve |
|---|---:|---:|---|---:|
| \(t=7633,\;cd=c_0d_0\) | 65521 | 5 | empty | 34.4 s |
| \(t=7633,\;cd=c_0d_0\) | 65537 | 5 | empty | 37.5 s |
| \(t=7633,\;c=c_0\) | 65521 | 5 | empty | 30.1 s |
| \(t=7633,\;c=c_0\) | 65537 | 5 | empty | 33.0 s |

The four hybrid runs used msolve with \(\texttt{-g 1 -l 44}\); an exact \(\texttt{-l 2}\) rerun of the 65537 product input returned the same unit in 57.6 seconds. Every row is necessary on an invariant orbit. All four unit ideals were obtained without the extra inverse for \(g_ag_b\). [Product 65521](torus_hybrid_65521.txt), [product 65537](torus_hybrid_65537.txt), [exact replay](torus_product_exact37.txt), [coordinate 65521](torus_coord_65521.txt), [coordinate 65537](torus_coord_65537.txt).

To reproduce, use the lane runner on \(\texttt{torus_level6.py p hybrid --top 8}\) with each prime substituted for \(\texttt{p}\), then repeat with \(\texttt{--section coordinate}\). Add \(\texttt{--exact}\) for an exact leading-ideal replay. The \(\texttt{five}\), \(\texttt{six}\), and \(\texttt{full}\) modes use \(G\) alone, \(G\) with the three quartic conditions, and \(G\) with those conditions plus the scalar \(H^6_{23}[1]\), respectively. The default has no additional \(D^k\Xi\). [Derivation and independent checks of the scalar equation](line6_scalar.md).
