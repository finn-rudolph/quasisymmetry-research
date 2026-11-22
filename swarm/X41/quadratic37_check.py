# Last updated 2026-11-22 17:27 by X41 (Codex), moving-family assistant
"""Independent modular linear algebra for the two targeted quadratic exports."""
import gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import nmod_mat
HERE=Path(__file__).resolve().parent;P=37

def eliminate(A,track=False):
    B=[[int(x)%P for x in row] for row in A];ids=list(range(len(B)))
    T=[[int(i==j) for j in range(len(B))] for i in range(len(B))] if track else None
    piv=[];chosen=[];r=0
    for j in range(len(B[0])):
        k=next((k for k in range(r,len(B)) if B[k][j]),None)
        if k is None:continue
        B[r],B[k]=B[k],B[r];ids[r],ids[k]=ids[k],ids[r]
        if track:T[r],T[k]=T[k],T[r]
        inv=pow(B[r][j],-1,P);B[r]=[x*inv%P for x in B[r]]
        if track:T[r]=[x*inv%P for x in T[r]]
        for k in range(len(B)):
            if k!=r and B[k][j]:
                c=B[k][j];B[k]=[(x-c*y)%P for x,y in zip(B[k],B[r])]
                if track:T[k]=[(x-c*y)%P for x,y in zip(T[k],T[r])]
        piv.append(j);chosen.append(ids[r]);r+=1
        if r==len(B):break
    return {'rank':r,'rows':chosen,'columns':piv,'canonical':B[:r],'transform':T,'rref':B}

def flint_rank(A):return int(nmod_mat(len(A),len(A[0]),[x for r in A for x in r],P).rank())

def rank_record(A,label):
    z=eliminate(A);r=z['rank'];assert r==flint_rank(A)
    minor=[[A[i][j] for j in z['columns']] for i in z['rows']]
    det=int(nmod_mat(r,r,[x for row in minor for x in row],P).det());assert det
    return {'matrix':label,'rank':r,'minor_rows':z['rows'],'minor_columns':z['columns'],'minor_determinant':det}

