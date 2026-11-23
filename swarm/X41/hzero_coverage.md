Last updated 2026-11-22 20:12 by X41 (Codex), moving-family assistant

# Exact coverage of the original h=0 offset-zero system

Evidence: exact rational polynomial identities, with a parameter-torsionfree
descent argument. Independent replay and referee grading are pending. This
closes the coverage step of `hzero_full_container.md`; it does not assert
global necessity of the candidate formulas away from h=0.

## Source and normalization

Start from the unconditional ORIGINAL normalized h=0,g!=0 reduction
`runs/hzero_affine_probe.json.gz`, with S=v_s1,N=v_ni2. Its four background
pivots and37 residual rows use only rational and g-power units. Substitute

    S=(8X+g^3-6g)/g,     N=(-8X-g^3/2+7g)/g,
    X=a2, Y=a3.

`hzero_affine_link.py` performs this substitution exactly. It retains the
substituted numerator, g-denominator power, and rational primitive content
of each row. There are twelve distinct nonzero primitive polynomials,
numbered Q0,...,Q11 in `runs/hzero_affine_link.json`. This numbering refers
to the saved list, not to original row indices.

The following original affine rows supply the four needed equations:

| Primitive | Original affine row | Substituted row |
|---|---|---|
| Q0 | stage9 D[4,0,1] | -48*Q0 |
| Q1 | stage10 D[5,0,1] | 48*Q1 |
| Q7 | stage11 D[4,0,3] | -144*Q7 |
| Q10 | stage11 D[6,0,1] | -48*Q10 |

Several other rows also give Q0. All retained contents here are nonzero
rational constants; the g-denominator powers after simplification are
zero. `runs/hzero_coverage.json` lists every source row, its zero-based
affine-row index, its exact scalar, its primitive polynomial and hashes
of all source files. Thus Q0=Q1=Q7=Q10=0 is a necessary condition for
an original solution with the specified S,N. No background factor has
been divided out in passing to these four equations.

## Necessary F/G equations and background reconstruction

Let F0,G0 be F,G at h=0 from the regular candidate construction. Direct
polynomial identities give

    Q0 = -g^2*F0,
    g^2*Q1 = A*F0 - g^3*G0,

where

    A=-106*g^6+160*g^5*X-240*g^4.

Equivalently,

    g^5*G0 = -A*Q0 - g^4*Q1.

Since g is invertible, every offset-zero original solution satisfies
F0=G0=0. These exact identities are in `runs/hzero_link_reduce.json`
and replayed by `hzero_coverage.py`.

For completeness, the independently obtained a4 and a5 background maps
match the regular maps identically. The cross-multiplied a6 difference
is -g^4*F0/3840. For both a6 and a7, complete polynomial certificates
of the form

    g^2*difference_numerator = A_j*F0+B_j*G0

are retained. Hence all four background maps agree on F0=G0=0 with
only g inverted. The a7 map used here is the actual stage11 affine
pivot, not an arbitrarily chosen stage10 tail value.

## The two genuine stage11 constraints are necessary

Let H1,H2 denote the NEW original-forward h=0 polynomials from
`runs/candidate_forward_reduce.json`, not the old residuals containing
the hidden h^2 factor. In the algebra

    A0=Q[g,g^-1,X,Y]/(F0,G0)

the exact relations are

    [Q7]  = (g^2/1920)*[H1],
    [Q10] = (g^2/1920)*(2*[H1]-[H2]).

The coefficient matrix has determinant -g^4/3686400, a unit of the
base ring. Therefore Q7=Q10=0 implies H1=H2=0 once F0=G0=0.

Here is the full justification, including the graph-degenerate fibres.
Let P0,U0,V0 be the exact nonic and subresultant polynomials at h=0.
For each polynomial

    K7 = Q7-g^2*H1/1920,
    K10 = Q10-g^2*(2H1-H2)/1920,

`hzero_coverage.py` verifies a polynomial identity

    M*U0^3*K(X,-V0/U0) = C*P0.

Both M are nonzero rational multiples of powers of g. Full M,C
coefficients are in `runs/hzero_coverage.json`; the remainder is exactly
zero. The script also recomputes Res_X(P0,U0). It is a nonzero polynomial
in g alone, with31 terms and degree93; it is stored without discarding
any factors.

The resultant identity gives P0=0 in A0, and the exact quadratic
combination gives U0*Y+V0=0. After inverting the nonzero base polynomial
Res_X(P0,U0), U0 is a unit, so the two checked graph identities imply
K7=K10=0 in that localization of A0.

This implication descends to ALL g!=0. The finite-flat theorem in
`parameter_structure.md`, restricted to h=0, says A0 is finite locally
free of rank nine over R=Q[g,g^-1]: its hypotheses
g*(6h+g)*(2h-g)!=0 become -g^3!=0. In particular A0 is torsion-free
as an R-module. Multiplication by any nonzero polynomial in g is
injective, and so the localization just used is injective. Hence
K7=K10=0 already in A0. This proves the displayed quotient identities
at the graph-degenerate fibres as well; it is not a claim based only
on a generic graph chart.

## Coverage consequence and the full h=0 finite container

Every solution of the ORIGINAL normalized h=0 system with the candidate
S,N values necessarily gives

    F0=G0=H1=H2=0,     g!=0.

`guard_hzero.md` proves that this polynomial system is empty, including
all graph-exceptional fibres. Consequently the original offset-zero
system has no solution. This conclusion follows directly from the
necessary polynomial equations above; it does not require identifying
the original kernel vector with a particular regular-map tail choice.

The exact offset-rank calculation in `hzero_full_container.md` states
that every original normalized h=0 solution outside

    W69(g^-2)=0

has those candidate S,N values. Combining the two results proves the
FULL original h=0 parameter containment

    Gamma11 intersect {h=0,g!=0}
      is contained in {(0,g): W69(g^-2)=0}.

W69 is the squarefree product of coprime factors of degrees22 and47
with nonzero constant term, as stored in the structural assistant's
`runs/hzero_rank_refine.json.gz`. Thus there are at most138 possible
nonzero algebraic g values. These values are only a necessary container;
none is asserted to be an actual resonance. Nothing here treats g=0
or classifies the full two-parameter plane.

## Reproduction

Run `hzero_affine_link.py`, `hzero_link_reduce.py`, then
`hzero_coverage.py` through `swarm/sw run X41`. The final checker takes
about0.03 seconds and writes a45KB JSON certificate plus its short log.
The low nr2/nr3 match and the a7/a8 tail transports are independently
documented in `hzero_low_link.py` and `tail_trade.md`; they support the
coordinate interpretation but are not substituted for the necessary
equation proof above.
