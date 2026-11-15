# Affine tail extension and a fixed operator cache

## Proposition (generic point, radial tower N=4)

Assume sig(0), kap(0), sig'(0), j1 are nonzero and the local rational tower of `exact_tower.py` is used. At Taylor degree K>=31, hold all profile constants and all input-function coefficients below h=K-10 fixed. Then the retained Phi_2,...,Phi_5 equations are affine in the remaining input coefficients. Their exact Jacobian is determined by input-function coefficients through degree19 and the profile constants. Consequently the same low-data operator cache can be used for every extension K=31,32,..., provided updates are restricted to degrees>=K-10. The statement also holds in characteristic p>K.

### Proof of affinity

The conservative differential orders / retained coefficient bounds for Phi_n are

    n          2     3     4      5
    R_n        2     5     7     10
    L_n       K-2   K-5   K-7   K-10.

The affine-extension lemma applies when 2(h-R_n)>L_n. With h=K-10 these inequalities require respectively K>22,25,27,30. Thus K>=31 is sufficient. Denominator units are unchanged because every perturbed coefficient has degree>=21.

### Proof that the Jacobian needs only fixed low data

By the direct derivative-order induction, F_n=d_s Phi_n has order at most 2n-1. Its linearisation in any input function has the differential-operator form sum_d A_{n,d}(s) d_s^d. To vary an input coefficient of degree l>=K-10 and obtain output coefficient j<=K-loss_n-1 of F_n, the only needed coefficient of A_{n,d} has degree

    i=j-l+d <= (K-loss_n-1)-(K-10)+(2n-1)
                =8+2n-loss_n.

For n=2,3,4,5 these upper bounds are10,9,9,8. Therefore operator coefficients through degree10 suffice. Each A_{n,d} is a rational differential expression of order at most2n-1<=9, so these coefficients are determined by input jets through degree19. All later updates begin at degree>=21; these data remain fixed. The monomial-probe formula in `operator_method.md` computes this cache exactly. Dividing F_n coefficient k-1 by k gives the Phi_n coefficient Jacobian, permitted also when p>K. This proves the proposition.

## What an extension does and does not decide

Starting from a zero at K=30, append zero coefficients at K=31 and solve the exact affine system for changes of degree>=21. Check **every retained row**, including old rows. Repeat with degree>=K-10. If every step is consistent, the resulting jet is a zero through the target degree. If a step is inconsistent, that rules out extension with the particular fixed lower data, not every possible lower seed.

`cached_extension.py` implements this construction. `check_cache.py` checks every tail-Jacobian entry against the stored full exact Jacobians at two primes and also checks F(x+delta)=F(x)+J delta for random allowed perturbations. The N=5 planar comparison is an additional implementation test; the proposition above is only stated for N=4. `extend_decimal.py` uses the same affine systems with300-digit coefficients, reports the compatibility residual at each degree, and remains numerical evidence.
