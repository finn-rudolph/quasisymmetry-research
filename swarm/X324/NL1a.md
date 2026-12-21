# NL1a · Statement interface for the three tests of 19

**Ready for X325.** The constants, signs and indices below use the frozen
[rows](../../lean-pressure/QS/Defs/PressureRows.lean) and [D1–D2 as supplied](../M329/x325/lean-pressure/QS/Defs/PressureConic.lean).
The three actual right sides are [ConicFifthValues.lean](ConicFifthValues.lean).
No hypothesis about the method of evaluating them belongs in any statement.

## 1. D3 and the three numbers

Write $D=d/dl$, $K=k^2$, $w=Dk$, $b=kw/ω$, $η=-b$, $ξ=K-A$, $Z=ξ+iη$.
Here $ω$ is signed, $n=aω$, $A>1$, $ω≠0$. The metric entry $b$ is distinct from
the strength entries $B_{ij}=d.\mathrm{profiles}.b\ i\ j$ and the sine amplitudes.
On a type 1 or 2 conic $b^2=2AK-K^2-1$, $DK=2ωb$, $Db=2ω(A-K)$.

Use [23's Expansion](../../lean-pressure/QS/Proofs/QuarticRigidityCoefficients.lean)
verbatim in meaning. A representation of a real function $G$ on an interval $S$ is a
pair of real polynomials $p,q$ with
$$ K(l)^{10}G(l)=p(K(l))+η(l)q(K(l))\quad(l∈S). $$
Use a structure with fields `p q : Polynomial ℝ` and `holds`. The polynomial pair is
part of the input unless explicitly existentially quantified. No bound at the high end.
The shift 10 covers the three rows even before pivots. The [exact ranges](emit_values.txt)
of $Q_5,C_{52},C_{53}$ are respectively $[-8,4],[-6,4],[-5,4]$ at type 1 and
$[-10,4],[-8,4],[-7,4]$ at type 2. Thus no truncated Laurent-product rule is intended.

| Reduced monomial | X313 REVIEW slot | X313 draft slot | Expansion |
|---|---|---|---|
| $K^j$ | $[j,0]$ | $[2j,0]$ | $p.\mathrm{coeff}(10+j)$ |
| $K^j b$ | $[j,1]$ | $ω[2j+1,1]$ | $-q.\mathrm{coeff}(10+j)$ |

Read each row as an equality of coefficients. In general the draft $[s,e]$ equals
the REVIEW $[(s-e)/2,e]$ divided by $ω^e$, for $s-e$ even. The opposite parity is
zero here. Use zero for $j<-10$, with no natural-number subtraction at those indices.

Let $P,R,S'$ represent $Q\ d\ 5,C\ d\ 5\ 2,C\ d\ 5\ 3$, in that order.
Write $P.p_i$ for `P.p.coeff i` and likewise for $q$. Define
$$
\begin{aligned}
 H(P)&=P.p_8,\\
 L(A,ω,P,R,S')&=P.p_{10}-2ωR.p_{10}+\tfrac43 Aω R.p_{11}
     +4Aω S'.q_{10}+\tfrac83(3A^2+1)ω R.p_{12},\\
 B(A,R)&=R.p_{12}-(5A^2+1)R.p_{14}.
\end{aligned}
$$
In particular the sign on $q_{10}$ is **positive**. The REVIEW term is
$-4Aω[C_{53}]_{0,1}$ in the $b$ basis. There is no factor 6 in these definitions.

**Uniqueness lemma.** On a nonempty preconnected $S$ with `d.RegularOn S` and
`d.HasConicOn S a A ω l₀`, any two representations of the same $G$ have equal $p$
and equal $q$. Apply [orbit](../../lean-pressure/QS/Proofs/QuarticRigidityPhases.lean),
`infinite_sq` and `Orbit.independent` to the differences. To supply `MovesOn`, if $k$
were constant then $ξ$ would have derivative zero on the open set, so $η=0$ by spin,
then $ξ=0$ by spin again, contradicting $ξ^2+η^2=A^2-1>0$. Independence follows
by squaring, extending over the infinite $K$ image and evaluating at negative reals
where $2AK-K^2-1<0$. No monotonicity or choice of sheet is required. In particular
a representation of the zero function has both polynomials zero. Put the structure
and tests in a fresh Defs module. The proof can use the existing lemmas or their Lib
successors. Avoid importing Proofs from Defs and avoid redeclaring `QS.Quartic.Expansion`
under that same name while 23 is still present.

## 2. D4 and 19π

Use the following quantifier block throughout. $S$ is **nonempty and preconnected**,
`d.RegularOn S` (includes openness, positivity, smoothness and oscillator laws).
Take real $a,A,ω,l₀,U,V$ with
`d.HasConicOn S a A ω l₀` and `d.HasLowerWaveOn S a A ω U V`.
Equivalently use D1 **and** $a=1∨a=2$. This says
$$
 K=A+\sqrt{A^2-1}\cos(2ω(l-l₀)),\qquad σ=Dk/(kω),\qquad
 τ=I_2+(1-a)Aω-ω/K.
$$
Only $(2,2)$ at $a=1$ or $(3,1)$ at $a=2$ may be present through degree three,
equal to $(U+iV)Z$. Allow $U=V=0$. No test for $a=4/3$.

**D4, `Pressure.Pi d J`.** For every $S⊆J$ and every choice in this block,
for **all** triples $P,R,S'$ of D3 representations of the three **actual** rows on $S$,
require
$$
 (a=1\Rightarrow H(P)=0\ \land\ L(A,ω,P,R,S')=0)
 \quad\land\quad(a=2\Rightarrow B(A,R)=0).
$$
No existence conjunct in Π. It needs no P5, compatibility or quartic-phase hypothesis.
Including `RegularOn S` in the block makes the implication from P6 literal, and
is redundant for every consumer with regular ambient data. Equivalently, on regular
ambient data one can specify open $S$ in its place. Testing all connected open
subintervals suffices even if a caller first has a disconnected open set, by restriction
to a nonempty open interval. An empty set must never be tested.

**19π, `ConicFifthSlots`.** For every $d$ and the block above assume also
`d.CompatibleOn S` and **P5 on $S$**. There **exist** three representations as above
satisfying
$$
\begin{aligned}
 a=1&\Rightarrow H(P)=H_*(r,A,ω,U,V)\ \land\ L(A,ω,P,R,S')=L_*(r,A,ω,U,V),\\
 a=2&\Rightarrow B(A,R)=B_*(r,A,ω,U,V),
\end{aligned}
$$
where $r=d.\mathrm{profiles}$. Both implications hold for the same triple. This is
a claim about representations of the original functions, including both quartics.
There is no P6, Π, pivot, pole cancellation, shear specialization, $I_2≠0$, active-wave,
arclength-origin or physical-realizability hypothesis.

* **Decision on P5.** Include it at the published interface as in the plan. T2/T3
  have it, and this permits the less expensive pivot-substituted fallback. The stronger
  identification before P5 holds in the exact computation here, and is the proposed
  internal lemma for route (b). The three right sides use **unsubstituted** constants
  in either case. The cost estimates for fallback are for one particular branch only.
* Use the full `CompatibleOn` as requested, including $B_{03}=0$, $g>0$ and the
  selection rule in [PressureProfiles](../../lean-pressure/QS/Defs/PressureProfiles.lean).
  $B_{03}=0$ matters already to the raw identity. Keep both quartic oscillators
  subject only to that rule and regularity. Their representations are conclusions
  from connectedness, not extra input. For $m=2,4$ the pair is $(a_m^*+i b_m^*)Z^{am/2}$
  on $S$, by `Spin.phases` and `Spin.double` at exponents 1, 2 or 4.
  A disconnected domain need not admit common quartic constants.
* No sign or nonzero condition on pressure. Neither $B_{ij}$ for $i+j=5$, $I_6$,
  $j_4$, pp4 nor quartic constants occur on the right. The individual rows can
  still depend on these inputs. The fifth strength is in the constant-in-$K,b$
  longitudinal forcing, whose weights vanish. The $I_6,j_4$ and quartic contributions
  cancel under the indicated tests, and pp4 is too high in degree. Do not remove
  any earlier wave before the next solve.

## 3. Fixed data for the statement

**Placement decision for X325 / orchestrator.** I recommend a small generated
`QS/Defs/ConicFifthValues.lean` containing exactly the supplied
[standalone module](ConicFifthValues.lean), registered as a definition of constants.
This is a new use of Defs for explicit statement data. It imports only Defs and
Mathlib. All large checks, pivots, contractions, tables and certificates still belong
in `QS/Data`. This keeps the statement closed without a Data or Lib import and
without arbitrary polynomial parameters. If a separate generated Defs file is
disallowed, the same three literal lists can be the generated bodies in the Defs
module defining the tests, with the same registration requirement. Merely quantifying
over three unspecified polynomials would lose the conclusion needed by T2/T3.

The exact functions are `QS.Pressure.FifthValues.H`, `.L`, `.B` applied to
`d.profiles A ω U V`. Their definition is a sum of integer coefficients times monomials,
divided by $270,540,60$ respectively. Each code has base-256 digits giving the
exponents of the following real inputs in order starting at index zero:
$$ A,A^{-1},ω,ω^{-1},I_2,V,U,I_4,\mathrm{pp},\mathrm{pp2},j_2,
 B_{20},B_{11},B_{02},B_{30},B_{21},B_{12},B_{40},B_{31},B_{22},B_{13},B_{04}.$$
Later indices are zero. The first six match the points of M279. `value` unfolds
to `QS.Cert.eval` at ℝ. Do not evaluate a giant `Finset.range code` by reduction.
Use the Cert lemmas. H has 388 terms, L 496 and B 90. The exact variable subsets,
scales and SHA256 are in [emit_values.txt](emit_values.txt).

## 4. Consumers

* `P6 d J → P5 d J ∧ Pi d J`. Restrict the three zero rows, use D3 uniqueness against
  the zero polynomials, and substitute. No 19π needed. With openness alone in D4 add
  `d.RegularOn J` here and restrict it too.
* **23F, `FullSpeedTest`.** For the same $d,S,A,ω,l₀,U,V$ and hypotheses as 19π
  with $a=1$, **every** representation triple satisfies $H(P)≠0∨L(A,ω,P,R,S')≠0$.
* **23H, `HalfSpeedTest`.** Same, with $a=2$, **every** triple satisfies $B(A,R)≠0$.
  For both statements keep the universal representation quantifier. T2/T3 take
  19π as a proof argument and use uniqueness against the supplied triple. When
  applying these exclusions with Π, **also call 19π for existence** at the same
  $d,S,a,A,ω,l₀,U,V$. Two universal assertions alone allow an empty type. Alternatively
  bundle a `Nonempty` triple with each universal conclusion to hide that extra call
  in T2/T3. It follows directly from 19π.
* **29′, `PressureP5Rigidity`.** Precisely
  `∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J → d.CompatibleOn J → (Pressure.P5 d J ∧ Pressure.Pi d J) → d.ConstantOn J`.
  Do not assume a conic on all of $J$. Compatibility restricts by preserving the
  same branch, integers and absent modes. P5 restricts pointwise with the same $d$.
  Use the conic block on any returned subarc, including the zero lower wave from 22.
  Witnesses are [29's two controls](../../lean-pressure/statements/PressureP6Rigidity.md#witnesses).
  Its second control also tests the 19π and 23F hypotheses. For type 2 use
  [26's second control](../../lean-pressure/statements/CubicFirstExclusion.md#witnesses).
  In both cases the nonzero pair has constant quotient by $Z$, from the oscillator laws.

### Arithmetic handoff without changing 19's shapes

[chain_check.py](chain_check.py) derives all 16 linear solves per type (counting
$U$) from the original rows. [chain_check.txt](chain_check.txt) gives the ordered
slot choices and slopes, all rational multiples of units in $A,ω$. Here slots
are in **$K,b$**, so an odd coefficient is the negative of its $q$ entry.
The letters b,c,e on strength names stand for degrees 2,3,4. The following
equalities are in the Laurent ring before choosing the branch of $V$.
Write $I=I_2$. `rawF` etc. denote evaluations at M279's `pt1 A ω I V`.

**Type 1.** After the first ten pivots, $U=0$ and $j_2+V=ω(1-2AI^2)/4$.
Compatibility gives $j_2 V=0$ (if the mode is absent then $|Z|^2=A^2-1>0$
forces $U=V=0$). Thus $V=0$ or $4V=ω(1-2AI^2)$ including coincidence.
In the first-column frame let $F$ be $[u^3 K^{-1}b]$ of the degree-three
vertical component $(L-bN)/k$ of the orthonormal shape. Already
$$
 Q_4[-2]=-12ω^2I^2F/5,\qquad Q_4[-1]=3ω^2(5-2AI^2)F/5,
 \qquad 3ω^2F=Q_4[-1]-(A/2)Q_4[-2].
$$
So P5 gives $F=0$ **without dividing by $I$**. With the original sixth-degree
data still unrestricted, finish the other six lower pivots. Put $D=C_{42}[0]$.
For the original rows and $H_*,L_*$ at these solved values the actual Lean
polynomials satisfy
$$
 \mathrm{rawF}=6F,\qquad
 (\mathrm{rawD},\mathrm{Hreg},\mathrm{L83})
 \equiv (30D,9H_*,360L_*)\pmod F.
$$
The three quotient lengths are 5, 7 and 18 terms. This is the same residue
as in M279's REVIEW, which uses the alternative 23 tests
$30AωF=\mathrm{testQ4b}-2A\mathrm{testQ4a}$ on the particular branch.
The check here uses only the actual Q₄ slots above. It needs no old 23 tests.
Use [FullPole.regular_tests_excluded](../M330/m279/lean-pressure/QS/Proofs/ProjectedFullPole.lean)
with $A>1,ω≠0$, the disjunction and these four zeros. **Keep the fourth pole**:
$\mathrm{L83}$ is the required input. Only after $H=0$ can the chain use the
82-term regular L. M279's chain obtains $I≠0$ internally.

**Type 2.** Put $q=Q_4[-1]$, $c=C_{42}[0]$ after the pivots. Here $U=0$,
$j_2$ is independent of $V$, $q=q|_{V=0}-8ωV/5$, $c=c|_{V=0}-16AV/15$,
and compatibility again gives $j_2V=0$. Thus P5 forces
$Q=Q_3[0],M=3ωc-2Aq,P=j_2 q|_{V=0}$ all to vanish. Exactly
$$
 (\mathrm{rawQ},\mathrm{rawM},\mathrm{rawP},\mathrm{Breg})=(Q,10M,5P,1440B_*).
$$
Here $B_*=-2ω^3(A((I-Aω)^2+13ω^2)-10(I-Aω)ω-2)/3$.
Apply [HalfChain.half_B_excluded](../M330/m279/lean-pressure/QS/Proofs/ProjectedHalfChain.lean)
in argument order $A,ω,I,V$, guards, then B, Q, M, P. No division by a wave
amplitude or a pressure coefficient.

### Replay and scope

From the repository root, each command separately:

~~~sh
swarm/sw run X324 -u swarm/X324/emit_values.py
swarm/sw lean-pressure X324 lake env lean ../swarm/X324/ConicFifthValues.lean
swarm/sw run X324 -u swarm/X324/chain_check.py
~~~

The [generator](emit_values.py) uses the [brief's orthonormal recursion](brief/lean_rows.py)
with all upper inputs restored and $B_{03}=0$. It unpacks its output and compares
every coefficient. The second command [elaborated locally](lean_values.txt).
The third reads the generated lists and the corresponding Lean literals from
[M279](../M330/m279/lean-pressure/QS/Data), solves the lower pivots and checks the
displayed exact identities including multiplication back by $F$. Evidence **exact,
internally checked** over ℚ. Elaboration checks definitions, not the proof of 19π.
For independent background see [X313's review](../X313/REVIEW.md#independent-check-of-19π-and-the-integer-inputs).
