# Last updated 2026-11-22 20:40 by X41 (Codex), independent assistant
"""Independent cubic offset-module arithmetic and parameter-unit audit.
Replays necessary polynomial combinations, without solving any system.
"""
import argparse,gzip,json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def read(name):
    path=HERE/'runs'/(name+'.json.gz');return json.loads(gzip.decompress(path.read_bytes())),path
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--input',default='scaled_offset_module_cubic');args=ap.parse_args();assert args.input.replace('_','').isalnum()
    loaded=[read(n) for n in (args.input,'scaled_offsets_full','scaled_affine11','affine11')]
    module,offset,scaled,affine=[x[0] for x in loaded];paths=[x[1] for x in loaded]
    assert module['source_sha256']==files.sha(paths[1]);assert offset['source_sha256']==files.sha(paths[2]);assert scaled['source_sha256']==files.sha(paths[3])
    assert module['names']==['A','B','r','z'];monomials=module['monomials'];assert monomials[-3:]==[[1,0,0],[0,1,0],[0,0,1]]
    assert len(monomials)==len({tuple(m) for m in monomials}) and all(1<=sum(m)<=3 for m in monomials)
    bylabel={(row['stage'],row['label']):row['polynomial'] for row in affine['rows']}
    polys=[];decl=[];checks=[];unit_count=0
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def unit(text,name):
        nonlocal unit_count
        assert text!='0' and all(set(mon)<={'r','z'} for co,mon in parse_terms(text))
        add(name,text);checks.append('assertUnit('+name+');');unit_count+=1
    def row(name,coefficients,mons=monomials):
        assert len(coefficients)==len(mons)
        terms=[]
        for j,text in enumerate(coefficients):
            assert all(set(mon)<={'A','B','r','z'} for co,mon in parse_terms(text))
            if text=='0':continue
            cf=add(name+'C'+str(j),text);terms.append(cf+''.join('*'+v+'^'+str(e) for v,e in zip(('U','V','W'),mons[j]) if e))
        checks.append('poly '+name+'='+ ('+'.join(terms) or '0')+';');return name
    add('Den',offset['common_denominator']);check('Den-12*r','INVERTIBLE_SHIFT_DENOMINATOR')
    for j,text in enumerate(offset['images_numerators']):add('Image'+str(j),text)
    check('Image0-(12*r*V+12*(8*A+8-14*r+r^3+8*z-6*r*z))','S_SHIFT')
    check('Image1-(12*r*U+6*r*(r-4))','R2_SHIFT')
    check('Image2-(12*r*W+24*(r-4)*A+3*r^4-18*r^3-18*r^2+180*r-96+z*(-16*r^2+108*r-96))','R3_SHIFT')
    ids={};selected=[]
    for rec in module['initial']:
        assert 'parent' not in rec,'This audit is for the no-product certificate'
        i=rec['source_index'];selected.append(i);rr=offset['rows'][i];src=scaled['rows'][i]
        assert rec['id']=='row_'+str(i) and rec['labels']==rr['labels']==src['labels'] and not rr['constant_terms'] and rr['offset_degree']<=3
        add('Shifted'+str(i),rr['polynomial']);name=row('Current'+str(i),rec['coefficients']);ids[rec['id']]=name
        check(name+'-Shifted'+str(i),'INITIAL_SOURCE_ROW_'+str(i))
        back={};groups={};degree=rr['clearing_power']
        for co,mon in parse_terms(src['polynomial']):
            h=src['weight_max']-mon.get('r',0)-2*mon.get('S',0)-mon.get('R2',0)-3*mon.get('R3',0)-3*mon.get('A',0)-5*mon.get('B',0)-2*mon.get('z',0);assert h>=0
            m=(h,mon.get('r',0),mon.get('S',0),mon.get('R2',0),mon.get('R3',0),mon.get('A',0),mon.get('B',0));assert m not in back;back[m]=co
            ex=tuple(mon.pop(n,0) for n in ('S','R2','R3'));assert sum(ex)<=degree
            groups.setdefault(ex,[]).append(str(co)+''.join('*'+v+'^'+str(e) for v,e in mon.items()))
        for label in src['labels']:
            expected={tuple(mon.get(n,0) for n in ('h0','g0','vs1','vr2','vr3','a2v','a3v')):co for co,mon in parse_terms(bylabel[tuple(label)])};assert back==expected
        terms=[]
        for j,(ex,cf) in enumerate(groups.items()):
            name=add('Source'+str(i)+'C'+str(j),'+'.join(cf));terms.append(name+'*Den^'+str(degree-sum(ex))+''.join('*Image'+str(k)+'^'+str(e) for k,e in enumerate(ex)))
        unit(rr['removed_unit'],'ShiftUnit'+str(i));check('+'.join(terms)+'-ShiftUnit'+str(i)+'*Shifted'+str(i),'EXACT_SOURCE_SHIFT_'+str(i))
    checks.append('print("ALL_UNCONDITIONAL_SOURCE_WEIGHT_AND_OFFSET_IDENTITIES_OK");')
    for k,step in enumerate(module['steps']):
        assert step['row'] in ids and step['pivot'] in ids
        for j,text in enumerate(step['multipliers']):
            assert all(set(mon)<={'A','B','r','z'} for co,mon in parse_terms(text));add('Step'+str(k)+'M'+str(j),text)
        unit(step['removed_parameter_unit'],'Step'+str(k)+'Unit');after=row('After'+str(k),step['row_after'])
        check('Step'+str(k)+'M0*'+ids[step['row']]+'-Step'+str(k)+'M1*'+ids[step['pivot']]+'-Step'+str(k)+'Unit*'+after,'PARAMETER_UNIT_ROW_OPERATION_'+str(k))
        checks.append(ids[step['row']]+'='+after+';')
        if k%10==9:checks.append('print("ROW_OPERATIONS_THROUGH_'+str(k)+'_OK");')
    for k,rec in enumerate(module['pivots']):
        name=row('Pivot'+str(k),rec['coefficients']);check(name+'-'+ids[rec['id']],'PIVOT_PROVENANCE_'+str(k))
    for k,rec in enumerate(module['linear_consequences']):
        name=row('FinalLinear'+str(k),rec['coefficients'],monomials[-3:]);check(name+'-'+ids[rec['id']],'NECESSARY_LINEAR_CONSEQUENCE_'+str(k))
    assert len({rec['id'] for rec in module['linear_consequences']})==len(module['linear_consequences'])
    checks += ['if(FinalLinear0-'+ids[module['linear_consequences'][0]['id']]+'+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ALL_PARAMETER_UNIT_OPERATIONS_AND_LINEAR_CONSEQUENCES_OK FAULT_REJECTED");print("SCALED_CUBIC_MODULE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_'+args.input);chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(U,V,W,A,B,r,z),lp;ideal I;',
      'proc assertUnit(poly f){if(f==0){ERROR("ZERO_UNIT");}list factors=r,z,r+8,r+16,r-2,r-8;int k;ideal q;for(k=1;k<=size(factors);k++){q=factors[k];attrib(q,"isSB",1);while(deg(f)>0 && reduce(f,q)==0){f=f/factors[k];}}if(deg(f)!=0 || f==0){ERROR("NONPARAMETER_UNIT_DIVISION");}return(1);}']
    lines += ['execute(read("'+files.ref(p)+'"));' for p in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000
    log=Path(str(base)+'.solver.txt');report=run(script,log,'SCALED_CUBIC_MODULE_COMPLETE',seconds=480)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in paths},source_rows=selected,row_operations=len(module['steps']),linear_consequences=len(module['linear_consequences']),unit_checks=unit_count,
      scope='Independent exact source weight/offset identities and all necessary polynomial row operations. Only original parameter units divided; no C or background restriction. Does not establish a rank or finite-projection theorem.',
      artifacts=[files.pack(p) for p in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
