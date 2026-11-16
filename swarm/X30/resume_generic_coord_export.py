"""Guard-preserving generic coordinates on the separately covered y!=1 patch.

x=a*y/(y-1), w=b*(y-1), p=q/y^2,
h=H*y^hy*(y-1)^hs. Optional s=y-1 for polynomial coefficients.
No solver conclusion is made. Python must run through swarm/sw run X30.
"""
import argparse,gzip,hashlib,json,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--h-y',type=int,default=0);ap.add_argument('--h-s',type=int,default=0)
ap.add_argument('--shift-y',action='store_true');args=ap.parse_args();start=time.time();base=Path('swarm/X30/runs')
assert abs(args.h_y)<=3 and abs(args.h_s)<=3
source_path=base/'generic_h.json.gz';source=json.load(gzip.open(source_path,'rt'));O=fmpq_mpoly_ctx.get(source['variables'],ordering='lex')
last='s' if args.shift_y else 'y';names=['sat','H','q','b','a',last];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');sat,H,q,b,a,v=C.gens()
Y=v+1 if args.shift_y else v;S=Y-1
guards=[a,Y,S,1+(2-b)*S,2-b,1-b,a*(3*Y-2*b*S)-1]
tag=('s' if args.shift_y else 'y')+'_hy'+str(args.h_y).replace('-','m')+'_hs'+str(args.h_s).replace('-','m')
prefix='resume_generic_coord_'+tag;out=[];records=[]
for index,text in enumerate(source['equations'][:-1]):
    f=fmpq_mpoly(text,O);mon=list(zip(f.monoms(),f.coeffs()));assert all(m[0]==0 for m,c in mon)
    ey=[int(m[5]+m[4]-2*m[2]+args.h_y*m[1]) for m,c in mon]
    es=[int(m[3]-m[4]+args.h_s*m[1]) for m,c in mon]
    dy=max(0,-min(ey));ds=max(0,-min(es));yp=[Y**k for k in range(max(ey)+dy+1)];sp=[S**k for k in range(max(es)+ds+1)]
    g=C.constant(0)
    for (m,c),j,k in zip(mon,ey,es):
        g+=C.from_dict({(0,int(m[1]),int(m[2]),int(m[3]),int(m[4]),0):c})*yp[j+dy]*sp[k+ds]
    raw=g;removed=[]
    for unit in guards:
        k=0
        while g:
            z,r=divmod(g,unit)
            if r:break
            g=z;k+=1
        removed.append(k)
    assert g
    den=math.lcm(*(int(c.denominator) for c in g.coeffs()));content=math.gcd(*(abs(int(c*den)) for c in g.coeffs()));mult=C.constant(den)/C.constant(content)
    g*=mult;restored=g/mult
    for unit,k in zip(guards,removed):restored*=unit**k
    assert restored==raw
    rec={'row':index,'source_terms':len(f),'source_total_degree':int(f.total_degree()),'terms':len(g),'total_degree':int(g.total_degree()),
         'degrees':list(map(int,g.degrees())),'clear_y':dy,'clear_y_minus_one':ds,'removed_guards':removed,'rational_multiplier':str(mult)}
    out.append(str(g));records.append(rec);print('ROW',index,'terms',len(f),'->',len(g),'degree',rec['source_total_degree'],'->',rec['total_degree'],'clear',dy,ds,'seconds',time.time()-start,flush=True)
guard=C.constant(1)
for unit in guards:guard*=unit
out.append(str(sat*guard-1));text=','.join(names)+'\n0\n'+',\n'.join(out)+'\n'
assert '(' not in text and ')' not in text and len(text)<1900000
(base/(prefix+'.ms')).write_text(text)
record={'variables':names,'source':'generic_h.json.gz','source_sha256':hashlib.sha256(source_path.read_bytes()).hexdigest(),
        'substitution':{'x':'a*y/(y-1)','w':'b*(y-1)','p':'q/y^2','h':'H*y^'+str(args.h_y)+'*(y-1)^'+str(args.h_s),
                        'y':'s+1' if args.shift_y else 'y'},
        'guard_factors':list(map(str,guards)),'guard':str(guard),'rows':records,'equations':out,'bytes':len(text),'seconds':time.time()-start,
        'scope':'Equivalent to generic_h on its original guard and y!=1. The y=1 finite-formal branch is covered separately by the eta=+-1 result; this exporter alone does not remove it.',
        'evidence':'exact symbolic coordinate export, no ideal/field existence conclusion'}
blob=gzip.compress(json.dumps(record).encode(),mtime=0);assert len(blob)<1900000;(base/(prefix+'.json.gz')).write_bytes(blob)
print('EXPORTED',prefix,'bytes',len(text),'seconds',time.time()-start,flush=True)
