# Last updated 2026-11-22 17:15 by X41 (Codex), parameter-input assistant
"""Bounded exact test: are the conditional minors low-degree gradient combinations?"""
import gzip,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mat,fmpq_mpoly_ctx,Ordering
from schur import parse_generic

HERE=Path(__file__).resolve().parent


def main():
    start=time.monotonic();data=json.loads(gzip.decompress((HERE/'runs'/'conditional_derivative_probe.json.gz').read_bytes()))
    names=data['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    parse=lambda s:parse_generic(s,ctx,names)
    generators=[parse(data['derivatives'][n]) for n in ('A','r','z')]+[parse(data['P'])]
    targets=list(map(parse,data['targets']));records=[]
    for degree in (0,1,2):
        monomials=[]
        for ex in itertools.product(range(degree+1),repeat=3):
            if sum(ex)<=degree:monomials.append((ex[0],0,ex[1],ex[2]))
        columns=[];labels=[]
        for i,g in enumerate(generators):
            for mon in monomials:
                columns.append((g*ctx.from_dict({mon:fmpq(1)})).to_dict());labels.append((i,mon))
        cols=columns+[t.to_dict() for t in targets]
        support=sorted({m for c in cols for m in c})
        mat=fmpq_mat([[c.get(m,0) for c in cols] for m in support])
        print('DEGREE',degree,'SHAPE',mat.nrows(),mat.ncols(),'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        rref,rank=mat.rref();n=len(columns);pivots=[]
        for i in range(rank):pivots.append(next(j for j in range(rref.ncols()) if rref[i,j]))
        rank_sources=sum(p<n for p in pivots);consistent=rank==rank_sources
        rec={'degree':degree,'rows':len(support),'unknowns':n,'rank_sources':rank_sources,'rank_augmented':rank,'both_targets_representable':consistent}
        records.append(rec);print('RESULT',rec,'SECONDS',round(time.monotonic()-start,3),flush=True)
        if consistent:
            solutions=[]
            for target in range(2):
                answer=[fmpq(0)]*n
                for i,pivot in enumerate(pivots):answer[pivot]=rref[i,n+target]
                check=ctx.constant(0)
                coefs=[ctx.constant(0) for _ in generators]
                for c,(index,mon) in zip(answer,labels):coefs[index]+=ctx.from_dict({mon:c})
                for c,g in zip(coefs,generators):check+=c*g
                assert check==targets[target];solutions.append(list(map(str,coefs)))
            rec['verified_solutions']=solutions;break
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','records':records,'scope':'Only polynomial coefficients of bounded TOTAL degree in A,r,z; failure does not rule out rational or higher-degree gradient identities.'}
    (HERE/'runs'/'conditional_gradient_test.json').write_text(json.dumps(out,indent=2)+'\n')
    print('DONE MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'SECONDS',round(time.monotonic()-start,3),flush=True)


if __name__=='__main__':main()
