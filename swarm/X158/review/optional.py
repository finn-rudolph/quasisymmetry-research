"""Check the two optional W+ memberships rationally without the common clock."""
from pathlib import Path
from qslib import singular as sg
import sys,tempfile
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from both import combine
tempfile.tempdir=str(here)
G,u,z=combine(11)
def at(f):
    v=f.subs(dict(X=0,Y=1))
    assert all(v.derivative(k)==0 for k in ('X','Y','C','W','d','h'))
    return v
values=[at(f) for f in G.F if at(f)]
code=sg.ring(0,['A','B','V'],order='dp')+'\n'
code+='ideal ii='+',\n'.join(map(str,values))+';\noption(redSB); ideal gg=std(ii);\n'
code+=sg.emit('size','size(gg)')
for key,f in [('U4',u),('S5',z)]:
    code+=sg.emit(key,'reduce(poly(('+str(at(f)**2)+')),gg)')
res=sg.run(code,timeout=350,max_rss_gb=1.35)
if not res.ok:
    print('Unfinished',res.reason,res.output[-350:])
    raise SystemExit(3)
print('X=0,Y=1 without the common-clock identity. Ideal size and remainders of squares',res.values)
assert res.values['U4']==res.values['S5']=='0'
