#!/usr/bin/env bash
# Supplemental checks while the workstation lacks the 23K certificates.
# The assembly job in cluster/build.sh is the check with the actual imports.
set -euo pipefail
export SW_MEM_GB=4 LEAN_NUM_THREADS=1
base=lean-pressure/QS/Proofs
out=lean-pressure/scratch
mkdir -p "$out"

# Keep the real FixedK structure and all its inputs. Pass the concluding
# theorem as a hypothesis. Specify the data after deleting the quartics,
# as the explicit function application has no dot receiver to infer them from.
sed -e 's/^import QS.Proofs.QuarticRigidityConstant$/public import QS.Proofs.QuarticRigidityFixedK/' \
    -e '/^\/-- 23K/i variable (rigidity : ∀ {d : PressureData} {J : Set ℝ} {k : ℝ}, Quartic.FixedK d J k → d.ConstantOn J)\ninclude rigidity\n' \
    -e 's/exact hk.rigidity/exact rigidity (d := d.without 4) hk/' \
    -e 's/exact constant_of_fixed ne/exact constant_of_fixed rigidity ne/' \
    -e 's/exact of_particularThroughTwo slots/exact of_particularThroughTwo rigidity slots/' \
    "$base/PressureP5Assembly.lean" > "$out/X331Param.lean"
cat >> "$out/X331Param.lean" <<'LEAN'
#check QS.PressureP5Rigidity.of_companions
#print axioms QS.PressureP5Rigidity.of_companions
LEAN

# Check the adapter for the old 29 by supplying its five inputs explicitly.
sed -e '/^import QS.Proofs/d' \
    -e 's/^public theorem DefiniteCircle.proof : DefiniteCircle :=/public theorem oldCircle (close : ClosedFrenetCircle) (disk : DefiniteBoozerDisk)\n    (transport : RadialTransport) (rows : PressureRows) (old : PressureP6Rigidity) : DefiniteCircle :=/' \
    -e 's/ClosedFrenetCircle.proof/close/g;s/DefiniteBoozerDisk.proof/disk/g;s/RadialTransport.proof/transport/g;s/PressureRows.proof/rows/g;s/PressureP6Rigidity.proof/old/g' \
    "$base/DefiniteCircle.lean" > "$out/X331Old.lean"
echo '#print axioms QS.oldCircle' >> "$out/X331Old.lean"
for check in X331Param X331Old; do
    swarm/sw lean-pressure X331 lake lean "scratch/$check.lean" | tee "$out/$check.log"
    grep -Fq 'depends on axioms' "$out/$check.log"
    if grep -Fq sorryAx "$out/$check.log"; then exit 1; fi
done
