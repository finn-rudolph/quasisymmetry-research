# What the finite-field fibres imply for the invariant locus

The current global upper bound for the guarded invariant locus is three at each fixed complex lower profile and nonzero $w_0$, from [X75](../X75/orbit_closure.md). The finite-field counts show that $\Psi$ cuts $V(G)$ on the tested position fibres. A three-dimensional invariant component could escape those fibres at infinity. [Four-velocity test](fibre_four.md)

## A sufficient elimination certificate

Over characteristic zero, write $q=cd$. If an invariant orbit closure $S$ has dimension at least two, then $t$ is nonconstant and the image in $(t,c,d)$ has dimension at least two by X75. At least one of $(t,c)$ and $(t,q)$ is algebraically independent on $S$. Indeed, if $c$ and $q$ were both algebraic over $\mathbb C(t)$, then so would $d=q/c$. Consequently it suffices to exhibit a nonzero polynomial in each of these two pairs that vanishes on every candidate. Two unit certificates for necessary invariant equations on the guarded chart over $\mathbb C(t,c)$ and over $\mathbb C(t,q)$ with $d=q/c$ would give such polynomials by clearing denominators. The same elimination criterion tests dominance of these projections in finite characteristic.

X64 obtained the unit ideal over $\overline{\mathbb F}_{65537}$ on the single fibre $t=65233,q=13282,\delta=19325$ through $D^8\Xi_4$. Its censuses at 13 and 17 describe rational points. An affine dominant projection can miss an entire selected fibre, as the graph $(t-t_0)x=1$ illustrates. The cluster computations on the stellarator-symmetric section concern that section. The two function-field unit tests for the general chart remain open. [X64 results](../X64/lane/result.md), [X64 referee](../X64/REVIEW.md), [symmetric elimination](../M136/result.md)

## The missing velocity roots

At 65537, fixed lower tuple $(7,11,13,17,19,23,29)$ and positions $(2,3,5)$, the four unguarded equations $G$ have affine length 1226. Every point lies in the four-dimensional velocity torus. Adding $\Psi$ gives the unit ideal even before applying the cubic recovery guard. The Bernstein mixed volume of the four velocity supports is 1797. Changing to $(a,u,u+v,Du)$ and subtracting the first mixed row from the second reduces the Newton-polytope upper bound to 1486, still 260 above the observed length. Both counts use the supports of the specified sampled equations. The remaining gap prevents an equality-of-degree argument for the generic position fibre.

The volume check proposes hull vertices using Qhull, then verifies them independently. Every four-dimensional supporting facet is recovered by enumerating affinely independent quadruples of proposed vertices. All original points satisfy these exact facet inequalities. Pulling triangulations give the normalized volumes by integer determinants, and polarization gives the mixed volume. A separate Singular computation checks the two affine ideals and the intersection with the coordinate hyperplanes. [Program](invariant_bernstein.py), [transcript](invariant_bernstein.txt)

There are explicit common zeros at infinity even for $G,\Psi$. Taking minimum weight with velocity weights $(-1,-2,-2,-4)$, the five initials have common factor
\[
  (u(u+v)-e)(e+v(u+v)).
\]
Both factors have zeros in the torus. Thus the direct toric resultant of these five sampled rows vanishes. [Exact initial-factor program](invariant_initial.py), [velocity transcript](invariant_initial_velocity.txt)

## An all-orders surviving direction for every lower profile

Normalize $\delta=1$. Give $(a,u,v,e,t,c,d)$ the weights $(0,-29,-113,-149,7,29,113)$ and the seven lower constants weight zero. Work in the Laurent chart and use minimum weights. Define
\[
 P=tcde+\frac{cu+dv+(\omega_F-4)a^2+2h_F\omega_Ga+h_{FF}-5h_F}{16}.
\]
For every complex lower profile and every $n\ge0$,
\[
 \operatorname{in}(D^n\Xi_4)=\frac vd\left(\frac1{8td}\right)^n P .
\]
In particular the whole tower of individual prolonged initials has the same torus residue hypersurface at this position valuation.

