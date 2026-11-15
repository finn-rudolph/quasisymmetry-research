"""Exact omitted all-eta torsion-only chart from raw perturbation coefficients.

Uses no triangular solve and only xy saturation. This source polynomial
family covers kappa1=0, tau1!=0 after normalizing tau1=nu/eta^2.
No ideal emptiness is asserted. All writes stay in swarm/X30.
"""
import json,math,time
from pathlib import Path
start=time.time();prefix='swarm/X30/runs/scope_torsion_all_eta'
source='swarm/X30/runs/scope_eta_mode2_e2.json'
d=json.loads(Path(source).read_text());old=d['variables'];wi=old.index('w')
ki,ti=old.index('K2'),old.index('T');new=[v for v in old if v!='w']
xi,yi=new.index('x'),new.index('y');records=[];equations=[]
def render(terms):
    if not terms:return '0'
    result=[]
    for mon,c in sorted(terms.items(),reverse=True):
        factors=[name if e==1 else name+'^'+str(e) for name,e in zip(new,mon) if e]
        if abs(c)!=1 or not factors:factors.insert(0,str(abs(c)))
        result.append(('-' if c<0 else '+')+'*'.join(factors))
    return ''.join(result).lstrip('+')
for rec in d['equations']:
    ep=rec['key'][3];out={}
    for co,mon in rec['terms']:
        geom=mon[ki]+mon[ti]
        if ep==0:
            assert mon[wi]==0 and geom==0
            keep=True
        elif ep==1:
            assert mon[wi]<=1 and geom==0
            keep=mon[wi]==1
        else:
            assert ep==2 and geom<=1
            assert (geom==0 and mon[wi]<=2) or (geom==1 and mon[wi]==0)
            keep=(mon[wi]==2 or geom==1)
        if keep:
            mm=tuple(mon[:wi]+mon[wi+1:]);out[mm]=out.get(mm,0)+int(co)
    out={m:c for m,c in out.items() if c}
    if out:
        ex=min(m[xi] for m in out);ey=min(m[yi] for m in out)
        common=math.gcd(*(abs(c) for c in out.values()))
        if out[max(out)]<0:common=-common
        clean={tuple(v-ex if j==xi else v-ey if j==yi else v for j,v in enumerate(m)):c//common for m,c in out.items()}
    else:clean={};ex=ey=0;common=1
    eq=render(clean);equations.append(eq)
    records.append({'source_order':rec['order'],'source_key':rec['key'],'equation':eq,
       'removed_xy_powers':[ex,ey],'integer_content':common,
       'terms':[[c,list(m)] for m,c in sorted(clean.items(),reverse=True)]})
equations.append('sat*x*y-1')
out={'source':source,'variables':new,'source_variables':old,'equations':records,
     'normalization':'kappa1=0, normalized torsion eta^2*tau1/nu=cos(2phi)',
     'guard':'x*y != 0 only','seconds':time.time()-start}
encoded=json.dumps(out,separators=(',',':'));assert len(encoded.encode())<2_000_000
Path(prefix+'_system.json').write_text(encoded)
ms=','.join(new)+'\n0\n'+',\n'.join(equations)+'\n';assert len(ms.encode())<2_000_000
Path(prefix+'_system.ms').write_text(ms)
Path(prefix+'_system.sing').write_text('ring r=0,('+','.join(new)+'),dp;\nideal I='+',\n'.join(equations)+';\n')
print('EXACT TORSION-ONLY ALL-ETA EXTRACTION PASS',len(new),'variables',len(equations),'equations',len(ms),'bytes')
print('No nonzero curvature assumption; first torsion amplitude normalized by epsilon rescaling.')
print('elapsed',time.time()-start)
