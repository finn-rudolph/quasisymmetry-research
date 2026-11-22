# Last updated 2026-11-22 17:10 by X41 (Codex), parameter-input assistant
"""Light exact row combinations for the scaled conditional four-core.
No Groebner solver. Every output records its identity and any divided content.
"""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive

HERE=Path(__file__).resolve().parent


def main():
    start=time.monotonic();path=HERE/'runs'/'scaled_conditional.json';data=json.loads(path.read_text())
    names=data['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    A,B,r,z=ctx.gens();zero=ctx.constant(0)
    parse=lambda s:parse_generic(s,ctx,names)
    def locate(label):
        selected=[row for row in data['rows'] if any(lab==label for stage,lab in row['labels'])]
        assert len(selected)==1
        return parse(selected[0]['poly'])
    F,G,H1,H2=[locate(lab) for lab in ('D[0,0,5]','D[3,0,3]','D[0,0,7]','D[6,0,1]')]
    def coefficients(f,index):
        out={}
        for mon,co in f.to_dict().items():
            key=list(mon);power=int(key[index]);key[index]=0
            out.setdefault(power,{})[tuple(key)]=co
        return {e:ctx.from_dict(terms) for e,terms in out.items()}
    def report(label,f):
        ds=list(map(int,f.degrees())) if f else [-1]*4
        print(label,'TERMS',len(f),'DEGREES',dict(zip(names,ds)),flush=True)
    report('F',F);report('G',G);report('H1',H1);report('H2',H2)
    for name,f in [('F',F),('G',G),('H1',H1),('H2',H2)]:
        for var,index in [('B',1),('z',3)]:
            cf=coefficients(f,index);top=max(cf);lead=cf[top]
            co,fac=lead.factor()
            print(name,'LEAD_'+var,'DEGREE',top,'CONTENT',co,'FACTORS',[(str(v),int(e)) for v,e in fac],flush=True)
    out={'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'names':names,
         'core':dict(zip(('F','G','H1','H2'),map(str,(F,G,H1,H2)))),'combinations':[]}
    h1=coefficients(H1,1);h2=coefficients(H2,1)
    common=h1[3].gcd(h2[3]);m1=h2[3]/common;m2=h1[3]/common
    difference=m1*H1-m2*H2;assert not difference or difference.degrees()[1]<=2
    out['B3_cancel']={'H1_multiplier':str(m1),'H2_multiplier':str(m2),'polynomial':str(difference)}
    report('B3_CANCEL',difference)
    # Pseudo-divide each other generator by F in B, keeping every identity.
    fc=coefficients(F,1);leading=fc[2];assert leading==-4608*(r+6)
    lines=[]
    for name,f in [('G',G),('H1',H1),('H2',H2),('difference',difference)]:
        rem=f;mult=ctx.constant(1);quot=zero
        while rem and rem.degrees()[1]>=2:
            degree=int(rem.degrees()[1]);lc=coefficients(rem,1)[degree]
            rem=leading*rem-lc*B**(degree-2)*F
            quot=leading*quot+lc*B**(degree-2);mult*=leading
        assert mult*f==quot*F+rem
        # Remove rational content only; record exact scalar for later replay.
        scaled=primitive(rem);scalar=rem/scaled if rem else ctx.constant(1)
        assert scalar.is_constant()
        cc=coefficients(scaled,1);u=cc.get(1,zero);v=cc.get(0,zero)
        item={'name':name,'multiplier':str(mult),'quotient':str(quot),'scalar':str(scalar),
              'remainder':str(scaled),'u':str(u),'v':str(v)}
        lines.append((name,u,v));out['combinations'].append(item)
        report('LINEAR_B_'+name,scaled)
    minors=[]
    for i,(ni,ui,vi) in enumerate(lines):
        for nj,uj,vj in lines[i+1:]:
            p=ui*vj-uj*vi
            if not p:continue
            p0=primitive(p);scalar=p/p0;assert scalar.is_constant()
            minors.append({'pair':[ni,nj],'polynomial':str(p0),'scalar':str(scalar)})
            report('MINOR_'+ni+'_'+nj,p0)
    out['minors']=minors
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out['updated']=stamp+' by X41 (Codex)'
    out['scope']='Necessary polynomial consequences of the conditional four-core; pseudo-division is reversible after inverting r+6. No parameter or background polynomial content divided out.'
    target=HERE/'runs'/'conditional_structure.json.gz'
    raw=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
    assert len(raw)<1900000;target.write_bytes(raw)
    print('SAVED',target.name,'BYTES',len(raw),'SECONDS',round(time.monotonic()-start,3),
      'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'SHA256',hashlib.sha256(raw).hexdigest(),flush=True)


if __name__=='__main__':main()
