# X261 · Statement 13 · Join repair

**Audit `1d57250189528213fd192ae0f5bcf1daed442ccc` on `join261`.**
ORCH can reuse `run-33701935-0`. [Job 33701935](INBOX.md) at `375a79e`
stopped at unknown constants in six modules before the axiom audit. The
[target list](NOTES.md) includes those six modules and four additional
consumers found by scanning the join. The cached joint audit will check
all ten, their dependents and the final roots. I ran static checks only
and requested no additional job.

**Proof status.** [TransverseKernelRigidity](../../lean-pressure/statements/TransverseKernelRigidity.md)
has a proof in the joined sources, pending elaboration and the dependency
audit. The five obligations recorded [before the join](result_5.md)
have proof bodies in [TransverseAlgFamilies](../../lean-pressure/QS/Proofs/TransverseAlgFamilies.lean)
and [TransverseInvPath](../../lean-pressure/QS/Proofs/TransverseInvPath.lean).
This repair introduces no open lemma, mathematical gap, change of meaning
or unfamiliar certificate method. No new review referral or change to a
frozen statement is needed.

## What changed

The only Lean edits remove 194 references to 73 retired helper names
from 15 `simp only` lists. Each list still unfolds the complete row
available through its public imports. The normalizations, inequalities
and guards are unchanged. [Section 13](../../lean-pressure/CALCULATIONS.md#13-transverse-kernel)
links all ten applications. None of the edited paths has a register row.
The [93 X261 rows](REGISTER.md) and SHA-256 values match the package
register and files. No generated input or frozen file changed.

Expanding the former blocks and flattening additions gave exactly the
same products, coefficients and multiplicities in both versions.
`Jet.Qd` (68 terms), `Jet.C` (159) and `Jet.M` (457) retain their order.
`Jet.N` reorders 1,136 terms. [Read.corrected](../../lean-pressure/QS/Proofs/TransverseSeventhRead.lean)
still reads the full $360N$ and checks both signed bands. Addition
combines the [safety checks](../../lean-pressure/QS/Lib/ParticularPlaceFormula.lean)
by conjunction and [merges terms by monomial code](../../lean-pressure/QS/Lib/CertCheck.lean).

## Static verification

The [scan](join.py) compared `9de681f` before the grouping merges with
`375a79e`, covering both X261 and X263. It found 346 retired modules and
4,541 removed or renamed declarations across 558 changed files. No
retired module or fully qualified constant remained in the 4,324 tracked
Lean sources under `lean-pressure/`. I inspected the remaining short
names. They refer to polynomial `C_0` and `C_1`, the clock definitions
`last0`, `last1` and `Reverse.orient`, the `Boundary.regroup{Q,C,M,N}` lemmas,
the cubic rows in `QS.RankRows` and `WeightedInputs.fd2_part`.

Replay from the root at this report's commit, which has the audit pin's
pressure sources. The script also checks the exact Lean diff, public
import paths, forbidden constructs in the ten proofs, hashes and links.

```bash
SW_CORES=2-3 SW_MEM_GB=3 SW_THREADS=1 swarm/sw run X261 swarm/X261/join.py
```

Exit 0. Output SHA-256
`d5fa0531c065bd201b0fe84c7682e8fbec880a58a102f8ca73e3317b8a91630a`.
