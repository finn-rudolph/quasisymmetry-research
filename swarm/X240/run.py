"""Run from private lean-pressure, via lake env python3."""
import json,sys,os,time,tempfile
from meter import bench,probe,emit,sha
from cases import *
from pathlib import Path

group=sys.argv[1]
deps='--deps' in sys.argv
j=int(os.getenv('X_THREADS','1'))
limit=int(os.getenv('X_GUARD_GIB','0'))*1024*1024
incomplete=[]
if not deps:
    base=Path(tempfile.mkdtemp(prefix='x240-',dir='scratch'))
    emit('setup',group=group,threads=j,guard=limit,**probe())

def test(key,vs,js,sec=900,pre=None):
    if deps:
        return
    for idx,nt in enumerate(js):
        for tag,specs,roots in (vs if idx%2==0 else vs[::-1]):
            if not bench(base,f'{key}-{tag}-{nt}-{idx}',specs,roots,nt,sec,limit):
                incomplete.append((key,tag,nt))

def prep(names):
    if deps:
        print(' '.join(sorted(set(names))))
        sys.exit()

if group=='smoke':
    prep(external(cover('BoundMinorL')[0][1]))
    test(group,cover('BoundMinorL'),[1])
elif group=='half':
    begin=time.monotonic()
    data,ts=transfer()
    es=endpoints()
    prep(external(es[0][1])+imports(data))
    emit('variants',seconds=round(time.monotonic()-begin,3),source=sha(data))
    # Compile the shared transfer inputs into a fresh search directory.
    if bench(base,'inputs',{'XInputs':data},{'XInputs':[half+'jetC52_check',half+'transferGuard']},j,900,limit):
        os.environ['LEAN_PATH']=str((base/'inputs').resolve())+os.pathsep+os.environ['LEAN_PATH']
        test('transfer',ts,[1,j],600)
    else:
        incomplete.append("transfer-inputs")
    test("raw",[("imports",{"Bench0":header(es[1][1]["Bench0"])},{})],[j])
    test('raw',es[1:],[j],1000)
    test('end',es[:1],[j],1100)
elif group in ['Bound','Full','Half']:
    targets=[n for n in covers() if n.startswith(group)]
    if deps:
        prep([i for n in targets for i in external(cover(n)[0][1])])
    for k,n in enumerate(targets):
        v=cover(n)
        if k==0:
            h=header(v[0][1]["Bench0"])
            test(n,[("imports",{"Bench0":h},{})],[1,j])
        test(n,v[k%3:]+v[:k%3],[1,j] if k==0 else [1],750)
else:
    raise ValueError(group)
emit('finish',incomplete=incomplete)
if incomplete:
    sys.exit(3)
