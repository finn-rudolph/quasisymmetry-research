# X88 result

**(D3) holds.** At every fixed complex lower profile and \(w_0\ne0\), an irreducible invariant \(S\) with constant \(\Phi\), varying \(t\), and \(tcd\ne0\) has \(\dim S\le3\). A dominant threefold has degree at most **23** over \(\mathbb C(t,c,d)\), or **21** when \(\omega_F=4\). The velocity field and its boundary directions used by X78 are also certified. Evidence is exact characteristic-zero computation with a complete written proof, derived from the raw Bishop equations by an engine independent of X75. The X88 proof is ready for referee grading. [Proof](proof.md)

## Evidence by statement

| Statement | Evidence and engine |
|---|---|
| (I) \(\dim S\le2\dim B\) | Exact. Level two identifies the three velocities with tangent vectors of \(B\) by an invertible affine map. The coefficient of \(\eta^2\) in the fixed \(\Xi_4\) equation is the torus unit \(-16t^2cd\). [Proof, sections 1 and 5](proof.md) · [Symbolic check](crosscheck.txt) |
| (III) A position surface carries no fourfold with varying \(t\) | Two proofs. Projecting the velocity boundary excludes the required tangent line at infinity. The level-four proof independently checks the spin coefficient, the \(Dt=0\) ray, and both final cylinder coefficients at arbitrary profiles. Its last obstruction is \(-392c=0\). [Projective argument](proof.md) · [Hand derivation](surface.md) · [Raw-row calculation](surface.py) · [Transcript](surface.txt) |
| (IV) Finite generic position fibre | Exact over \(\mathbb Q(i)\) via a rational change of the square-root variable. The 24 homogenized generators specialize at \(T^{-1}=0\) to a scheme with Hilbert polynomial \(4n+72\). Two boundary conics already contribute the full coefficient 4. The proof gives the nominal velocity degrees and state powers at every profile and compares graded ranks before taking eventual polynomials. [Proof, sections 2–4](proof.md) · [Generator](top.py) · [Basis and Hilbert series](top.txt) |
| (V) Degree bounds 23 and 21 | Exact. On \(h=0\) the polynomial is \(4n+26\) over \(\mathbb Q(G)\) and \(4n+30\) at \(G=0\), where \(G=(\omega_F-4)/(16tcd)\). The covered affine length is twice the original length. [Boundary generator](boundary.py) · [Bases and Hilbert series](boundary.txt) |
| (VI) Velocity-leading field and boundary | Exact. Solving raw \(\mathcal C_3,W_{11}\) recovers the principal field. The two conics at \(a=0\) are invariant and generically reduced for all \(G\). In \(a=1\) eight equations generate \(3(u+v)-4G,\ 2\eta-(u-v),\ uv\) over the polynomial parameter ring. The isolated covered scheme has length four, including the collision at \(G=0\). [Formulas and proof, section 3](proof.md) · [Field engine](raw.py) · [Field audit](raw.txt) · [Boundary and tangency checks](boundary.txt) |

X88 uses \(r_j=Q^{(j)}/Q,\ s_j=\bar Q^{(j)}/\bar Q\). The pivots for the second-jet mean and \(D\eta\) are \(16cd/t\) and \(32cd\). The state and velocity filtrations are taken after this solve, with the profiles symbolic. Singular computes exact standard bases. A separate integer recursion counts their standard monomials and reproduces every Hilbert numerator. [Raw engine](raw.py) · [Hilbert count](hilbert.py)

As an additional check, the full \(Q_2,\bar Q_2,i\operatorname{Im}(\bar QQ_3),\Xi_4\), their state-leading parts, and all seven state-leading raw rows agree coefficientwise with X64/X73 before any position specialization. Only this comparison script reads the historical flow and its state selection. [Comparison](crosscheck.py) · [Transcript](crosscheck.txt)

## Structure and limits

The dimension bound has two geometric reasons. Over a position surface the tangent plane of a fourfold would produce infinitely many directions with \(a\ne0\) at infinity, where the equations allow at most two projected directions. Over the full position torus any affine curve would increase the projective degree above four. Both are exact consequences of the boundary computation. They apply at \(h_F=0\) as well.

The special state model has \(h^{10}=0\) and empty affine chart. A finite affine part can move to \(h=0\) under specialization, so the generic conclusions are finiteness and the stated length bounds. Whether the generic affine length is zero remains open. The \(h_F\ne0\) reduction of (T) uses additional results of X78, X84 and X86. This lane supplies its specified X75 inputs. [Scope of the transfer](proof.md) · [X78 referee verdicts](../X78/REVIEW.md)

## Reproduction and handoff

Run the following from the repository root. The characteristic-zero top basis took about 20 seconds on the workstation. All five final runs completed successfully on X88's assigned cores. There are no unfinished runs or cluster requests.

~~~sh
swarm/sw run X88 swarm/X88/raw.py
swarm/sw run X88 swarm/X88/top.py
swarm/sw run X88 swarm/X88/boundary.py
swarm/sw run X88 swarm/X88/surface.py
swarm/sw run X88 swarm/X88/crosscheck.py
~~~

The next step is a referee read of the two proofs and a rerun of the five certificates, estimated at 45–60 minutes on the workstation. A separate possible project is to test whether the excess length at the isolated boundary directions lifts to the generic affine chart. A first test would expand the equations locally in \(h\) at those directions, with an estimated 1–2 hours for an exploratory workstation calculation. This question was left for a separate lane.
