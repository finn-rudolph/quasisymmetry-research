# Last updated 2026-11-22 22:33 by X41 (Codex), independent assistant
"""Independent full off-support source/factor/resultant provenance.
Exact Singular arithmetic only; no GB. Large norms may use the full budget.
"""
import argparse,json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('g_m16','g_m8','g_2','g_8'),required=True);args=ap.parse_args();line=args.line
    loaded=[read(n) for n in ['guard_rank_elim_'+line,'guard_plane_factors_'+line,'guard_off_support_'+line,'guard_refine_plane_'+line,'guard_refine_norm_'+line]]
    el,fac,old,extra,bounds=[d for d,path in loaded];prior=HERE/'runs/check_guard_curve_factor.json';pr=json.loads(prior.read_text());assert pr['passed'] and pr['sources'][files.ref(loaded[0][1])]==files.sha(loaded[0][1])
    polys=[];decl=[];checks=[];serial=0;norms=0
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def degreeA(text):return max((m.get('A',0) for c,m in parse_terms(text) if c),default=-1)
    common=add('Common',el['common_gcd']);actualcommon=add('FactorCommon',fac['common']);eq(common+'-'+actualcommon,'ACTUAL_NECESSARY_COMMON_SUPPORT')
    source=[add('Necessary',rec['polynomial']) for rec in el['necessary_polynomials']];quotients=[];factorlists=[]
    for i,rec in enumerate(fac['quotient_factorizations']):
        q=add('PlaneQuot',rec['quotient']);r=add('ActualPlane',el['B_resultants'][rec['index']]['polynomial']);eq(common+'*'+q+'-'+r,'ACTUAL_NECESSARY_PLANE_DIVISION_'+str(i));fs=[];terms=[]
        for text,e in rec['factors']:f=add('Factor',text);fs.append(f);terms.append(f+'^'+str(e))
        eq(q+'-('+rec['scalar']+'*'+'*'.join(terms)+')','EXACT_PLANE_FACTOR_PRODUCT_'+str(i));quotients.append(q);factorlists.append(fs)
    assert all(degreeA(text)>0 for text,e in fac['quotient_factorizations'][0]['factors'])
    assert [rec['first_factor_index'] for rec in old['branches']]==list(range(len(factorlists[0])))
    extrafactors=[]
    for i,rec in enumerate(extra['extra_resultants']):
        a,b=rec['pair'];raw=add('ExtraResultant',rec['resultant']);unit=add('ExtraUnit',rec['removed_z_unit']);q=add('ExtraQuot',rec['quotient']);eq('resultant('+source[a]+','+source[b]+',B)-'+raw,'ACTUAL_ADDITIONAL_NECESSARY_B_RESULTANT_'+str(i));eq(raw+'-'+unit+'*'+common+'*'+q,'EXACT_OFF_SUPPORT_DIVISION_'+str(i))
        terms0=parse_terms(rec['removed_z_unit']);assert len(terms0)==1 and terms0[0][0] and set(terms0[0][1])<={'z'}
        fs=[];terms=[]
        for text,e in rec['factors']:f=add('ExtraFactor',text);fs.append(f);terms.append(f+'^'+str(e))
        eq(q+'-('+rec['scalar']+'*'+'*'.join(terms)+')','EXACT_ADDITIONAL_FACTOR_PRODUCT_'+str(i));extrafactors.append(fs)
    oldboundnames=[]
    for i,rec in enumerate(old['branches']):
        F=factorlists[0][rec['first_factor_index']];actual=add('OldFirst',rec['first_factor']);eq(F+'-'+actual,'OLD_BRANCH_FIRST_FACTOR_'+str(i));j=rec['other_quotient_index'];rr=[]
        assert len(rec['factor_resultants'])==len(factorlists[j]),'Unaccounted parameter-only old factor requires explicit branch bookkeeping'
        for k,norm in enumerate(rec['factor_resultants']):
            G=factorlists[j][norm['other_factor_index']];actual=add('OldOther',norm['other_factor']);eq(G+'-'+actual,'OLD_BRANCH_OTHER_FACTOR_'+str(i)+'_'+str(k));R=add('OldNorm',norm['resultant']);eq('resultant('+F+','+G+',A)-'+R,'EXACT_OLD_BRANCH_NORM_'+str(i)+'_'+str(k));checks.append('if('+R+'==0){ERROR("ZERO_OLD_NORM");}print("OLD_BRANCH_NORM_OK '+str(i)+' '+str(k)+'");');rr.append(R);norms+=1
        oldboundnames.append('*'.join(rr))
    assert len(bounds['branches'])==len(old['branches'])
    for i,rec in enumerate(bounds['branches']):
        assert rec['first_factor_index']==old['branches'][i]['first_factor_index'];F=factorlists[0][rec['first_factor_index']];actual=add('NewFirst',rec['first_factor']);eq(F+'-'+actual,'NEW_BRANCH_FIRST_FACTOR_'+str(i));oldbound=add('StoredOldBound',rec['old_bound']);eq(oldbound+'-('+oldboundnames[i]+')','OLD_UNION_PARAMETER_BOUND_'+str(i));ei=rec['extra_index'];rr=[]
        assert rec['extra_pair']==extra['extra_resultants'][ei]['pair'];assert len(rec['new_factor_resultants'])==len(extrafactors[ei])
        for k,norm in enumerate(rec['new_factor_resultants']):
            G=extrafactors[ei][k];actual=add('NewOther',norm['factor']);eq(G+'-'+actual,'NEW_BRANCH_OTHER_FACTOR_'+str(i)+'_'+str(k));R=add('NewNorm',norm['resultant']);expression=G if degreeA(norm['factor'])==0 else 'resultant('+F+','+G+',A)';eq(expression+'-'+R,'EXACT_NEW_BRANCH_NORM_'+str(i)+'_'+str(k));checks.append('if('+R+'==0){ERROR("ZERO_NEW_NORM");}print("NEW_BRANCH_NORM_OK '+str(i)+' '+str(k)+'");');rr.append(R);norms+=1
        newbound=add('StoredNewBound',rec['new_bound']);eq(newbound+'-('+'*'.join(rr)+')','NEW_UNION_PARAMETER_BOUND_'+str(i));intersection=add('Intersection',rec['intersection']);gg='NormGcd'+str(i);checks.append('poly '+gg+'=gcd('+oldbound+','+newbound+');');eq(gg+'-leadcoef('+gg+')*'+intersection,'EXACT_INTERSECTION_OF_NECESSARY_PARAMETER_BOUNDS_'+str(i))
        par=bounds['parameter_factors'][i];actual=add('FinalBound',par['polynomial']);eq(actual+'-'+intersection,'FINAL_BOUND_BOOKKEEPING_'+str(i))
    checks+=['print("ALL_OFF_SUPPORT_FACTORS_NORMS_AND_PARAMETER_INTERSECTIONS_OK");print("GUARD_OFF_NORM_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_guard_off_norms_'+line);parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(A,B,z),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'GUARD_OFF_NORM_CERTIFICATE_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',line=line,large_norms=norms,additional_necessary_resultants=len(extra['extra_resultants']),sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(prior):files.sha(prior)},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Exact independent source-resultants, factor products, exhaustive off-support branches, all old/new large norms and their rational gcd intersections. Combined with the separately checked finite trees proves the off-support rank-drop exclusion.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('LINE',line,'PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
