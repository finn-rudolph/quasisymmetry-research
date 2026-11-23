# Last updated 2026-11-22 21:09 by X41 (Codex), moving-family assistant
"""Small exact-support Macaulay calibration for the T-branch scalar chart.

Full parameter polynomial supports are retained; finite-field ranks are
calibrations at the explicitly listed points, not parameter statements.
"""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def rref(matrix,p):
    out=[row[:] for row in matrix];pivots=[];at=0
    if not out:return out,pivots
    for j in range(len(out[0])):
        k=next((k for k in range(at,len(out)) if out[k][j]%p),None)
        if k is None:continue
        out[at],out[k]=out[k],out[at];inv=pow(out[at][j],-1,p);out[at]=[v*inv%p for v in out[at]]
        for k in range(len(out)):
            if k!=at and out[k][j]%p:
                co=out[k][j];out[k]=[(a-co*b)%p for a,b in zip(out[k],out[at])]
        pivots.append(j);at+=1
        if at==len(out):break
    return out,pivots

def main():
    start=time.time();mp=HERE/'runs/scaled_offset_T_compact.json.gz';model=json.loads(gzip.decompress(mp.read_bytes()))
    c=fmpq_mpoly_ctx.get(model['names'],ordering=Ordering.lex);pc=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex)
    P=parse(model['P'],c,model['names']);sources={mp.name:hashlib.sha256(mp.read_bytes()).hexdigest()};reports=[]
    for form in ['raw','reduced']:
        gens=[]
        def append(label,coeffs,drop=0):
            terms={}
            for j,f in enumerate(coeffs):
                for m,co in f.to_dict().items():terms.setdefault((int(m[0]),j-drop),{})[m[1:]]=co
            assert all(j>=0 for i,j in terms)
            gens.append({'label':label,'terms':{ex:pc.from_dict(v) for ex,v in terms.items()}})
        append('P',[P])
        for row in [0,4,7]:
            if form=='raw':
                path=HERE/'runs'/f'scaled_offset_T_compact_row{row}.json.gz';d=json.loads(gzip.decompress(path.read_bytes()))
                coeffs=[parse(s,c,model['names']) for s in d['delta_coefficients']]
            else:
                path=HERE/'runs'/f'scaled_offset_T_reduced_row{row}.json.gz';d=json.loads(gzip.decompress(path.read_bytes()))
                parsed=[(parse(v['multiplier'],c,model['names']),parse(v['remainder'],c,model['names'])) for v in d['coefficients']]
                largest=max((M for M,R in parsed),key=lambda M:M.total_degree())
                coeffs=[largest/M*R for M,R in parsed]
            sources[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
            append('row'+str(row),coeffs,1 if row==0 else 0)
        bounds=[(8,3),(7,4),(9,3),(8,4),(10,3),(9,4),(10,4)] if form=='raw' else [(3,3),(4,3),(4,4),(5,3),(5,4),(6,4),(6,5)]
        attempts=[];chosen=None
        def evaluate(co,rv,zv,p):
            total=0
            for m,q in co.to_dict().items():total=(total+int(q.p)*pow(int(q.q),-1,p)*pow(rv,int(m[0]),p)*pow(zv,int(m[1]),p))%p
            return total
        for maxb,maxd in bounds:
            descriptors=[];rows=[];columns=set()
            for gi,gen in enumerate(gens):
                bg=max(ex[0] for ex in gen['terms']);dg=max(ex[1] for ex in gen['terms'])
                for bi in range(maxb-bg+1):
                    for di in range(maxd-dg+1):
                        row={(b+bi,dd+di):co for (b,dd),co in gen['terms'].items()}
                        descriptors.append({'generator':gi,'multiplier':[bi,di]});rows.append(row);columns.update(row)
            columns=sorted(columns|{(0,0)},key=lambda ex:(sum(ex),ex[1],ex[0]));ci={v:i for i,v in enumerate(columns)}
            def matrix_at(rv,zv,p):
                cache={str(co):evaluate(co,rv,zv,p) for gen in gens for co in gen['terms'].values()}
                return [[cache[str(row[col])] if col in row else 0 for col in columns] for row in rows]
            matrix=matrix_at(6,1,65521);_,piv=rref(matrix,65521);unit=[int(col==(0,0)) for col in columns]
            _,aug=rref(matrix+[unit],65521);attempt={'bounds':[maxb,maxd],'rows':len(rows),'columns':len(columns),'rank':len(piv),'constant_in_span':len(aug)==len(piv)}
            attempts.append(attempt);print('SUPPORT',form,attempt,flush=True)
            if len(piv)==len(columns):
                checks=[]
                for rv,zv,p in [(6,1,65521),(6,1,65519),(5,2,65521),(5,2,65519)]:
                    mat=matrix_at(rv,zv,p);_,selected=rref([list(v) for v in zip(*mat)],p)
                    checks.append({'r':rv,'z':zv,'p':p,'rank':len(selected),'selected_rows':selected})
                keys=[(gi,ex[0],ex[1]) for gi,gen in enumerate(gens) for ex in gen['terms']]
                key_index={key:i for i,key in enumerate(keys)}
                entries=[]
                for desc in descriptors:
                    bi,di=desc['multiplier'];gi=desc['generator']
                    entries.append([key_index.get((gi,col[0]-bi,col[1]-di),-1) for col in columns])
                chosen={'bounds':[maxb,maxd],'columns':columns,'row_descriptors':descriptors,'checks':checks,
                        'coefficient_keys':keys,'entry_ids':entries,
                        'entry_schema':'-1 means zero; other entries index coefficient_keys=(generator_index,b_power,delta_power), looked up in generators.coefficients.'}
                print('CHOSEN',form,'checks',[(v['r'],v['z'],v['p'],v['rank']) for v in checks],flush=True);break
        reports.append({'form':form,'generators':[{'label':v['label'],'coefficients':[[list(ex),str(co)] for ex,co in v['terms'].items()]} for v in gens],
                        'attempts':attempts,'chosen_matrix':chosen,'extra_guard':'P_leading_coefficient' if form=='reduced' else None})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)','source_sha256':sources,
         'parameter_names':['r','z'],'reports':reports,'scope':'Finite-field support/rank calibration only. Exact full-support polynomial matrices retained for later determinant certificates; no parameter finiteness inferred.'}
    artifact=save_payload('scaled_offset_T_macaulay_probe',out)
    print('DONE artifact',artifact,'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
