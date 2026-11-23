# Last updated 2026-11-22 22:20 by X41 (Codex), structural assistant
"""Weighted-infinity Sylvester coranks sharpen generic resultant degree bounds."""
import gzip,json,time,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();d=json.loads(gzip.decompress((H/'runs/stage10_background_probe.json.gz').read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);A,B,r,z=c.gens();two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
polys={k:parse(s,c,d['names']) for k,s in d['polynomials'].items()};tops={};weights={}
for k,f in polys.items():
    w=max(m[0]+2*m[1] for m in f.to_dict());weights[k]=w
    tops[k]=c.from_dict({(0,m[1],m[2],m[3]):co for m,co in f.to_dict().items() if m[0]+2*m[1]==w})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':d['names'],'weights':weights,
     'top_forms':{k:str(v) for k,v in tops.items()},'pairs':[]}
for a,b in [('E','J'),('E','R'),('E','S'),('E','L')]:
    f,g=polys[a],polys[b];common=tops[a].gcd(tops[b]);deficiency=common.degrees()[1]
    bound=weights[a]*g.degrees()[1]+weights[b]*f.degrees()[1]-2*f.degrees()[1]*g.degrees()[1]
    old=next(row for row in d['pairs'] if row['pair']==[a,b]);assert bound==old['generic_A_bound']
    print('PAIR',a,b,'weights',weights[a],weights[b],'top gcd Bdegree',deficiency,'bound',bound,'sharpened',bound-deficiency,'special',old['special_degree'],flush=True)
    out['pairs'].append({'pair':[a,b],'top_gcd':str(common),'top_gcd_Bdegree':int(deficiency),
                         'original_bound':int(bound),'corank_bound':int(bound-deficiency),'special_degree':old['special_degree']})
RR=[parse(next(q['special_resultant'] for q in d['pairs'] if q['pair']==['E',k]),two,['A','B']) for k in ['R','S']]
gg=RR[0].gcd(RR[1]);out['ER_ES_fibre_gcd']=str(gg)
print('ER/ES fibre projection common degree',gg.degrees()[0],flush=True)
payload=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(payload)<1900000
(H/'runs/stage10_leading_corank.json.gz').write_bytes(payload)
print('DONE',round(time.time()-start,3),flush=True)
