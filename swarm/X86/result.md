# X86 continuation · finite forcing with \(K_0\ne0\)

**All four remaining rate points are excluded at cubic order.** This closes the \(K_0\ne0\) finite-forcing branch of the intermediate affine pair at \(p=1,\ h_F\ne0\), on the generic position prime. Evidence level **CLAIM**, with exact symbolic calculations from two independently constructed equation engines. Referee grading is pending. The earlier reductions retain their grades in the first review. [Proof](kappa_proof.md) [Previous scope and grades](REVIEW_1.md#the-k0-question)

| Residue rate | Coefficient of \(z^3\) in a necessary equation |
|---|---|
| \((r,h)=(-1,0)\) | \(-44/c\) |
| \((r,h)=(0,-1)\) | \(352/d\) |
| \(2r^2+11r-3=0,\ h=(1+r)/(3r-1)\), both roots | \(192(r-1)^2/[d(3r-1)^2(7r^2+4r+1)]\) |

Each displayed coefficient is a unit. At the two algebraic roots the graph also gives \(A/z^2\to-256/[\kappa(7r^2+4r+1)]\) and a nonzero residue of \(g/z\), where \(\kappa=K_0/(4-o)\) and \(g=3hr-h-r-1\). The frozen and physical transcripts agree byte for byte. [Two zero-velocity points](kappa_chart_physical.txt) [Two algebraic roots](kappa_fibre_physical.txt)

## Second engine for the \(\kappa\) check

**Exact, internally checked.** The physical \(E=tD\) engine derives the Laurent term from the raw Frenet equations. With free rates, positions and profiles, it agrees with the frozen engine on eleven rows through degree two and five undivided rows through degree three. It directly reproduces the three open-stratum residuals, the P1 and P2 minors, the P5 resultant obstruction and the P6/P7 transverse test. The two engines share coefficient arithmetic and the final graph evaluation. [Coefficient comparison](kappa_compare.txt) [Physical screening certificates](kappa_screen_physical.txt) [Equation construction](kappa_physical.py)

## Why the third order decides

Subtracting the two static \(W\) covectors from \(H_{30}\) leaves a unit \(A\)-coefficient, \(-4\kappa F_b/3\). Solve this projected radial equation first. The next two rows solve one acceleration normal and the transverse rate \(h-(1+r)/(3r-1)\). The tangential rate \(r\) remains free throughout. The two projected angular rows vanish through \(z^2\) identically along the first factor, so even tangential displacements larger than \(z\) preserve the cubic obstruction. This is an exact local statement. [Implicit solves and cubic coefficients](kappa_proof.md)

The former quadratic test at the zero-velocity points admitted a transverse rate displacement for every nonzero \(\kappa\). At the algebraic roots the old \((n,A)\) determinant contained \(2r^2+11r-3\) and vanished. The new pivots are units at those points. A separate transport calculation for \(r-r_0\) was left unused because the cubic excludes every tangential scale.

## Reproduction and handoff

Run each command from the repository root with the prefix `swarm/sw run X86`.

| Script and arguments | Output checked |
|---|---|
| `swarm/X86/kappa_chart.py lane -1 0` and `swarm/X86/kappa_chart.py physical -1 0` | [Frozen endpoints](kappa_chart_lane.txt) and [physical endpoints](kappa_chart_physical.txt) |
| `swarm/X86/kappa_fibre.py lane` and `swarm/X86/kappa_fibre.py physical` | [Frozen fibre](kappa_fibre_lane.txt) and [physical fibre](kappa_fibre_physical.txt) |
| `swarm/X86/kappa_compare.py` | [Unrestricted coefficients](kappa_compare.txt) |
| `swarm/X86/kappa_screen.py` | [Earlier screening with the physical equations](kappa_screen_physical.txt) |

All workstation runs finished. There are no pending cluster requests. The remaining action is referee review of the new local proof and transcripts. Reproduction takes minutes under the default 3 GB workstation allocation.
