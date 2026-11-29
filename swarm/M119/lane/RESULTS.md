# Finite-stage axis obstruction

**Proved for generic parameters.** There is a polynomial $P\in\mathbb Z[h,g,s]$ with $P(1,1,1)\ne0$ such that
$$
P(h,g,s)\ne0\quad\Longrightarrow\quad J_{10}(h,g,s)=\varnothing.
$$
Here $P$ can include the factors $hgs$. Thus the obstruction holds on a dense open set and for every algebraically independent real parameter triple. Whether every remaining real triple with $gs\ne0$ has an obstruction at some finite stage is unresolved in this work.

The exceptional set can be taken to be the zero set of a nonzero polynomial of degree at most 39,259. The generic proof combines two facts about one coefficient matrix. A nonvanishing $1402\times1402$ minor at $(1,1,1)$ gives a lower rank bound over $\mathbb Q(h,g,s)$. Separately, 59 linear functionals in its 1461 columns annihilate the rows and the constant polynomial $1$. The upper bound $1461-59=1402$ still holds after adjoining $1$ as a row. Thus $1$ was already a polynomial combination of the jet equations. Multiplying the numerator of this minor by the factors needed to clear the elimination denominators gives a suitable $P$. [Proof, coordinates at infinity and exact checks](AX_GENERIC_DUALS.md)

**How early the obstruction can occur.** Every admissible triple has a stage-8 jet. Throughout a Euclidean neighborhood of $(1,1,1)$ the first empty stage is exactly 10. [Construction and exact certificate](AX_COMPUTATION.md) A separate calculation on the exceptional plane $h=0$ proves $J_{10}(0,1,1)=\varnothing$ with the original hypotheses. [Zero-$h$ fiber proof](ZERO_H_SAMPLE.md)

**Geometry.** The determinant equations express commutation and preservation of volume. On the excluded plane $s=0$, an elementary harmonic potential with a Euclidean Killing symmetry realizes every $(h,g,0)$ at all finite stages. There are additional obstructions for homogeneous potentials and when axis alignment persists along a surface. [Geometric reduction and exact $s=0$ family](GEOMETRY.md) · [Homogeneous potentials](HOMOGENEOUS.md) · [Axis-aligned surfaces](AXIS_SHEET.md)

## Progress log

### 12:33–12:46 UTC

Read the statement and examined the differential equations in Cartesian, magnetic-flow and invariant coordinates. The following statements hold for the normalization in STATEMENT.md.

1. Put $C=[u,B]$ and $v=\operatorname{div}u$. The identities $C\chi=CF=0$, $CG=T/W$ and $v=-D/W^2$ make the determinant conditions equivalent, to the stated order, to vanishing of $C,v$. Also $Bv=-\operatorname{div} C$. This reduces the divergence equations to Cauchy data on $y=0$.
2. Every allowed parameter triple has a stage-6 jet. The degree-5 and degree-6 harmonic corrections can freely set the required leading coefficients of $C_z$ and $v|_{y=0}$.
3. An exact characteristic-zero calculation excludes stage 10 at $(1,1,1)$.
4. In the exact formal system, $(t,f,j)=(\chi,F,G)$ gives $u=\partial_t$ and $B=f\partial_t+j\partial_f+H(f,j)\partial_j$. The volume density is $1/W(f,j)$. The identity $\partial_f(j/W)+\partial_j(H/W)=0$ makes the transverse vector field Hamiltonian. Its critical point at the origin may be elliptic, hyperbolic or degenerate.

### 13:03 UTC, 30-minute checkpoint

