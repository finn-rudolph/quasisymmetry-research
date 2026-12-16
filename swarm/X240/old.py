"""Extract the small textual deltas for four historical X225 modules, once.
Run from the X240 checkout root via swarm/sw run X240 swarm/X240/old.py.
"""
import json,subprocess,difflib
from pathlib import Path
from meter import sha

def extract(k,r):
    def get(rev):
        return subprocess.check_output(['git','show',rev+':lean-pressure/QS/Proofs/QuarticRigidityHalfSplit'+k+'.lean'],text=True)
    s=get('5483043')
    t=get(r)
    a,b=s.splitlines(True),t.splitlines(True)
    delta=[(i,j,b[l:m]) for op,i,j,l,m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!='equal']
    return dict(rev=r,orig=sha(s),out=sha(t),changes=delta)

if __name__=='__main__':
    old={k:extract(k,'f7ebdfd' if k.startswith('Minor') else '42729be')
         for k in ['MinorT','MinorTData0','WindNRows','WindLRows']}
    Path('swarm/X240/old.json').write_text(json.dumps(old,ensure_ascii=False,indent=1)+'\n')
