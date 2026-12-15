STATUS 07:49 | now: checking the signed and fast reductions | since last: Head and Q,C,M certificates passed, drafted Path wiring and joint elimination | next: fix remaining elaboration errors and derive the C contact

Use the X226 pressure worktree and the wrapper from BRIEF. No mathematical GAP found.
The first Lean invocation is waiting for a pressure slot (build.log in lean-pressure/scratch).

For the algebraic-component case work in the relative algebraic closure A of
R(J,K) with E=D/(p-X), preserving A. If X is free, D of a polynomial of
degree n in X has degree at most n+1 with top coefficient (n-E) applied to
the previous one. Head formalizes this rule. The generator head.py reconstructs
Q,C,M from the X204 inputs. Run from the worktree root with

    PYTHONPATH="$PWD/swarm/X204:$PWD/swarm/X157" swarm/sw run X226 swarm/X226/head.py

Write G=p²+T², B=p ET-T Ep, S=(Ep)²+(ET)², P=(e-2)K/12.
The formal top coefficients give the system Principal in TransverseAlgProject.
For twice the Euler exponent, G has slots 0,1,4 (H,L,P), B has 4,7 (Y,Z)
and S has 1,6,7 (-3L/8,U,V). Separate the exponents 2,14,8 of
G S = (E G)²/4 + B² in that order. This kills L,Z and gives Y²+P²=0,
so S=0. This combines the mode method of X199/tilt and X199/finite
(the latter treats a boundary under the forced norm) with the V top M.
Use the real series only now. Both components are constant, so the
constant coefficient of Q has a unique term in r², impossible.
The Lean files are drafts until checked.

07:49 No mathematical GAP. Lean checked TransverseAlgHead and the generated
TransverseAlgRows against the existing rows. The other files in d7c4492
are drafts awaiting the next Lean slot. The shared slot has taken 12–16 min
per build so far. The worktree index is read-only inside the sandbox.
Use explicit git add and git commit on the named files before sw sync.

The joint-pole branch uses a simplification of X199/joint. With m=-ord p>1,
ord X=-1, j²=-1, T/p near -j, after I²=H and b11=0 set
a=4G/K and u=-j(d-3)K X²/(4p). X199's quadratic in the scaled rotation
becomes test a d u up to a unit. Precision m-1 in order suffices. The linear
coefficient is nonzero by moving a. Thus u cannot vanish in the residue
field. At a tie, the two-coordinate rate of X201 descends E to the residue.
There E a=-2(a+1), a E u=4u(a+d+u). Differentiating test and eliminating a
gives the product of (d+u)², (2d-1)² and a quartic in u with leading term
128u⁴. Each factor gives a short contradiction using E. This avoids the
separate slope table on the forced boundary. See AlgResultant and AlgDominant.
The estimate still required is Joint.Data, including the signed estimate
for C. Use X199/joint with the transverse Q and C. The two main geometric
arguments remain Path.fast_center and Path.fast_grading. Fast.first, second,
pair are the three graded coefficient comparisons of X157/fast. The signed
limit step is reduced via X199/signed at K infinity. No power rule on the
ambient orbit is permitted in this argument.
