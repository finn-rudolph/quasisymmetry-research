# Last updated 2026-11-22 20:29 by X41 (Codex), moving-family assistant
"""Exact kernel-direction and scalar-offset equations on a rank-two chart.

No saturation, solving, or background division in a necessary equation.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--rows',default='0,1');ap.add_argument('--tag',default='scaled_offset_scalar')
    args=ap.parse_args();indices=[int(t) for t in args.rows.split(',')];assert len(indices)==2
    assert args.tag.replace('_','').isalnum()
    start=time.time();module=HERE/'runs/scaled_offset_module_noprod.json.gz';shift=HERE/'runs/scaled_offsets_full.json.gz'
    d=json.loads(gzip.decompress(module.read_bytes()));s=json.loads(gzip.decompress(shift.read_bytes()))
    c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);A,B,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    old=fmpq_mpoly_ctx.get(s['names'],ordering=Ordering.lex)
    rows={v['id']:[parse(x,c,d['names']) for x in v['coefficients']] for v in d['linear_consequences']}
    a,b=rows['row_2'],rows['row_3']
    cross=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
    content=cross[0]
    for p in cross[1:]:content=content.gcd(p)
    assert not any(content.degrees()[j] for j in [0,1,3])
    unit,fac=content.factor();allowed=[r,z,r+8,r+16,r-2,r-8]
    assert all(any(not divmod(p,q)[1] for q in allowed) for p,e in fac)
    direction=[v/content for v in cross]
    assert not sum((x*y for x,y in zip(a,direction)),zero)
    assert not sum((x*y for x,y in zip(b,direction)),zero)
    third=sum((x*y for x,y in zip(rows['row_23'],direction)),zero)
    equations=[]
    for index in indices:
        row=s['rows'][index];f=parse(row['polynomial'],old,s['names']);groups={}
        for mon,co in f.to_dict().items():groups.setdefault(mon[:3],{})[mon[3:]]=co
        coeff=[zero,zero,zero]
        for ex,terms in groups.items():
            term=c.from_dict(terms)
            for v,e in zip(direction,ex):term*=v**e
            coeff[sum(ex)]+=term
        assert not coeff[0]
        common=coeff[1].gcd(coeff[2]);small=[v/common for v in coeff[1:]]
        factors=[]
        for label,poly in [('common',common),('linear',small[0]),('quadratic',small[1])]:
            unit,fac=poly.factor();check=c.constant(unit)
            for q,e in fac:check*=q**e
            assert check==poly
            factors.append({'name':label,'unit':str(unit),'factors':[[str(q),int(e)] for q,e in fac]})
            print('SCALAR',index,label,'terms',len(poly),'factors',[(len(q),int(e),list(map(int,q.degrees()))) for q,e in fac],flush=True)
        equations.append({'source_index':index,'labels':row['labels'],'linear':str(coeff[1]),'quadratic':str(coeff[2]),
                          'common':str(common),'primitive_linear':str(small[0]),'primitive_quadratic':str(small[1]),
                          'factorizations':factors,'warning':'The common factor is retained; it is NOT divided in the original necessary equation.'})
    # Its vanishing is necessary on the nonzero-offset chart; no converse.
    l0,q0=[parse(equations[0][k],c,d['names']) for k in ['primitive_linear','primitive_quadratic']]
    l1,q1=[parse(equations[1][k],c,d['names']) for k in ['primitive_linear','primitive_quadratic']]
    consistency=l0*q1-l1*q0
    unit,fac=consistency.factor();check=c.constant(unit)
    for q,e in fac:check*=q**e
    assert check==consistency
    print('CONSISTENCY primitive factors',[(len(q),int(e),list(map(int,q.degrees()))) for q,e in fac],flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [module,shift]},'names':d['names'],
         'direction':[str(p) for p in direction],'cross_removed_parameter_unit':str(content),
         'third_linear_pairing':str(third),'equations':equations,'primitive_consistency':str(consistency),
         'consistency_factorization':{'unit':str(unit),'factors':[[str(q),int(e)] for q,e in fac]},
         'scope':'On direction!=0 and rankL=2, offset=delta*direction. Nonzero offsets satisfy common_i*(li+delta*qi)=0. Primitive consistency is necessary ONLY when both retained common_i are nonzero.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(payload)<2000000,len(payload)
    (HERE/'runs'/(args.tag+'.json.gz')).write_bytes(payload)
    print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
