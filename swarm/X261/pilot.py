"""Reproduce the preliminary mixed-module experiment at the historical pin.

Run from the root of 995d776 with swarm/sw run X261, then use
swarm/sw lean-pressure X261 lake lean scratch/X261Pilot.lean.
"""
from pathlib import Path
import hashlib
import subprocess

source='lean-pressure/QS/Proofs/TransverseEndLayersQ.lean'
text=subprocess.check_output(['git','show','995d776cca27f71eda89ec1181f1c5722d395856:'+source],text=True)
text=text.replace('import Mathlib.', 'public import Mathlib.')
app='theorem vanish_layerQ (h : z.Q = 0) : layerQ z = 0 := by'
text=text.replace(app+'\n  have eq : layerQ z = 3*z.Q := by',
                  'theorem layerQ_eq (z : Jet F) : layerQ z = 3*z.Q := by')
text=text.replace('  rw [eq,h,mul_zero]', ' '+'''
end
end QS.RankTransverse.V

namespace QS.RankTransverse.V
noncomputable section
variable {F : Type*} [Field F] [Algebra ℝ F] [CharZero F] {z : Jet F}
'''+app+'''
  rw [layerQ_eq,h,mul_zero]
#print axioms vanish_layerQ''')
digest=hashlib.sha256(text.encode()).hexdigest()
assert digest=='fcd3af78996753a22495aad2c0a27516bcddaf35787bb3b3e6fd8b8b698eb0ee'
out=Path('lean-pressure/scratch/X261Pilot.lean')
out.parent.mkdir(exist_ok=True)
out.write_text(text)
print(digest,out)
