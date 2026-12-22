#!/usr/bin/env bash
# Run only the relatively small statements, witness, assembly and geometric lemmas.
set -euo pipefail
export LEAN_NUM_THREADS=1
export PATH="$HOME/.elan/bin:$PATH"
pub="$(cd -- "$(dirname -- "$0")" && pwd)"
cd "$HOME/Code/quasisymmetry-lean"
python3 -B "$pub/light.py" QS.Statements.Rigidity QS.Proofs.Rigidity_witness QS.Proofs.RigidityAssembly QS.Proofs.FillingBand QS.Proofs.InnerVariation QS.Proofs.InnerFilling QS.Proofs.ClosedFrenetCircle
lake env lean --stdin <<'LEAN'
import QS.Proofs.Rigidity_witness
import QS.Proofs.RigidityAssembly
import QS.Proofs.FillingBand
import QS.Proofs.InnerVariation
import QS.Proofs.InnerFilling
import QS.Proofs.ClosedFrenetCircle
#check QS.Rigidity
#print axioms QS.Rigidity_witness.proof
#print axioms QS.Rigidity_of
#print axioms QS.FillingBand.proof
#print axioms QS.InnerVariation.proof
#print axioms QS.InnerFilling.proof
#print axioms QS.ClosedFrenetCircle.proof
LEAN
