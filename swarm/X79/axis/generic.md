# Generic exclusions for the inverse shear at the axis

These certificates concern the normalized up-down-symmetric, rotation-invariant unit shear of `inverse.md`. Its initial data are the Hessian ratio and scale `ell,g` and six normalized coefficients `f3,v0,f4,s1,v1,s2`. On the elliptic physical domain, `ell,g` are positive. The certificates describe projections of the shear locus to subsets of the lower data. Generic means on a nonempty Zariski-open subset of the indicated parameter space over characteristic zero.

## Three free upper coefficients

**Proposition.** For generic `(ell,g,f3,v0,f4)`, no values of `(s1,v1,s2)` satisfy all twist-closure equations through flux degree eleven. Equivalently, an explicit nonzero polynomial in only the five indicated lower parameters must vanish at every extendible shear. The conclusion allows complex upper coefficients.

Let `K=Q(ell,g,f3,v0,f4)`, `t=s1`, `u=v1`, `v=s2`. From the inverse recursion take the four closure rows `(m,y)=(8,7),(9,7),(10,7),(10,9)`. They have degree at most two in `(u,v)`. These bounds follow from the exact `Q[ell,g,f3,v0,f4,s1,v1,s2][1/ell]` expansion in `universal.py`; `generic_support.json` records all six-non-Hessian-coordinate exponent projections. Multiply each row by `1,v,u` and expand its coefficients on the ten monomials in `(u,v)` of degree at most three. A common zero produces a nonzero evaluation column in the kernel of this matrix `M(t)`, because the column for the constant monomial evaluates to one.

Choose two 10-row minors, with zero-based indices `(0,1,2,3,4,5,6,7,8,9)` and `(0,1,2,3,4,5,6,7,8,10)`. The Leibniz formula bounds their `t`-degrees by the maximum over column permutations of the sum of the corresponding entry-degree bounds. The exact support gives respectively 13 and 15. Specialize at `ell=3/2,g=4,f3=2,v0=-3,f4=1` modulo 40009, where every denominator in the recursion is a unit. Evaluation/interpolation in the single polynomial variable `t` gives degrees exactly 13 and 15 and gcd one. Consequently their resultant at these degree bounds specializes to a nonzero field element. It is a nonzero rational function in the five lower parameters in characteristic zero. At any shear both minors vanish at its finite `t`; thus their resultant must vanish, including if a leading coefficient drops there. Multiplying by a power of `ell` and an integer clears the only denominators.

Reproduce the exact symbolic supports and the projected resultant test from the repository root:

```sh
swarm/sw run X79 swarm/X79/axis/universal.py --prime 0 --n 13 --guards none --msolve-input swarm/X79/scratch/shear_universal_q.in --projected-support swarm/X79/axis/generic_support.json
swarm/sw run X79 swarm/X79/axis/minor_pencil.py --n 11 --exact-support swarm/X79/axis/generic_support.json
```

The files `generic_support.txt` and `minor_exact.txt` record the computations.

## Four free upper coefficients

**Proposition.** For generic `(ell,g,f3,v0)`, no values of `(f4,s1,v1,s2)` satisfy all shear equations through flux degree twelve.

Keep `x=f4` symbolic, and include two further equations `(m,y)=(11,7),(11,9)`, of `(u,v)`-degree at most three. They add two rows to the same coefficient matrix. Define `A,B,C` to be the maximal minors on row subsets

```
A  0 1 2 3 4 5 6 7 8 9
B  0 1 2 3 4 5 6 7 8 10
C  0 1 2 3 6 7 8 10 11 13
```

If a shear exists, `Res_t(A,B)` and `Res_t(A,C)` must vanish at its `x`. Their degrees in `x` have universal upper bounds 195 and 182. To obtain these bounds, for each minor take the maximum entry exponent of `i*t_degree+j*x_degree` in each matrix position, then maximize over column assignments as above. For every `j>0` this bounds the `x`-degree of each coefficient at fixed `t`-degree. Apply the assignment bound again to the two Sylvester matrices, using those individual coefficient bounds. Integer slopes and selected rational slopes suffice for the asserted upper bounds. Pure `t`-degree bounds are attained at the certified specialization.

At `ell=3/2,g=4,f3=2,v0=-3` modulo 40009, bivariate interpolation recovers `A,B,C`. The two resultants attain degrees 195 and 182, and their gcd is one. Therefore the resultant in `x` of these two resultants is nonzero over `Q(ell,g,f3,v0)`. Clearing denominators gives the claimed necessary polynomial condition. Every interpolation grid in the script strictly exceeds the corresponding degree bounds, and the interpolated coefficients are checked against the refined support bounds.

```
swarm/sw run X79 swarm/X79/axis/minor_resultant.py --n 12 --count 16
```

The witness row subsets, upper bounds and exact finite-field degrees are in `minor_resultant.txt`.
