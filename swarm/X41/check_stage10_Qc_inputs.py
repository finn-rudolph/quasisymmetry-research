# Last updated 2026-11-22 23:54 by X41 (Codex), structural assistant
"""Fresh Singular check of the two generated full-source Qc inputs; no GB."""
import gzip,json,hashlib,subprocess
from pathlib import Path
import affine_gb as cert
from singular_log_audit import fatal_messages
H=Path(__file__).resolve().parent
def load(name):return json.loads(gzip.decompress((H/'runs'/name).read_bytes()))
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
old=load('scaled_offsets_full10.json.gz');param=load('stage10_T_parameter.json.gz');bg=load('stage10_background_probe.json.gz')
out={'updated':stamp+' by X41 (Codex)','cases':[]}
for case in ['RS','JL']:
    source=H/'runs'/('stage10_Qc_'+case+'_source.json.gz');d=load(source.name);base=H/'runs'/('check_stage10_Qc_'+case+'_inputs')
    oldparts=cert.input_parts(Path(str(base)+'_old'),[r['polynomial'] for r in old['rows']],stamp)
    newparts=cert.input_parts(Path(str(base)+'_new'),[r['polynomial'] for r in d['rows']],stamp)
    code=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring rr=(0,r,z),(A,U,V,W,B,invqz),lp;ideal I;']
    code+=['execute(read("'+cert.ref(p)+'"));' for p in oldparts]
    code+=['ideal Original=I;kill I;ideal I;']
    code+=['execute(read("'+cert.ref(p)+'"));' for p in newparts]
    code+=['poly ta='+param['T_A_leading']+';poly tc='+param['T_constant']+';ideal TG=ta*A+tc;attrib(TG,"isSB",1);']
    for i,rec in enumerate(d['source_substitutions'],1):
        code+=['if(reduce(ta^'+str(rec['A_degree'])+'*Original['+str(i)+']-I['+str(i)+'],TG)!=0){ERROR("SOURCE_A_SUBSTITUTION_FAILED_'+str(i)+'");}']
    keys=['R','S'] if case=='RS' else ['J','L','L1','L9']
    for i,key in enumerate(keys,19):
        if key in ['L1','L9']:
            fname='scaled_offset_scalar.json.gz' if key=='L1' else 'scaled_offset_scalar09.json.gz'
            poly=load(fname)['equations'][1]['primitive_linear']
        else:poly=bg['polynomials'][key]
        code+=['poly Back'+str(i)+'='+poly+';',
               'int de'+str(i)+'=deg(subst(Back'+str(i)+',B,1));']
        # Compute degree in A directly from each monomial; coeff field is Q(r,z).
        code+=['poly Tmp'+str(i)+'=Back'+str(i)+';int da'+str(i)+'=0;int kk'+str(i)+';intvec ex'+str(i)+';',
               'for(kk'+str(i)+'=1;kk'+str(i)+'<=size(Tmp'+str(i)+');kk'+str(i)+'++){ex'+str(i)+'=leadexp(Tmp'+str(i)+'[kk'+str(i)+']);if(ex'+str(i)+'[1]>da'+str(i)+'){da'+str(i)+'=ex'+str(i)+'[1];}}',
               'if(reduce(ta^da'+str(i)+'*Back'+str(i)+'-I['+str(i)+'],TG)!=0){ERROR("BACKGROUND_SUBSTITUTION_FAILED_'+str(i)+'");}']
    code+=['if(I['+str(len(d['rows']))+']!=(2*r-3*z+6)*z*invqz-1){ERROR("GUARD_IDENTITY_FAILED");}',
           'print("ALL17_ORIGINAL_ROWS_AND_BACKGROUND_SUBSTITUTIONS_PASS");quit;']
    script=Path(str(base)+'.sing');log=Path(str(base)+'.txt');script.write_text('\n'.join(code)+'\n')
    with log.open('w') as fh:result=subprocess.run(['Singular','-q',str(script)],stdout=fh,stderr=subprocess.STDOUT,timeout=90)
    text=log.read_text();assert result.returncode==0 and not fatal_messages(text) and 'ALL17_ORIGINAL_ROWS_AND_BACKGROUND_SUBSTITUTIONS_PASS' in text,text[-1000:]
    out['cases'].append({'case':case,'source_sha256':cert.sha(source),'script':script.name,'script_sha256':cert.sha(script),'log':log.name,'status':'PASS'})
    print('PASS',case,flush=True)
(H/'runs/check_stage10_Qc_inputs.json').write_text(json.dumps(out,indent=2)+'\n')
