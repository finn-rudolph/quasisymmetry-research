STATUS 07:17 | now: independent tilt from Q,C,M, first build queued | since last: derived a direct Euler mode argument for algebraic components | next: check the row generator and isolate the signed and generic norm cases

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
