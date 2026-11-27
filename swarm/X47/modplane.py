# Last updated 2026-11-26 23:46 by X47
"""Native h=0, unsplit stage 9. Use the exact rows, preserving both guard factors."""
import sys
import pickle
from pathlib import Path
from fractions import Fraction
from qslib import msolve
p = int(sys.argv[2])
names, forms = pickle.loads(Path(sys.argv[1]).read_bytes())
rows = [{tuple(int(x) for x in m)+(0,):Fraction(*v) for m,v in d.items()} for d in forms]
rows.append({tuple(int(n in ('s','g1')) for n in names)+(1,):1,(0,)*(len(names)+1):-1})
path = Path(sys.argv[3])
info=msolve.write_input(path,rows,p,names+['iv'],keep_unused=True)
ans=msolve.run_msolve(path,mode='g2',threads=4,cores='4-7',timeout=180,max_rss_gb=2.7)
print('p',p,'input',info.sha256,ans.summary())
if not ans.answer.ok or not ans.answer.is_unit:
    raise SystemExit(3)