* A triangular calculation proves $J_8(h,g,s)\ne\varnothing$ for every real $gs\ne0$. At $(1,1,1)$ a rational contraction bound gives a real stage-9 jet. A verified integer linear combination of the stage-10 equations gives a nonzero constant. Hence stage 10 is sharp at that triple. See [the computation and reproduction commands](AX_COMPUTATION.md).
* Stage 10 excludes all but finitely many $g$ on the parameter line $(1,g,1)$. A degree-18 polynomial coefficient matrix has rank at least 1,402. A certificate for 59 independent polynomial kernel vectors of its high-weight block forces its row span to contain $1$. The verification uses exact integer evaluations and interpolation. See [the parameter-line proof](PARAMETER_LINE.md).
* Curvature on the unit sphere excludes homogeneous potentials of every degree. An independent finite-stage calculation also excludes certain potentials with rotational and scaling symmetries. See [the restricted geometry argument](HOMOGENEOUS.md).
* The universal quantifier is unresolved. In the three-parameter calculation, modular ranks at two triples agree. This supplies evidence for a common rank bound, but the parameter-line kernel certificate only verifies that bound for $h=s=1$. Work continues on an exact proof at general parameters and on the degenerate case where $u$ and $B$ are parallel on a surface.

### 13:38 UTC, second checkpoint

* With the additional line condition that the Taylor coefficients of \(H(x,0,0)\) vanish, stage 9 is impossible on a nonempty Zariski-open subset of the \((h_0,g_0)\)-plane. It is also impossible on the entire line \(h_0=0,\ g_0\ne0\). In this subfamily \(s_0=h_0-g_0/4\). The zero-\(h_0\) proof uses four exact polynomial determinants and six unit-ideal checks. [Proof and verification instructions](AXIS_SHEET.md)
* The homogeneous computation now includes potentials that scale under a screw motion or a dilation combined with rotation about the symmetry line. In the rotating dilation case the only surviving algebraic parameter values satisfy \(4\omega^2+1=0\), which excludes every real value. [Exact stage-7 check](check_homogeneous.sing)

Additional notes recorded at 13:39 UTC

* The parameter-line kernel certificate has been regenerated. All 59 vector identities hold over the integers at 21 interpolation points. The rank proof and verifier are in [PARAMETER_LINE.md](PARAMETER_LINE.md).
* Under the additional assumption of a surface of axis-type points, the stage-9 equations give a generic obstruction on the corresponding parameter plane. They also exclude the entire subfamily with $h=0$ and $g\ne0$. Both checks use exact arithmetic. See [AXIS_SHEET.md](AXIS_SHEET.md).
* For the unrestricted three-parameter problem, an examination of the equations at infinity produced candidate functionals for a generic rank proof. At one finite-field fiber these span all 59 directions required by the rank argument. The exact generic verification, and the treatment of exceptional real parameters, remain unfinished.
* Generated all unreduced coefficient equations through stage 10 in about 1 MB. This gives another way to compute the generic residuals by eliminating the triangular pivots after forming the Taylor coefficients.


### 13:44–13:51 UTC

* Paired adjacent-stage equations gave the ten full residuals as Laurent polynomials in $h,g,s$. The determinants of the paired systems remove the apparent singularity at $2h+s=0$ when $hgs\ne0$.
* Four curves, two additional points, and two finite local rings at infinity supplied the generic rank bound. The relevant local dimensions over the rational function field are 3 and 35. An exact modular independence check then lifts to characteristic zero.
* The characteristic-zero certificate on the parameter line remains available as a second check. It uses polynomial interpolation in $g$ and gives its own proof that only finitely many fibers on that line can be exceptional.


### 14:02 UTC, final checkpoint

The generator was rerun from the raw Cartesian recurrences. All ten full residuals agreed at $(1,1,1)$ with the independent sample elimination. The rational-function local lengths, the modular independence ranks, and the integer row-span certificate all reproduced.

Two additional direct certificates give $J_{10}(1,1,-2)=J_{10}(1,1,3/4)=\varnothing$. Their nonzero minors also prove generic emptiness on the planes $s=-2h$ and $s=h-g/4$. A separate exact fiber calculation excludes $(0,1,1)$ without dividing by $h$. [The zero-$h$ proof](ZERO_H_SAMPLE.md)

The remaining gap is uniform control of the real exceptional fibers. The augmented-matrix upper rank bound specializes wherever $hgs\ne0$, but no lower rank bound valid at every such triple has been established. The single zero-$h$ example likewise does not cover that plane.
