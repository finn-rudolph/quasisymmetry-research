# Independent review of the vacuum sublane's higher-contact argument

Reviewed `vacuum_theorem.md`, particularly V2's final induction, against
the exact linear coefficients and derivative-weight bounds printed in
`runs/vacuum_zero_linear.txt`. No mathematical gap was found in that
argument under those explicitly checked support bounds.

For completeness: setting r=min(ord(P)-1,ord(T))>=4, the first-order
equation (K) with h(0)=h'(0)=0 implies ord(h)>=r+2. Every quadratic or
higher term in Q2 has order at least 2r-2>r (terms involving h or kappa'
are higher still). Thus Q2's degree-r coefficient requires both leading
terms and P'=2T+O(s^(r+1)). Differentiating twice gives
P'''=2T''+O(s^(r-1)). In C3 the nonlinear terms have order at least
2r-4>r-2, and the only leading degree-r-2 contribution is
(P'''-5T'')/12=-T''/4. Its coefficient is nonzero, since the leading
power of T is r>=4. This is the required contradiction.

The claims distinguish formal Taylor rigidity from analytic-germ rigidity,
and do not assert smooth unique continuation. The conclusion that an
analytic closed axis is impossible in this narrow data slice is therefore
appropriately scoped. This review does not independently regenerate the
finite elimination or its Bezout certificates; those have separate audit
scripts in the vacuum sublane.
