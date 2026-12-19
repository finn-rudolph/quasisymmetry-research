"""One direct check per cubic target with the small defining inputs."""
from pathlib import Path
src = Path('lean-pressure/QS/Data')
out = ['''module

import QS.Proofs.QuarticRigidityZero

namespace QS.Quartic.Trial

open QS.Cert QS.PressureInput QS.Quartic.Tables
noncomputable section
set_option maxRecDepth 65536
''']
for module,key,inp,mon,i,j in [('JetC32','jc32','jetIns','0',0,2),
                                ('BoundQ3','bq3','jetIns','(2 * 256 ^ 0 + 2 * 256 ^ 2)',2,0),
                                ('ZeroPv','zq3','zeroIns','(2 * 256 ^ 0 + 2 * 256 ^ 2)',2,0)]:
    s=(src/f'QuarticRigidity{module}.lean').read_text()
    out.append(s[s.index('def '+key):s.index('theorem '+key+'_check')])
    out.append(f'''theorem {key}_direct :
    finalCheck 64 64 {key} 24 {mon} {i} {j}
      (terminalO 3 ({inp} 3) (shapeO 3 ({inp} 3) 3) 3) = true := by
  decide +kernel

#print axioms {key}_direct
''')
out.append('end\nend QS.Quartic.Trial\n')
dest = Path('lean-pressure/scratch/Cubic.lean')
dest.parent.mkdir(exist_ok=True)
dest.write_text('\n'.join(out))
