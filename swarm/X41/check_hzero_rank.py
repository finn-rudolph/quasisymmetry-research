# Last updated 2026-11-22 20:12 by X41 (Codex), independent assistant
"""Independent unconditional h=0 offset/rank-container replay, no GB.
Starts with all37 original reduced rows, checks every invertible offset change,
the tau-unit row-operation trace, all minors and resultant containers/refinement.
"""
import gzip,json,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded
from audit_runtime import run
import affine_gb as files

HERE=Path(__file__).resolve().parent
def load(name):
    path=HERE/'runs'/(name+'.json.gz');return json.loads(gzip.decompress(path.read_bytes())),path
def unit(text):
    terms=parse_terms(text);assert len(terms)==1 and terms[0][0] and set(terms[0][1])<={'tau'}
def leading_scalar(coefficients,names):
    for p in coefficients:
        ts=parse_terms(p)
        if ts:return max(ts,key=lambda t:tuple(t[1].get(n,0) for n in names))[0]
    raise ValueError('zero linear row')

def main():
    keys=['hzero_affine_probe','hzero_offsets','hzero_offset_module','hzero_offset_factors','hzero_rank_locus','hzero_rank_elim','hzero_rank_container','hzero_rank_refine']
    loaded=[load(k) for k in keys];d,o,m,f,l,e,c,r=[x[0] for x in loaded];paths=[x[1] for x in loaded]
    guard,gpath=load('guard11_hzero');paths.append(gpath)
    assert o['source_sha256']==files.sha(paths[0]) and d['source_sha256']==files.sha(gpath)
    original=HERE/'prior'/'runs'/'J_L11.json.gz';assert guard['source_sha256']==files.sha(original)
    assert guard['normalization']=='v_s0=1' and len(d['rows'])==len(o['rows'])==37
    for s in d['normalizations']:unit(s)
    for p in d['pivots']:unit(p['coefficient'])
    for name,row in guard['pivots']:unit(row['r'][name])
    assert all(p['variable'] in ('a4v','a5v','a6v','a7v') for p in d['pivots'])
    assert len(d['pivots'])==4
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expression,label):checks.append('if('+expression+'!=0){ERROR("'+label+'");}')
    for i,(old,new) in enumerate(zip(d['rows'],o['rows'])):
        assert new['index']==i and old['labels']==new['labels'];unit(new['tau_unit_normalization'])
        degree=max(mon.get('S',0)+mon.get('N',0) for _,mon in parse_terms(old['polynomial']))
        add('Original'+str(i),old['polynomial']);add('Shifted'+str(i),new['polynomial']);add('Scale'+str(i),new['tau_unit_normalization'])
        check('(2*tau)^'+str(degree)+'*subst(subst(Original'+str(i)+',S,Shat),N,Nhat)-Scale'+str(i)+'*Shifted'+str(i),'OFFSET_IDENTITY_'+str(i))
    checks += ['print("ALL_37_UNCONDITIONAL_OFFSET_IDENTITIES_OK");']
    initial={};monomials=['u^2','u*v','v^2','u','v'];steps={}
    def vector_poly(name,coeffs):
        for j,text in enumerate(coeffs):add(name+'C'+str(j),text)
        checks.append('poly '+name+'='+ '+'.join(name+'C'+str(j)+'*'+mon for j,mon in enumerate(monomials))+';')
        return name
    for row in m['initial']:
        index=row['index'];initial[index]=row['coefficients'];name=vector_poly('Initial'+str(index),row['coefficients'])
        check(name+'-Shifted'+str(index),'INITIAL_MODULE_ROW_'+str(index));checks.append('poly Current'+str(index)+'='+name+';')
        rr=o['rows'][index];assert not rr['constant_terms'] and rr['offset_degree']<=2
    checked_steps=[]
    for k,step in enumerate(m['steps']):
        if step['column']>=3:continue
        unit(step['removed_content']);checked_steps.append(k);steps[k]=step['row_after']
        add('M'+str(k),step['multipliers'][0]);add('N'+str(k),step['multipliers'][1]);add('Content'+str(k),step['removed_content'])
        name=vector_poly('After'+str(k),step['row_after']);row=str(step['row']);pivot=str(step['pivot'])
        check('M'+str(k)+'*Current'+row+'-N'+str(k)+'*Current'+pivot+'-Content'+str(k)+'*'+name,'TAU_UNIT_ROW_OPERATION_'+str(k))
        checks.append('Current'+row+'='+name+';')
    assert len(f['linear_rows'])==len(l['rows'])==4
    for i,row in enumerate(f['linear_rows']):
        kind,index=row['source'].split('_');index=int(index)
        coeffs=(initial[index] if kind=='initial' else steps[index]);assert coeffs[:3]==['0','0','0']
        factor=leading_scalar(coeffs[3:],m['names']);source=('Initial' if kind=='initial' else 'After')+str(index)
        for j,s in enumerate(row['coefficients']):add('Lin'+str(i)+'_'+str(j),s)
        check(source+'-('+str(factor)+')*(Lin'+str(i)+'_0*u+Lin'+str(i)+'_1*v)','LINEAR_CONSEQUENCE_'+str(i))
        assert l['rows'][i]['source']==row['source'];W=int(l['rows'][i]['weight'])
        for j,s in enumerate(l['rows'][i]['coefficients']):
            name=add('ScaledLin'+str(i)+'_'+str(j),s)
            check('subst(subst(Lin'+str(i)+'_'+str(j)+',a2v,(tau^3)*A),a3v,(tau^5)*B)-tau^'+str(W)+'*subst('+name+',z,1/(tau^2))','WEIGHTED_LINEAR_ROW_'+str(i)+'_'+str(j))
    checks += ['print("TAU_UNIT_TRACE_AND_FOUR_WEIGHTED_LINEAR_ROWS_OK");']
    assert len(l['minors'])==len(e['minors_primitive'])==6
    for k,(raw,old) in enumerate(zip(l['minors'],f['minors'])):
        i,j=raw['pair'];assert old['pair']==[i,j]
        name=add('Minor'+str(k),raw['polynomial']);add('RawMinor'+str(k),old['polynomial']);add('PrimitiveMinor'+str(k),e['minors_primitive'][k])
        check('Lin'+str(i)+'_0*Lin'+str(j)+'_1-Lin'+str(i)+'_1*Lin'+str(j)+'_0-RawMinor'+str(k),'RAW_MINOR_'+str(k))
        check('ScaledLin'+str(i)+'_0*ScaledLin'+str(j)+'_1-ScaledLin'+str(i)+'_1*ScaledLin'+str(j)+'_0-'+name,'SCALED_MINOR_'+str(k))
        check('stripZ('+name+')-PrimitiveMinor'+str(k),'MINOR_NORMALIZATION_'+str(k))
    for k,rec in enumerate(e['resultants']):
        i,j=rec['pair'];add('Elim'+str(k),rec['resultant_primitive'])
        check('stripZ(resultant(PrimitiveMinor'+str(i)+',PrimitiveMinor'+str(j)+',B))-Elim'+str(k),'B_RESULTANT_'+str(k))
    for name,text in c['factors'].items():add('Factor'+name,text)
    for index,expr,u in zip((0,1,3),('FactorQ*FactorP','FactorQ^2*FactorR','FactorS*FactorP'),c['resultant_factor_units']):
        check('Elim'+str(index)+'-('+u+')*'+expr,'PRODUCT_FACTORIZATION_'+str(index))
    for k,rec in enumerate(c['pair_resultants']):
        left,right=rec['pair'];add('W'+str(k),rec['polynomial'])
        check('stripZ(resultant(Factor'+left+',Factor'+right+',A))-W'+str(k),'FIRST_Z_RESULTANT_'+str(k))
    add('Container268',c['container']);check('squarefree(W0*W1*W2)-Container268','DEGREE_268_CONTAINER')
    add('ExtraPlane',r['extra_plane_polynomial']);check('ExtraPlane-Elim5','OPPOSITE_PAIR_RESULTANT')
    for rec in r['resultants']:
        name=rec['factor'];add('Extra'+name,rec['polynomial'])
        check('stripZ(resultant(Factor'+name+',ExtraPlane,A))-Extra'+name,'EXTRA_Z_RESULTANT_'+name)
    for k,rec in enumerate(r['branches']):
        add('Branch'+str(k),rec['gcd']);check('monic(gcd(W'+str(k)+',Extra'+rec['extra']+'))-monic(Branch'+str(k)+')','BRANCH_GCD_'+str(k))
    add('Container69',r['refined_container']);check('squarefree(Branch0*Branch1*Branch2)-Container69','REFINED_CONTAINER')
    checks += ['if(deg(Container69)!=69 || subst(Container69,z,0)==0){ERROR("CONTAINER_DEGREE_OR_CONSTANT_FAILED");}',
      'if(deg(gcd(Container69,diff(Container69,z)))!=0){ERROR("SQUAREFREE_FAILED");}',
      'if(Branch1!=1){ERROR("MIDDLE_BRANCH_NOT_UNIT");}',
      'if(ScaledLin0_0*ScaledLin1_1-ScaledLin0_1*ScaledLin1_0-Minor0+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ALL_MINORS_RESULTANTS_AND_DEGREE69_CONTAINER_OK FAULT_REJECTED");',
      'print("FULL_HZERO_RANK_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/'check_hzero_rank'
    chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=(0,tau),(S,N,u,v,a2v,a3v,z,A,B),lp;ideal I;']
    lines+=['execute(read("'+files.ref(path)+'"));' for path in chunks]+decl
    lines+=['poly Shat=u+(8/tau)*a2v+tau^2-6;poly Nhat=v+7-(1/2)*tau^2-(8/tau)*a2v;',
      'proc monic(poly f){if(f==0){ERROR("ZERO_NORMALIZATION");}return(f/leadcoef(f));}',
      'proc stripZ(poly f){if(f==0){ERROR("ZERO_RESULTANT");}while(subst(f,z,0)==0){f=f/z;}return(f/leadcoef(f));}',
      'proc squarefree(poly f){poly gg=gcd(f,diff(f,z));return(monic(f/gg));}']+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt')
    report=run(script,log,'FULL_HZERO_RANK_CERTIFICATE_COMPLETE',seconds=600)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(path):files.sha(path) for path in paths+[original]},
      unconditional_source_rows=37,checked_tau_unit_steps=checked_steps,linear_consequences=4,container_degree=69,
      scope='Exact consequences of all37 unconditional original reduced rows; no candidate relation imposed. Upstream original-J normal/background reductions are source-hash and unit-guard audited, not freshly rederived by this checker. Offset-zero coverage is a separate certificate.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',round(report['seconds'],3),'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)

if __name__=='__main__':main()
