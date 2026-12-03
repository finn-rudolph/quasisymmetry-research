# Dimension of the invariant-shear candidates at a generic Hessian

**Proposition (characteristic zero, computer assisted).** Over `K=Q(ell,g)`, the nine inverse-shear equations through flux degree thirteen define an affine algebraic set of dimension at most one in the six normalized inputs. The same bound holds at the rational physical Hessian `(a,d)=(1,2)`. Thus at a generic Hessian the entire candidate family has at most one algebraically independent scalar, even on components where the projections in `generic.md` have exceptional fibres. Empty sets satisfy the bound.

Use the positive weights `(1,1,2,2,3,3)` for `(f3,v0,f4,s1,v1,s2)` and give the homogenizing coordinate `h` weight one. The weighted degrees of the nine equations in order are `6,7,8,8,9,9,10,10,10`. These bounds and the initial supports are obtained over Q with both Hessian parameters still symbolic by `universal.py`. All recurrence denominators are nonzero integers and powers of `ell`. Multiplying each row by a true scalar clears its denominators. This defines a weighted projective scheme `X` over an integral localization of `Z[ell,g]` containing the tested point. The chart `h!=0` is the original affine space. The chart at physical `(a,d)=(1,2)` uses `ell=1/2,g=4`; the independent physical equations in `higher.py` differ by invertible diagonal constant coordinate scalings from these normalized ones, and the weights are preserved.

At the tested point modulo 40009 the nine **unguarded** affine equations generate the unit ideal. At `h=0` the initial forms have affine cone dimension two, measured by Singular's exact standard basis over this finite field. Hence the entire specialized projective scheme has dimension one. Weighted projective space is proper (a Veronese embedding gives ordinary projectivity). Fibre dimension for this projective family is upper semicontinuous. The generic projective fibre over `Q(ell,g)` consequently has dimension at most one; the same reasoning on the base with fixed rational Hessian gives the second assertion. Restriction to the affine open and the physical guard `v0!=0` preserves the upper bound.

For each equation, every highest-weight term of the full rational expansion has `(s2-exponent,g-exponent)` equal to `(0,1)` or `(1,0)`. Consequently the invertible change `s2=g*c` makes every initial form equal to `g` times a polynomial independent of `g`. At generic `ell`, and also at `ell=1/2`, the boundary has projective dimension at most one at **every** nonzero characteristic-zero strength `g`. A positive-dimensional affine component of dimension `r` meets the infinity hyperplane of its weighted projective closure in dimension `r-1`. Thus the fibre dimension is at most two for every such strength, including specialized strengths outside the generic two-parameter open set.

Reproduce from the repository root:

```sh
swarm/sw run X79 swarm/X79/axis/universal.py --prime 0 --n 13 --guards none --msolve-input swarm/X79/scratch/shear_universal_q.in --projected-support swarm/X79/axis/generic_support.json
swarm/sw run X79 swarm/X79/axis/higher.py --prime 0 --n 13 --a 1 --d 2 --guards none --msolve-input swarm/X79/scratch/shear_fixed_q.in
swarm/sw run X79 swarm/X79/axis/projective.py --affine
```

`projective.txt` reports the affine unit, degree checks and cone dimension. `generic_support.txt` contains the universal expansion counts. The low-parameter resultant propositions and their independent finite-field witnesses appear in `generic.md`.

## Current obstruction to a unit certificate

The finite-field projective boundary has curves. One universal component candidate is `L={f4=s1=v1=s2=h=0}`, whose coordinates are `[f3:v0]`. Every homogenized equation belongs to the ideal of `L`. Write their column as `A*(f4,s1,v1,s2,h)^T`. Every affine solution forces the `9×5` matrix `A` to have rank at most four, so its maximal minors would remove parts of `L` where the transverse Jacobian has rank five. All these minors vanish identically along the sampled line (the univariate interpolation tests every minor), and the matrix has sampled rank one. There are also one-dimensional boundary charts with `f4`, `s1` or `s2` fixed to one. A direct homogenized unit or first-transverse-rank certificate therefore fails here. The rank-one line has higher-order normal constraints that this calculation does not determine.

The full controlled modular cluster inputs SHU1/SHU2 retain both Hessian parameters and all six lower inputs. Units at both primes will provide modular evidence for emptiness. A nonunit calls for the exact-linear-algebra rerun and component analysis in `cluster/README.md`. Either outcome leaves the characteristic-zero implication to certify, including the positive exceptional Hessian ratios and strengths.
