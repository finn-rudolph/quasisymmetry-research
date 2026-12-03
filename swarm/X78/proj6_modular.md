# Level six on the actual four-equation locus

Fix the lower profile vector \((h_F,h_{FF},\omega_F,\omega_G,l_{FF},l_{FG},l_{GG})=(3,5,-2,7,11,-3,2)\) and \(\delta=w_0/(2i)=1\). On the guarded complex sevenfold, the level-five first-derivative locus has a smooth three-dimensional component on which the level-six obstruction \(\Psi\) is nonzero. The section \(G=\Psi=0\) also has a smooth two-dimensional component on which the remaining level-six derivatives are nonzero. These conclusions hold over characteristic zero both at the displayed lower profile and on components dominating the space of lower profiles, including varying nonzero \(\delta\). They concern the indicated components. The dimensions of the entire zero loci and the dimensions of their invariant parts remain open.

## Equations

The frame section is \(K=1,\bar K=1/t,g=a,\bar g=a/t+\delta,Q=tc,\bar Q=d/t,Q'=tcu,\bar Q'=dv/t\). Our last coordinate is the original Bishop \(J\). Fix the values of \(\Xi,M,L\) by X73's cubic recovery. Write \(W^n_{ij}[l]\) and \(H^n_{ij}[l]\) for the ordinary \(s^l\) coefficient of the corresponding raw level-\(n\) residual along the level-four flow through the base point, with the profiles frozen at the recovered values. Use
\[
 G'=(D\Xi,W^5_{12}[2],W^5_{21}[2],H^5_{22}[1]).
\]
This defines the same zero scheme on the guard as X73's \(G=(D\Xi,(DM)(A^3),(DM)(B^3),DL)\). Indeed the two cubic mixed value rows and their two first derivatives form an invertible recovery system. Differentiating these identities gives the mixed contractions of \(DM\) equal to zero and the derivative-row coefficients applied to \(DM\) equal to the two negative second derivatives. The cubic mixed rows are independent of \(\Xi\). Similarly differentiating the recovered \(H^5_{22}\) identity expresses \(DL\) in terms of \(H^5_{22}[1],D\Xi,DM\) with a unit pivot. [Cubic recovery and guards](../X73/fibers.md)

The three quartic mixed rows at order zero followed by the first derivatives of the two outer mixed rows uniquely recover \(N\). In the moving basis \(A=(1,a),B=(1,b), b=a+\delta t\), the three value rows fix the three mixed quartic components. After freezing \(N\), the two outer derivatives determine \(N(A^4)\) and \(N(B^4)\) since \(b-a,Da,Db\) are units. The scalar \(h_{FFFFF}\) is recovered from \(H^6_{23}[0]\), whose coefficient is \(-K^3\bar K^2/12\). Set
\[
  \Psi=W^6_{22}[1],\quad Y=W^6_{13}[2],\quad Z=W^6_{31}[2],\quad H=H^6_{23}[1].
\]
On \(V(G)\) all lower recovered profiles have zero derivative. Differentiate the five recovery identities along the actual flow there. The invertible recovery matrix applied to \(DN\) has right side \((0,-\Psi,0,-2Y,-2Z)\). Differentiating the scalar equation similarly gives \(D h_{FFFFF}\) after \(DN\) is determined. Thus \(D\Phi_6=0\) there is equivalent to \(\Psi=Y=Z=H=0\).

There is also a formula for the undifferentiated raw \(H\)-residuals. In the notation of X73, the vacuum identity is \(\{F,R\}=\mathbf B(E)-h_G E+w_G R\), with \(E=W-w(F,G)\) and \(R=H-h(F,G)\). On \(V(G)\) the lower homogeneous residuals and their first arclength derivatives vanish with recovered lower profiles frozen, since their pointwise recovered identities are zero and \(D\Phi_5=0\). The recovered value equations set \(E_4=0\), and its frozen derivative is \(D E_4=\Psi\zeta^2\bar\zeta^2\). The degree-four identity consequently gives
\[
 2i(K\partial_\zeta-\bar K\partial_{\bar\zeta}) R_5=\Psi\zeta^2\bar\zeta^2.
\]
Writing \(R_5=\sum_{j=0}^5 r_j\zeta^j\bar\zeta^{5-j}\), the scalar recovery fixes \(r_2=0\). Comparing coefficients gives \(r_0=r_1=0, r_3=\Psi/(6iK), r_4=\bar K r_3/(2K), r_5=\bar K^2 r_3/(10K^2)\). In particular \(\Psi=0\) exactly characterizes all nine undifferentiated level-six rows on the recovered graph above \(V(G)\). [Vacuum residual identity](../X73/fibers.md)

