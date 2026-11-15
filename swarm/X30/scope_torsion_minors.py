"""Exact augmented minors for the reduced all-eta torsion-only system.

The minors are necessary even where the two geometry columns lose rank.
Only powers of x,y and nonzero rational content are removed.
"""
import json,gzip,itertools,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
start=time.time();prefix='swarm/X30/runs/scope_torsion_minors'
d=json.loads(gzip.decompress(Path('swarm/X30/runs/scope_torsion_reduced_system.json.gz').read_bytes()))
old=d['term_variables'];A=fmpq_mpoly_ctx.get(old,ordering='lex');B=fmpq_mpoly_ctx.get(['x','y'],ordering='lex')
xi,yi,ki,ti=[old.index(v) for v in ['x','y','K2','T']];rows=[]
for rec in d['equations']:
    f=fmpq_mpoly(rec['equation'],A);parts=[{}, {}, {}]
    for m,c in zip(f.monoms(),f.coeffs()):
        assert m[ki]+m[ti]<=1
        part=0 if m[ki] else 1 if m[ti] else 2
        mm=(int(m[xi]),int(m[yi]));parts[part][mm]=parts[part].get(mm,fmpq(0))+c
    rows.append([B.from_dict(part) for part in parts])
records=[];equations=[]
for ids in itertools.combinations(range(6),3):
    determinant=B.constant(0)
    for perm in itertools.permutations(range(3)):
        inv=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
        term=B.constant((-1)**inv)
        for i,j in enumerate(perm):term*=rows[ids[i]][j]
        determinant+=term
    if not determinant:continue
    ex=min(m[0] for m in determinant.monoms());ey=min(m[1] for m in determinant.monoms())
    normalized=B.from_dict({(int(m[0])-ex,int(m[1])-ey):c for m,c in zip(determinant.monoms(),determinant.coeffs())})
    lcm=math.lcm(*(int(c.q) for c in normalized.coeffs()));integer=normalized*lcm
    content=math.gcd(*(abs(int(c.p)) for c in integer.coeffs()))
    if integer.coeffs()[0]<0:content=-content
    integer/=content
    records.append({'rows':list(ids),'removed_xy_powers':[int(ex),int(ey)],'rational_content':str(fmpq(content,lcm)),
                   'polynomial':str(integer),'terms':[[str(c),list(map(int,m))] for m,c in zip(integer.monoms(),integer.coeffs())]})
    equations.append(str(integer))
    print('minor',ids,'terms',len(integer),'bidegrees',max(m[0] for m in integer.monoms()),max(m[1] for m in integer.monoms()),flush=True)
meta={'source':'scope_torsion_reduced_system.json.gz','rows':[[str(v) for v in row] for row in rows],
      'variables':['sat','y','x'],'minors':records,'seconds':time.time()-start}
encoded=json.dumps(meta,separators=(',',':'));assert len(encoded)<2_000_000
Path(prefix+'.json').write_text(encoded)
equations.append('sat*x*y-1')
Path(prefix+'.ms').write_text('sat,y,x\n0\n'+',\n'.join(equations)+'\n')
Path(prefix+'.sing').write_text('ring r=0,(sat,y,x),dp;\nideal I='+',\n'.join(equations)+';\n')
print('MINORS EXACT EXPORT',len(records),'elapsed',time.time()-start,flush=True)
