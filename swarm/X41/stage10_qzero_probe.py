# Last updated 2026-11-22 22:55 by X41 (Codex), structural assistant
"""Monitored modular full-source fibres at q=T=0; no characteristic-zero claim."""
import gzip,json,time,subprocess,resource,hashlib
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,Ordering,nmod_poly
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();p=65521
source=H/'runs/scaled_offsets_full10.json.gz';d=json.loads(gzip.decompress(source.read_bytes()));names=d['names']
c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);small=fmpq_mpoly_ctx.get(names[:5],ordering=Ordering.lex)
Q=nmod_poly([144,4484,-6408,1515],p);roots=Q.roots();residue_roots=list(roots);print('ROOTS',roots,flush=True)
extension=not roots
if extension:
    unit,factors=Q.factor();assert len(factors)==1 and factors[0][0].degree()==3 and factors[0][1]==1
    Q=Q*pow(int(Q[3]),-1,p);rt=nmod_poly([0,1],p);zt=(2*rt+6)*pow(3,-1,p)
    small=fmpq_mpoly_ctx.get(names[:5]+['t'],ordering=Ordering.lex);roots=[(0,1)]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'prime':p,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'qzero_r_cubic':[144,4484,-6408,1515],'rational_residue_roots':[[int(a),int(b)] for a,b in residue_roots],
 'scope':'CLAIM: full original weighted stage10 modular fibres. If the cubic is irreducible, its entire degree3 finite field is used; characteristic-zero lifting remains open.',
 'extension_degree':3 if extension else 1,'minimal_polynomial':[int(a) for a in Q.coeffs()] if extension else None,'fibres':[]}
for rv,multiplicity in roots:
    rv=int(rv);zv=(2*rv+6)*pow(3,-1,p)%p
    if extension:
        assert all(q.gcd(Q)==1 for q in [rt,zt,rt+8,rt+16,rt-2,rt-8])
    else:assert all(q%p for q in [rv,zv,rv+8,rv+16,rv-2,rv-8])
    tag='stage10_qzero_p'+str(p)+('_ext3' if extension else '_r'+str(rv));base=H/'runs'/tag;polys=[]
    for row in d['rows']:
        f=parse(row['polynomial'],c,names);terms={}
        for mon,co in f.to_dict().items():
            co=Fraction(str(co));assert co.denominator%p
            v=co.numerator*pow(co.denominator,-1,p)%p
            if extension:
                vv=(v*(rt**int(mon[5]))*(zt**int(mon[6])))%Q
                for k,a in enumerate(vv.coeffs()):
                    key=mon[:5]+(k,);terms[key]=(terms.get(key,0)+int(a))%p
            else:
                v=v*pow(rv,int(mon[5]),p)*pow(zv,int(mon[6]),p)%p
                terms[mon[:5]]=(terms.get(mon[:5],0)+v)%p
        polys.append(str(small.from_dict(terms)))
    path=Path(str(base)+'.sing');log=Path(str(base)+'.txt');cert=Path(str(base)+'.basis.sing')
    field='('+str(p)+',t)' if extension else str(p)
    minpoly='minpoly='+str(Q).replace('x','t')+';\n' if extension else ''
    code='// Last updated '+out['updated']+' by X41 (Codex)\nring rr='+field+',('+','.join(names[:5])+'),dp;\n'+minpoly+'short=0;option(redSB);\nideal II='+','.join(polys)+';\n'
    code+='ideal GG=std(II);\nprint("DIM "+string(dim(GG))+" VDIM "+string(vdim(GG)));\n'
    code+='print("RED_U "+string(reduce(U,GG)));print("RED_V "+string(reduce(V,GG)));print("RED_W "+string(reduce(W,GG)));\n'
    code+='write("'+str(cert)+'","// Last updated '+out['updated']+' by X41 (Codex)");\nwrite("'+str(cert)+'","ideal GG="+string(GG)+";");\nprint("DONE_FULL_SOURCE");quit;\n'
    path.write_text(code)
    with log.open('w') as fh:
        child=subprocess.Popen(['Singular','-q',str(path)],stdout=fh,stderr=subprocess.STDOUT);peak=0;limited=False;t0=time.time()
        while child.poll() is None:
            try:
                for ln in Path('/proc/'+str(child.pid)+'/status').read_text().splitlines():
                    if ln.startswith('VmRSS:'):peak=max(peak,int(ln.split()[1]))
            except FileNotFoundError:pass
            if peak>200000:
                child.terminate();child.wait();limited=True;break
            time.sleep(.1)
    record={'r':'t' if extension else rv,'z':'(2*t+6)/3' if extension else zv,'root_multiplicity':int(multiplicity),'seconds':time.time()-t0,'peak_rss_kb':peak,'log':log.name,'script':path.name,
            'status':'DEFERRED: soft200MB scheduling boundary, no mathematical conclusion' if limited else 'FINISHED'}
    if not limited:
        text=log.read_text();assert child.returncode==0 and 'DONE_FULL_SOURCE' in text and not any(s.lstrip().startswith(('?','// **','// ?')) for s in text.splitlines())
        record['output']=text;assert cert.stat().st_size<1900000
    out['fibres'].append(record);(H/'runs/stage10_qzero_probe.json').write_text(json.dumps(out,indent=2)+'\n')
    print(record,flush=True)
    if limited:break
print('DONE probe',round(time.time()-start,3),flush=True)