def main():
    start=time.time();seed=json.loads((HERE/'runs/positive37_control.json').read_text());engines={}
    sources={}
    for engine in ['q','e']:
        parts={}
        for mode in ['full','h','g']:
            path=HERE/'runs'/f'quadratic37_{engine}_{mode}.json';parts[mode]=json.loads(path.read_text());sources[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
        f=parts['full'];assert parts['h']['labels']==f['labels']==parts['g']['labels']
        J=f['J'];Da=f['Da'];b=f['Q'];dh=[(x-y)%P for x,y in zip(parts['h']['curve_quadratic'],b)];dg=[(x-y)%P for x,y in zip(parts['g']['curve_quadratic'],b)]
        fixed=[j+d for j,d in zip(J,Da)];moving=[row+[h,g] for row,h,g in zip(fixed,dh,dg)];aug=[row+[q] for row,q in zip(moving,b)]
        matrices={'J':J,'J_Q':[j+[q] for j,q in zip(J,b)],'J_Da':fixed,'J_Da_Q':[r+[q] for r,q in zip(fixed,b)],'J_Da_Dhg':moving,'J_Da_Dhg_Q':aug}
        ranks=[rank_record(A,label) for label,A in matrices.items()]
        z=eliminate(moving,track=True);functional=None
        for lam in z['transform'][z['rank']:]:
            value=sum(x*y for x,y in zip(lam,b))%P
            if value:
                inv=pow(value,-1,P);lam=[x*inv%P for x in lam]
                assert all(sum(lam[i]*moving[i][j] for i in range(len(lam)))%P==0 for j in range(len(moving[0])))
                assert sum(x*y for x,y in zip(lam,b))%P==1
                functional={'coefficients':lam,'support':[(i,f['labels'][i],x) for i,x in enumerate(lam) if x],'value_on_Q':1};break
        print('ENGINE',engine,'ranks',[(r['matrix'],r['rank']) for r in ranks],'functional support',len(functional['support']) if functional else None,flush=True)
        engines[engine]={'labels':f['labels'],'ranks':ranks,'Dh':dh,'Dg':dg,'matrices':matrices,'cokernel_functional':functional,
                         'timings':{mode:{k:parts[mode][k] for k in ['elapsed_seconds','rss_kb','coefficient_count']} for mode in parts}}
    # Direct differentiation of the ORIGINAL J, independently from exporters.
    path=HERE/'prior/runs/J_L11.json.gz';d=json.loads(gzip.decompress(path.read_bytes()))
    names=d['names'];cols=d['cols'];par=['h0','g0']+d['avars'];coords=[seed['point'][n] for n in par]
    ix=[names.index(n) for n in par];order=[f'a{i}v' for i in range(2,8)]+['h0','g0'];orig=[];orig8=[];original_labels=[]
    for stage,label,row in d['rows']:
        jr=[];ds={n:0 for n in order+['a8v']}
        for col in cols:
            val=0
            for mon,text in row.get(col,{}).items():
                mm=list(map(int,mon.split(',')));m=[mm[i] for i in ix];c=Fraction(text);assert c.denominator%P
                base=c.numerator*pow(c.denominator,-1,P)%P
                for x,e in zip(coords,m):base=base*pow(x,e,P)%P
                val=(val+base)%P
                for n in ds:
                    k=par.index(n);ex=m[k]
                    if not ex:continue
                    dv=c.numerator*pow(c.denominator,-1,P)*ex*seed['normal'][col]%P
                    for j,(x,e) in enumerate(zip(coords,m)):dv=dv*pow(x,e-int(j==k),P)%P
                    ds[n]=(ds[n]+dv)%P
            jr.append(val)
        orig.append(jr+[ds[n] for n in order]);orig8.append(ds['a8v']);original_labels.append([stage,label])
    orig_rank=rank_record(orig,'original_J_Da_Dhg');orig8rank=rank_record([r+[c] for r,c in zip(orig,orig8)],'original_J_Da_Dhg_Da8')
    comparisons={}
    for label in ['J','J_Da','J_Da_Dhg','J_Da_Dhg_Q']:
        qa=engines['q']['matrices'][label];ea=engines['e']['matrices'][label]
        qcan=eliminate(qa)['canonical'];ecan=eliminate(ea)['canonical']
        assert qcan==ecan,('exporter rowspace disagreement',label)
        comparisons[label]={'canonical_equal':True,'stacked_rank':flint_rank(qa+ea)}
    assert eliminate(orig)['canonical']==eliminate(engines['q']['matrices']['J_Da_Dhg'])['canonical']
    comparisons['original_J_Da_Dhg']={'canonical_equal':True,'rank':orig_rank['rank'],'Da8_augmented_rank':orig8rank['rank']}
    # Planted zero obstruction column must lose the reported rank increase.
    for engine in engines:
        M=engines[engine]['matrices']['J_Da_Dhg'];N0=[r+[0] for r in M]
        assert flint_rank(N0)==eliminate(M)['rank']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','p':P,'source_sha256':sources,'original_J_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
         'exporter_source_sha256':{str(p.relative_to(HERE.parent.parent)):hashlib.sha256(p.read_bytes()).hexdigest()
                                  for p in [HERE.parent.parent/'swarm/M31/qexp.py',HERE.parent.parent/'swarm/M50/e50.py',HERE/'quadratic37_export.py']},
         'columns':cols,'moving_columns':order,'engines':engines,'original_matrix':orig,'original_Da8':orig8,'original_labels':original_labels,
         'original_rank_certificate':orig_rank,'original_Da8_rank_certificate':orig8rank,'rowspace_comparisons':comparisons,
         'negative_control':'Replacing Q by0 removes the augmentation rank increase in both exporters.',
         'scope':'Exact targeted mod37 quadratic arithmetic. Characteristic-zero local rigidity requires the written Hensel/local-scheme/minor lifting argument.',
         'elapsed_seconds':time.time()-start,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs/quadratic37_check.json';dest.write_text(json.dumps(out,indent=2)+'\n')
    print('COMPARISONS',comparisons,flush=True);print('DONE seconds',round(time.time()-start,3),'rss_kb',out['rss_kb'],'bytes',dest.stat().st_size,flush=True)

if __name__=='__main__':main()
