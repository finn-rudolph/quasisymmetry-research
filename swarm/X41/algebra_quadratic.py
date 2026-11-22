# Last updated 2026-11-22 15:52 by X41 (Codex)
"""All-orbit quadratic rank certificate on the degree-nine rational family.
Good-prime finite-algebra lifting is proved in structural_analysis.md.
Two independent exporters; never a point-sampling argument.
"""
import sys,json,hashlib,time
from pathlib import Path
from fractions import Fraction
from flint import fmpz_mod_poly_ctx,fmpz_mod_ctx,fq_default_ctx
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
sys.path.insert(0,str(ROOT/'swarm'/'M31'));import qexp
sys.path.insert(0,str(ROOT/'swarm'/'M50'));from e50 import Exporter,eliminate_cjets

def modq(x,p):
    z=Fraction(str(x));assert z.denominator%p,('BAD PRIME denominator',p)
    return z.numerator%p*pow(z.denominator%p,-1,p)%p

def rank_minor(M,K):
    B=[list(r) for r in M]; ids=list(range(len(B)));rr=[];cc=[];k=0
    for j in range(len(B[0])):
        z=next((i for i in range(k,len(B)) if not B[i][j].is_zero()),None)
        if z is None:continue
        B[k],B[z]=B[z],B[k];ids[k],ids[z]=ids[z],ids[k]
        inv=B[k][j].inverse();B[k]=[x*inv for x in B[k]]
        for i in range(k+1,len(B)):
            c=B[i][j]
            if not c.is_zero():B[i]=[x-c*y for x,y in zip(B[i],B[k])]
        rr.append(ids[k]);cc.append(j);k+=1
        if k==len(B):break
    return k,rr,cc

def extract(names,rows,normals,av,p):
    ix={n:i for i,n in enumerate(names)};ni=[ix[n] for n in normals]
    out=[]
    for st,lab,f in rows:
        terms=[]
        for mon,co in f.to_dict().items():
            nd=sum(mon[j] for j in ni)
            assert sum(mon)==nd+sum(mon[ix[n]] for n in av),(lab,'omitted variable')
            assert nd>=1,(lab,'nonzero symmetric row')
            if nd in (1,2):
                aa=tuple(mon[ix[n]] for n in av);xx=tuple(mon[j] for j in ni)
                assert sum(mon)==sum(aa)+sum(xx),(lab,'unexpected variable')
                terms.append((modq(co,p),aa,xx,nd))
        out.append((st,lab,terms))
    return out

def evaluate(rows,aval,v,K):
    J=[];D=[];b=[]
    for st,lab,terms in rows:
        jr=[K(0) for x in v];dr=[K(0) for x in aval];qq=K(0)
        for co,aa,xx,nd in terms:
            c=K(co)
            if nd==1:
                n=next(j for j,d in enumerate(xx) if d)
                ba=c
                for a,d in zip(aval,aa):
                    if d:ba*=a**d
                jr[n]+=ba
                for k,d in enumerate(aa):
                    if not d:continue
                    z=c*K(d)*v[n]
                    for j,(a,e) in enumerate(zip(aval,aa)):
                        if e-(j==k):z*=a**(e-(j==k))
                    dr[k]+=z
            else:
                for a,d in zip(aval,aa):
                    if d:c*=a**d
                for x,d in zip(v,xx):
                    if d:c*=x**d
                qq+=c
        assert sum((c*x for c,x in zip(jr,v)),K(0)).is_zero(),'Jv nonzero'
        J.append(jr);D.append(dr);b.append(qq)
    return J,D,b

def main():
    p=int(sys.argv[1]) if len(sys.argv)>1 else 65521
    path=HERE/'runs'/'shape_1_6.json';d=json.loads(path.read_text())
    print('shape sha256',hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    Rp=fmpz_mod_poly_ctx(fmpz_mod_ctx(p));P=Rp([modq(x,p) for x in d['polynomial']])
    assert P.degree()==9 and P.gcd(P.derivative()).degree()==0
    # Validate all denominators before any field computation.
    vals={n:[modq(c,p) for c in cs] for n,cs in d['variables'].items()}
    normals=d['normal'];nv={n:[modq(c,p) for c in cs] for n,cs in normals.items()}
    cols=['s0']+[f's{i}v' for i in range(1,7)]+[f'nr{i}' for i in range(2,8)]+[f'ni{i}' for i in range(2,8)]
    av=[f'a{i}v' for i in range(2,8)]
    assert all(n in nv for n in cols)
    t=time.time();Q=qexp.QEng(10,'1','6','sym',verbose=False)
    for w in range(5,11):Q.solve_stage(w)
    qt=extract(Q.names,Q.conditions,cols,av,p)
    E=Exporter(10,line=((1,6,0),(0,0,1)),p=p,verbose=False);raw=E.raw();conds,elog=eliminate_cjets(E,raw,verbose=False)
    erows=[(w,lab,f) for w in sorted(conds) for lab,f in conds[w]]
    en=['t' if x=='s0' else x for x in cols];et=extract(E.names,erows,en,av,p)
    print('two exporters built seconds',round(time.time()-t,3),flush=True)
    cert=[];total=0
    for phi,mult in P.factor()[1]:
        assert mult==1
        K=fq_default_ctx(modulus=phi)
        def ev(cs):return K([int(c) for c in (Rp(cs)%phi).coeffs()])
        aa=[ev(vals.get(a,[0])) for a in av];vv=[ev(nv[n]) for n in cols]
        J,D,b=evaluate(qt,aa,vv,K);EJ,ED,Eb=evaluate(et,aa,vv,K)
        M=[x+y for x,y in zip(J,D)];N=[x+[z] for x,z in zip(M,b)]
        EM=[x+y for x,y in zip(EJ,ED)];EN=[x+[z] for x,z in zip(EM,Eb)]
        results=[rank_minor(A,K) for A in (J,M,N,EJ,EM,EN,N+EN)]
        ranks=[a[0] for a in results]
        assert ranks==[18,23,24,18,23,24,24],ranks
        out={'factor':[int(c) for c in phi.coeffs()],'degree':phi.degree(),'ranks':ranks,'minors':[]}
        for label,z in zip(['J','J_Da','J_Da_Q'],results[:3]):
            out['minors'].append({'matrix':label,'rows':z[1],'cols':z[2]})
        qi=[i for i,(st,lab,terms) in enumerate(qt) if st<=9]
        ei=[i for i,(st,lab,terms) in enumerate(et) if st<=9]
        stage9=[rank_minor([A[i] for i in inds],K)[0] for A,inds in ((J,qi),(M,qi),(N,qi),(EJ,ei),(EM,ei),(EN,ei))]
        assert stage9[:3]==stage9[3:]
        out['stage9_ranks']=stage9
        print('stage9 ranks',stage9,flush=True)
        cert.append(out);total+=phi.degree()
        print('factor degree',phi.degree(),'ranks',ranks,'CHECKED',flush=True)
    assert total==9
    dest=HERE/'runs'/f'algebra_quadratic_p{p}.json'
    dest.write_text(json.dumps({'p':p,'shape_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'normal_cols':cols,'a_cols':av,'q_rows':[(s,l) for s,l,f in qt],'e_rows':[(s,l) for s,l,f in et],'orbits':cert},indent=2)+'\n')
    print('ALL NINE roots covered; good denominators; certificate',hashlib.sha256(dest.read_bytes()).hexdigest(),'seconds',round(time.time()-t,3),flush=True)
if __name__=='__main__':main()