## Fixed-profile witnesses

We use the columns \((\bar K,g,Q,\bar Q,Q',\bar Q',J)\) on \(K=1,\bar g=g\bar K+\delta\). The column labels remain valid if \(\delta\) is varied as a parameter. The four-column minor below uses the first four columns of the Jacobian of X73's actual \(G\), and the five-column minor uses the first five of \(d(G',\Psi)\).

| \(p\) | \((t,c,d,a,u,v,J)\) | \(G\) | \((\Psi,Y,Z,H)\) | rank-4 minor | rank-5 minor |
|---|---|---|---|---|---|
| 13 | \((3,10,12,8,5,3,7)\) | 0 | \((3,2,9,5)\) | 5 | 2 |
| 17 | \((3,1,11,9,0,3,6)\) | 0 | \((12,3,3,6)\) | 14 | 13 |
| 13 | \((3,12,6,5,8,4,9)\) | 0 | \((0,6,3,3)\) | 2 | 2 |
| 17 | \((10,14,4,10,13,4,10)\) | 0 | \((0,8,12,11)\) | 4 | 9 |

The last two points satisfy the same two additional integer equations \(Y-3Z+H=2Y+4Z+5H=0\). The full state Jacobian determinant of these two equations appended to \((G',\Psi)\) is 3 and 14, respectively. The remaining \(H\) is a unit. Consequently the zero set of these seven particular equations has an isolated simple point rejected by the eighth, at both primes and in characteristic zero. The four-equation velocity minor at fixed \((t,c,d)\), using the velocity columns \((g,Q',\bar Q',J)\), is \(5,15,0,5\) in table order. Hence the exhibited three-dimensional components through the first, second and fourth witnesses also dominate position space. [Full rows and determinants](proj6_audit.txt)

For the lift, choose the \(p\)-adic square root of \(-1\) congruent to \(8\) or \(13\), respectively. Fix the unselected state columns at integer lifts of their residues. All source and chart denominators are units at the witnesses. Multivariate Hensel's lemma lifts the \(4,5\) or \(7\) selected equations and preserves each specified nonzero minor or residual. The resulting square system has an isolated simple root, giving a characteristic-zero complex point by base change. The Jacobian criterion gives the asserted dimensions. Keeping the lower profiles and \(\delta\) as parameters makes the projection to parameter space smooth at each such point by the same state minor. The smooth locus is open and its image contains a nonempty parameter open. On the component of \(V(G,\Psi)\) through a rank-five point with \(H\ne0\), the further common zero locus has dimension at most one in that fixed-profile component. Other components may behave differently.

The sampler evaluates ordinary power series by a C monomial circuit. Its candidates are rechecked from all X64 field polynomials, all seven original level-five rows, all nine regenerated level-six rows and state dual numbers. X73's separately programmed `jets_of_outputs` checks the inferred first derivatives of every lower constant and the row span of the four state gradients. The two remaining raw harmonics and the pure \(H\) harmonics enter the undifferentiated control. Input level-six SHA-256 is `c691f0f38bc46a244079fc8483cea46d8eb4d46d28d18ae3a6bc8f06d8993cdc`. [Regeneration](level6_regeneration.txt), [sampler](proj6_modular.py), [C arithmetic](proj6_search.c), [dual-number check](proj6_point.py)

Direct rerun from the repository root uses `swarm/sw run X78 swarm/X78/proj6_audit.py`. To repeat the seeded state draws at this fixed integer profile, run `proj6_modular.py 13 --trials 120000 --count 2` and `proj6_modular.py 17 --trials 280000 --count 2` in the lane runner. For the two \(\Psi=0\) samples use `13 --extra 1 --trials 1200000 --count 1` and `17 --extra 1 --trials 4500000 --count 1`. No search over the full finite chart was required. [Replay inputs](proj6_audit.py), [first cut at 13](proj6_cut13.txt), [first cut at 17](proj6_cut17.txt)