To verify the formula, substitute $K=1$, $\bar K=1/t$, $g=a$, $\bar g=a/t+1$, $Q=tc$, $\bar Q=d/t$ and $J=cde/i$ into X64's four exact outputs. The script expands $\bar g$ before collecting Laurent coefficients over the rationals, leaving all lower constants symbolic. The minimum relative weight of the field is $-120$. Its associated derivation $D_0$ acts only on $u,e$, with
\[
 D_0u=\frac P{tcd},\qquad D_0e=\frac{P}{16cd^2t^2},\qquad
 D_0P=\frac P{8td},\qquad \operatorname{in}(\Xi_4)=\frac vd P .
\]
Whenever $D_0\operatorname{in}(f)$ is nonzero, it is $\operatorname{in}(Df)$ by the product rule for filtered Laurent polynomials and their fractions. The factors $v/d$ and $1/(8td)$ are killed by $D_0$. Induction proves the displayed identity, and the terms $tcde,cu/16,dv/16$ survive every specialization. This proves a statement about the initials of the individual generators. Initials of polynomial combinations can impose further equations. [Symbolic extraction](invariant_xi_exact.py), [exact transcript](invariant_xi_exact.txt)

## The five first-derivative rows at the sampled profile

Use the seven-variable input at $p=65521$, lower tuple $(230,528,501,938,662,765,346)$ and $\delta=1$. A component dominating the positions must admit an extension of a valuation of the position function field. For position weights $(7,29,113)$, consider the velocity weights $(0,-29,-113,-149)$ on $(a,u,v,e)$. In the fully symbolic seven-variable Laurent ring, the five initials of $G,\Psi$ and those of their first cleared derivatives all have the factor
\[
  F=a^2+1791a+791uc+791vd+12656etcd+32166.
\]
The program imports X64's derivation, changes from $j$ to $e=ij$, and verifies the first $D\Xi_4$ row up to a torus unit. For each recovered value $N/H$ in $\{\Xi_4,M_{FFF},M_{FFG},M_{FGG},M_{GGG},L\}$, the minimum numerator weight is strictly below the minimum denominator weight. A finite constant therefore requires $\operatorname{in}(N)=0$. All six of those initials also contain $F$. For independent nonzero position residues, the displayed equation solves linearly for $e$ and leaves a three-dimensional family of nonzero velocity residues on a dense open set. Lifting any of these residue values to a solution remains open. [Position-dependent rows](fibre_laurent.md), [symbolic initial coefficients](invariant_initial_position.txt)

In fact $F$ survives the initial of every iterated derivative of each of the five cleared rows at this sampled profile. It is a field-unit multiple of the reduction of $P$. Over the position, $a$, and $v$ function field the change from $(u,e)$ to $(W,F)$ is invertible, with
\[
 \lambda=\frac1{8td},\qquad W=u-\frac{D_0u/F}{\lambda}\,F.
\]
Indeed $D_0u/F$ belongs to the coefficient field, $\partial F/\partial e=12656tcd$ is a unit, $D_0W=0$, and $D_0F=\lambda F$. Each of the five leading polynomials is a sum $\sum_{j\ge1}b_j(W)F^j$ with every $j<65521$, by its checked total degree in $(u,e)$. Its $n$th leading derivative is $\lambda^n\sum_{j\ge1}j^n b_j(W)F^j$, which is nonzero and divisible by $F$ for every $n$. The diagnostic multiplies $D$ by $t^2c^2d^2$ for the polynomial-field check. This monomial is fixed by $D_0$ and gives the same divisibility conclusion. The calculation concerns these five cleared rows at the indicated modular profile. It leaves the other level-six rows and a lift of the residue hypersurface open.

After regenerating the two inputs as in the linked fibre notes, run these commands from the repository root.

~~~sh
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/invariant_bernstein.py swarm/X78/scratch/fibre_65537_GP_w1.in
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/invariant_initial.py swarm/X78/scratch/fibre_65537_GP_w1.in
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/invariant_initial.py swarm/X78/scratch/fibre_65521_s781337_tcd_GP_w4.in
flock -w 600 swarm/X78/scratch/cpu.lock swarm/sw run X78 swarm/X78/invariant_xi_exact.py
~~~
