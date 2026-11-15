import sys,json
from decimal import Decimal
from exact_tower import Tower
for path in sys.argv[1:]:
    d=json.load(open(path));tw=Tower(d['N'],d['K'],0,d['planar'],d.get('infl',False))
    x=[Decimal(v) for v in d['xf']];out={}
    for nm,j in [('sig',1),('sig',2),('kap',0),('j1',0),('P1',0)]:
        out[nm+str(j)]=str(x[tw.sl[nm].start+j])
    print(path,d['status'],'raw',d['rawmax'],'units',out,'maxcoef',max(abs(v) for v in x),flush=True)
