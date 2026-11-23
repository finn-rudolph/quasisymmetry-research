# Last updated 2026-11-22 22:40 by X41 (Codex), independent assistant
"""Independent polynomial row-operation trace for necessary B-free modules."""
import argparse,json,subprocess
from pathlib import Path
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--kind',choices=('base','prolong','local','profile'),required=True);args=ap.parse_args();kind=args.kind
    tags={'base':'scaled_offset_bmodule','prolong':'scaled_offset_bmodule_prolong1','local':'scaled_offset_bmodule_local','profile':'scaled_offset_bmodule_profile74'}
    loaded=[read(tags[kind]),read('scaled_offset_module_cubic'),read('scaled_offset_T'),read('scaled_offset_A18')];data,source,tdata,adata=[d for d,path in loaded]
    assert data['source_sha256']==files.sha(loaded[1][1]);prior=HERE/'runs/check_scaled_offset_module_cubic.json';pr=json.loads(prior.read_text());assert pr['passed'] and pr['sources'][files.ref(loaded[1][1])]==files.sha(loaded[1][1])
    previous=None
    if kind!='base':
        previous,pp=read('scaled_offset_bmodule');loaded.append((previous,pp));oldcheck=HERE/'runs/check_bfree_sources_base.json';op=json.loads(oldcheck.read_text());assert op['passed'] and op['sources'][files.ref(pp)]==files.sha(pp)
    polys=[];decl=[];checks=[];serial=0;unitcount=0
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    T=add('ActualT',tdata['T']);D=add('ActualD',adata['A18_leading']);N=add('ActualN',adata['A18_constant']);decl.append('poly ActualE='+D+'*A+'+N+';')
    if kind in ('local','profile'):
        assert len(data['additional_localization_guards'])==4
        for text,expected in zip(data['additional_localization_guards'],[T,'ActualE','7*r+z-24','r-3']):g=add('DeclaredGuard',text);eq(g+'-('+expected+')','EXACT_LOCALIZATION_GUARD')
    def unit(text):
        nonlocal unitcount
        u=add('RemovedUnit',text);checks.append('assertUnit('+u+');');unitcount+=1;return u
    matrix={rec['id']:[add('OriginalCoefficient',s) for s in rec['coefficients']] for rec in source['linear_consequences']};state={};width=len(data['columns']);assert width%3==0;maxB=width//3-1
    prevrows={rec['id']:rec['coefficients'] for rec in previous['B_free_linear_rows']} if previous else {}
    for rec in data['initial']:
        row=[add('InitialCoefficient',s) for s in rec['coefficients']];assert len(row)==width;state[rec['id']]=row
        if 'source_B_free_row'in rec:
            assert previous and rec['source_sha256']==files.sha(loaded[-1][1]);old=[add('PreviousBfree',s) for s in prevrows[rec['source_B_free_row']]];power=rec['B_power'];u=unit(rec.get('initial_removed_chart_unit','1'))
        else:old=matrix[rec.get('source_linear_row',rec['id'])];power=rec.get('source_B_power',0);u='1'
        for j in range(3):eq(u+'*('+'+'.join(row[3*k+j]+'*B^'+str(maxB-k) for k in range(maxB+1))+')-B^'+str(power)+'*'+old[j],'ACTUAL_INITIAL_B_MULTIPLE_'+rec['id']+'_'+str(j))
    pivots={rec['id']:rec for rec in data['pivots']};seen=set()
    for i,rec in enumerate(data['steps']):
        rowid,pivot=rec['row'],rec['pivot'];assert rowid in state and pivot in state;old=state[rowid];prow=state[pivot]
        if pivot not in seen:
            snapshot=pivots[pivot];assert snapshot['column']==rec['column']
            for j,text in enumerate(snapshot['coefficients']):value=add('PivotSnapshot',text);eq(value+'-'+prow[j],'ACTUAL_PIVOT_SNAPSHOT_'+str(i)+'_'+str(j))
            seen.add(pivot)
        m,s=[add('Multiplier',t) for t in rec['multipliers']];u=unit(rec['removed_parameter_unit']);after=[add('After',t) for t in rec['row_after']];assert len(after)==width
        for j in range(width):eq(m+'*'+old[j]+'-'+s+'*'+prow[j]+'-'+u+'*'+after[j],'EXACT_NECESSARY_ROW_OPERATION_'+str(i)+'_'+str(j))
        eq(after[rec['column']],'ELIMINATED_B_COEFFICIENT_'+str(i));state[rowid]=after
    for i,rec in enumerate(data['B_free_linear_rows']):
        actual=state[rec['id']]
        for j in range(width-3):eq(actual[j],'CLAIMED_B_FREE_NONCONSTANT_ZERO_'+str(i)+'_'+str(j))
        for j,text in enumerate(rec['coefficients']):value=add('FinalBfree',text);eq(value+'-'+actual[-3+j],'ACTUAL_FINAL_B_FREE_ROW_'+str(i)+'_'+str(j))
    checks+=['print("ALL_ORIGINAL_B_MULTIPLES_AND_POLYNOMIAL_ROW_IDENTITIES_OK");print("ALL_REMOVED_CONTENTS_ARE_DECLARED_CHART_UNITS");print("BFREE_SOURCE_CERTIFICATE_COMPLETE");quit;']
    allowed='r,z,r+8,r+16,r-2,r-8'+(','+T+',ActualE,7*r+z-24,r-3' if kind in ('local','profile') else '')
    proc='proc assertUnit(poly f){if(f==0){ERROR("ZERO_ROW_UNIT");}list factors='+allowed+';int k;ideal divs;for(k=1;k<=size(factors);k++){divs=factors[k];attrib(divs,"isSB",1);while(deg(f)>0 && reduce(f,divs)==0){f=f/factors[k];}}if(deg(f)!=0 || f==0){ERROR("UNLISTED_PIVOT_OR_BACKGROUND_DIVISION");}}'
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_bfree_sources_'+kind);parts=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(A,B,r,z),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+[proc]+checks)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'BFREE_SOURCE_CERTIFICATE_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',kind=kind,original_rows=len(data['initial']),row_operations=len(data['steps']),B_free_rows=len(data['B_free_linear_rows']),removed_units=unitcount,sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(prior):files.sha(prior)},artifacts=[files.pack(path) for path in parts+[script,log]],scope='Independent original source B-coefficient/multiple reconstruction, every polynomial row identity, pivot snapshot, all declared-unit divisions and all final B-free rows. No pivot is inverted without a checked localization unit.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('KIND',kind,'PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
