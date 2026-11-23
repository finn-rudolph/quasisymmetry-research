# Last updated 2026-11-22 23:12 by X41 (Codex), independent assistant
"""Independent Singular modular factorization and native subset-degree audit."""
import json,math,subprocess
from pathlib import Path
from rur_newton import read_checkpoint
from check_guard_on_exact import univ
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    source=HERE/'runs/rur_candidate_P.json.gz';certificate=HERE/'runs/rur_P_irreducibility.json.gz';P=read_checkpoint(source);cert=read_checkpoint(certificate);assert cert['source_sha256']==files.sha(source)
    cs=list(map(int,P['primitive_integer_coefficients']));n=len(cs)-1;assert n==806==cert['degree'] and math.gcd(*cs)==1
    possible=(1<<(n+1))-1;checks=[];partitions=[]
    for rec in cert['records']:
        assert rec['good'];p=rec['prime'];assert cs[-1]%p
        checks+=['ring R'+str(p)+'='+str(p)+',t,lp;short=0;poly Actual='+univ([c%p for c in cs],'t')+';poly Product='+str(rec['unit'])+';']
        checks+=['if(deg(Actual)!='+str(n)+' || deg(gcd(Actual,diff(Actual,t)))!=0){ERROR("BAD_PRIME_OR_NOT_SQUAREFREE");}']
        degrees=[]
        for i,fac in enumerate(rec['factors']):
            assert len(fac['coefficients'])-1==fac['degree'] and fac['coefficients'][-1]%p and fac['multiplicity']==1
            name='Factor'+str(i);checks.append('poly '+name+'='+univ(fac['coefficients'],'t')+';Product=Product*'+name+';')
            checks+=['list ff'+str(i)+'=factorize('+name+');int count'+str(i)+'=0;int j'+str(i)+';for(j'+str(i)+'=1;j'+str(i)+'<=size(ff'+str(i)+'[1]);j'+str(i)+'++){if(deg(ff'+str(i)+'[1][j'+str(i)+'])>0){count'+str(i)+'++;if(deg(ff'+str(i)+'[1][j'+str(i)+'])!='+str(fac['degree'])+' || ff'+str(i)+'[2][j'+str(i)+']!=1){ERROR("RETAINED_FACTOR_REDUCIBLE");}}}if(count'+str(i)+'!=1){ERROR("BAD_NONCONSTANT_FACTOR_COUNT");}']
            degrees.append(fac['degree'])
        assert sum(degrees)==n and sorted(degrees)==rec['degree_partition'];sums=1
        for degree in degrees:sums|=sums<<degree
        possible&=sums;remaining=[i for i in range(n+1) if possible>>i&1];assert remaining==rec['possible_Q_factor_degrees_after'];partitions.append({'prime':p,'degrees':sorted(degrees),'remaining_Q_factor_degrees':remaining})
        checks+=['if(Product!=Actual){ERROR("ACTUAL_P_FACTOR_PRODUCT");}if(Product+1==Actual){ERROR("FAULT_NOT_REJECTED");}print("INDEPENDENT_FACTORIZATION_'+str(p)+'_OK");']
    assert possible==1|(1<<n) and cert['irreducible_over_Q'];checks+=['print("RUR_P_IRREDUCIBILITY_COMPLETE FAULT_REJECTED");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_rur_irreducibility';script=Path(str(base)+'.sing');script.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'RUR_P_IRREDUCIBILITY_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',degree=n,partitions=partitions,sources={files.ref(p):files.sha(p) for p in [source,certificate]},artifacts=[files.pack(p) for p in [script,log]],scope='Irreducibility over Q of the explicit primitive degree806 polynomial only. Does not establish source membership, coordinate reconstruction, or total resonance completeness.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
