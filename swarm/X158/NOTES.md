STATUS 04:20 | now: algebraicity proof writeup | since last: exact transported boundary certificates pass, fast resonance resolved by rational pole degrees (CLAIM) | next: audit algebraic endpoint transfer, minimize X152 dependence

## Work plan and conventions

Workstation limit 09:15 EST on Dec 13, 2026. Local scripts via
`PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 ...`.
Read the original assignment in [BRIEF.md](BRIEF.md). No initial inbox.
Before reading LANE I used read-only git branch/status in the initial directory check. All lane updates use `swarm/sw sync`.

Use the unchanged polar vector field of [X153](../X153/theorem.md), with
the particular reduced residual N equal to a real finite nonconstant
Laurent oscillator by the [pilot](BRIEF_NOTES.md). The first attempt
is to replace the vanished scaled N row on [the isotropic section](../X153/boundary.md)
by its transported derivative. Test the mixed sectors including order
five, then track the secondary equilibria. Seek a proof applying also
to both cubic harmonics together. The algebraic subsystem and the
physical conclusion will be separated, identifying precisely which
pieces of X152 are needed.

## 04:20 milestone

The transcendental case appears closed for **any** real finite Fourier
$N=C_{43}$ at fixed frequencies on one lattice, using $Q_2,C_{32},Q_3$.
On the normalized isotropic section of X153 use
$(\delta+7a-5bt)\mathcal N=0$ from differentiating before specialization.
The old mixed certificate cannot be used at order five. The new
[main](check_mixed.txt) and [secondary](secondary.txt) tests both pass
exactly, through 11 on the main section, 5 and 8 on the other two. At
$X=0,Y=1$ the old cube fails ideal membership, the fourth power works.
The two-prime [pilot](pilot.txt) only suggested the powers for the
rational matrix construction. At the fast fixed point the old $N_7=0$
is lost. But $M_8=0$ makes $H$ rational in $R$ with slope $3Sn$ at
infinity, and at most one finite simple pole. Thus $N_7$ has a double
pole at infinity with at most one additional simple pole. If $R$
transcendental, the nilpotent derivation must vanish as it kills the
nonconstant $N_7$. All jets are then in $\mathbb C(R)$, hence so is
the leading Fourier clock by differentiating. Its two extremes force
balanced pole degrees, impossible. See forthcoming algebraicity.md.
For the algebraic case X152 J suffices (plus D for constants), but
there may be a shorter verification using X151 and only specializing
new logarithmic endpoints. No cluster needed.
