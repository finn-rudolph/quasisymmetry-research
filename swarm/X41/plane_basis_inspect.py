# Last updated 2026-11-22 20:05 by X41 (Codex), independent assistant
"""Read returned modular plane bases; inspect exact leading ideals, no solver."""
import hashlib,json,subprocess,time
from pathlib import Path
from qslib.msolve import read_answer,parse_polynomial,vdim

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def main():
    start=time.monotonic();reports=[];answers={}
    for model in ('regular','candidate'):
        for prime in (65521,65519):
            p=ROOT/'rounds'/'R10'/'cluster_out'/('X41_sigma11_'+model+'_plane')/(model+'11_p'+str(prime)+'.answer.txt')
            a=read_answer(p,mode='g2');assert a.ok and a.status=='basis' and a.char==prime
            assert a.variables==('zinv','a2v','a3v','h0','g0') and a.eliminated==3
            elimination=a.elimination_ideal();lm=a.leading_monomials();n=len(elimination)
            assert all(g in a.basis[:n] for g in elimination)
            parsed=[parse_polynomial(g,a.variables) for g in a.basis]
            statistics=[{'index':i,'terms':len(g),'total_degree':max(map(sum,g)),
                'leading_monomial':lm[i],'variables':[name for j,name in enumerate(a.variables) if any(m[j] for m in g)]} for i,g in enumerate(parsed)]
            report={'model':model,'prime':prime,'source':str(p.relative_to(ROOT)),'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
              'variables':list(a.variables),'order':a.order,'eliminated':a.eliminated,'basis_size':len(a.basis),
              'elimination_basis_size':n,'full_vdim':a.vdim(),'parameter_vdim':vdim(lm[:n],a.variables[3:]),
              'leading_monomials':list(lm),'statistics':statistics}
            reports.append(report);answers[(model,prime)]=a
            print('BASIS',model,prime,'SIZE',len(a.basis),'PARAMETER_ROWS',n,'FULL_VDIM',report['full_vdim'],'PARAMETER_VDIM',report['parameter_vdim'],flush=True)
            print('PARAMETER_LEADING_MONOMIALS',list(lm[:n]),flush=True)
            print('OTHER_ROWS',statistics[n:],flush=True)
    comparisons=[]
    for prime in (65521,65519):
        reg,cand=answers[('regular',prime)],answers[('candidate',prime)]
        nozinv=lambda a:tuple(g for g in a.basis if 'zinv' not in g)
        comparison={'prime':prime,'parameter_bases_identical':reg.elimination_ideal()==cand.elimination_ideal(),
          'all_rows_without_zinv_identical':nozinv(reg)==nozinv(cand)}
        comparisons.append(comparison);print('MODEL_COMPARISON',comparison,flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','reports':reports,'comparisons':comparisons,
       'cross_prime_leading_ideals_equal':answers[('regular',65521)].leading_monomials()==answers[('regular',65519)].leading_monomials(),
       'scope':'Exact parsing and leading-ideal combinatorics of returned finite-field bases; not yet independent GB or ideal-inclusion verification. No characteristic-zero degree claim.'}
    (HERE/'runs'/'plane_basis_inspect.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE SECONDS',round(time.monotonic()-start,3),flush=True)

if __name__=='__main__':main()
