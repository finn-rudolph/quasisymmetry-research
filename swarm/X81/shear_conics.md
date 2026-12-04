# The two high-weight invariant coefficients form a conic intersection

This characteristic-zero reduction applies at every ellipticity and strength of the strict invariant shear sector. Its four lower inputs b1,V0,b2,S1 and positive ell,g are still independent, with V0 nonzero. In the physical-flux recurrence of hodograph.md put x=V1,y=c=C2/g. The first two nontrivial polynomials, at flux degrees nine and ten, have the form

    F=Axy+B x²+C x+D y+E,
    G=p y²+q xy+r x²+s y+t x+u.

The coefficients lie in the lower data. In the normalization of hodo_columns.txt, A=2ell/3, p=2g ell²/9 and B/A=−(7ell+71)/2. Put a=B/A, delta=D/A, eta=C/A−a delta, X=x+delta, Y=y+a x+eta. Then F/A=XY−K with K=delta eta−E/A. Replace XY by K in G/p. The two necessary equations become

    XY=K,        Y²+alpha Y+beta X²+gamma X+sigma=0.

The coefficient beta equals a²−a q/p+r/p. Direct collection in the exact universal rows gives

    ell*g*beta = 176 b1 + 2552 ell² g − 6665 ell g − 1861 g − 192 ell − 430.

Consequently beta can always replace b1 as an independent lower coordinate. At beta≠0 the intersection has length four in x,y over each algebraically closed lower fibre, counting multiplicities. Indeed the quadratic leading terms XY and Y²+beta X² have no common projective zero; Bézout gives length four with no roots at infinity. A basis over the localized lower coefficient ring is 1,X,X²,Y. The two equations reduce XY and Y². Multiplication of the second equation by X reduces beta X³ to −gamma X²−sigma X−alpha K−K Y. The four elements span by these reductions and are linearly independent in every fibre by the length count.

At beta=0 and gamma≠0 solve X from the second equation and substitute in XY=K. A monic cubic in Y gives length three. At beta=gamma=0 the roots of the monic quadratic in Y are fixed. Each nonzero Y determines X uniquely. A whole line of X values is possible only when K=sigma=0 as well, in which case Y=0 is such a line for these first two obstructions. Additional flux degrees constrain it. Thus every fibre where the high coefficients could remain continuously free after degrees nine and ten lies in three extra explicitly defined scalar equations on the unique b1 chart beta=0. This statement gives an exact small quotient for subsequent obstruction tests, independent of the outcomes at two finite primes.

Reproduce the coefficient and support calculation with SW_MEM_GB=2 swarm/sw run X81 swarm/X81/shear_conics.py. The chart applies to both free profile functions without fixing higher harmonic data.

**The last line is finite through flux degree twelve.** On that line the direction at infinity is (x,y)=(1,(7ell+71)/2), independently of its affine shift. Evaluate the homogeneous part of highest (x,y)-degree in the m=12,j=3 obstruction there, substituting the exact b1 from beta=0. It has degree three and its coefficient becomes a nonzero rational constant after removing powers of ell,g and ell+1. All three factors are units on the definite physical domain. Therefore the remaining line contributes at most three distinct x values. If the quadratic in Y also has a nonzero root, that root contributes at most one further point. In all cases at most four possible high-input pairs survive once the four lower inputs and the Hessian are specified. shear_boundary.py and shear_boundary.txt verify the coefficient over Q.
