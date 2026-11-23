# Last updated 2026-11-22 23:13 by X41 (Codex), independent assistant
"""Direct canonical F/G to original zero-offset ideal equality replay."""
import json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    data,path=read('stage10_zero_offset_link');source,sp=read('scaled_offsets_full10');qp=HERE/'runs/quadratic_elimination.json';q=json.loads(qp.read_text());assert q['names']==['h0','g0','a2v','a3v']
    for name,digest in data['source_hashes'].items():assert files.sha(HERE/'runs'/name)==digest
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(text.replace('+-','-'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    for k,weight in [('F',11),('G',14)]:
        terms=[]
        for co,m in parse_terms(q[k]):
            w=m.get('h0',0)+m.get('g0',0)+3*m.get('a2v',0)+5*m.get('a3v',0);assert weight>=w and (weight-w)%2==0
            terms.append(str(co)+'*r^'+str(m.get('g0',0))+'*A^'+str(m.get('a2v',0))+'*B^'+str(m.get('a3v',0))+'*z^'+str((weight-w)//2))
        add('Actual'+k,'+'.join(terms));add(k+'scaled',data[k+'_scaled']);eq('Actual'+k+'-'+k+'scaled','CANONICAL_WEIGHTED_'+k)
    constants={}
    for i,rec in enumerate(source['rows']):
        terms=[]
        for co,m in parse_terms(rec['polynomial']):
            if any(m.get(v,0) for v in ('U','V','W')):continue
            terms.append(str(co)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        if terms:constants[i]=add('Constant'+str(i),'+'.join(terms))
    assert set(constants)=={4,5,7,14,15}
    uf=add('Funit',data['identities']['row4_F_multiplier']);ug=add('Gunit',data['identities']['row14_G_multiplier']);cor=add('Correction',data['identities']['row14_F_multiplier']);eq(uf+'-(1/38400)*r^2*(r+8)^3','ONLY_ORIGINAL_GUARD_F_UNIT');eq(ug+'+(1/4454400)*r*(r+8)^4','ONLY_ORIGINAL_GUARD_G_UNIT');eq(cor,'NO_TRIANGULAR_CORRECTION');eq(constants[4]+'-'+uf+'*Fscaled','ORIGINAL_ROW4_F_IDENTITY');eq(constants[14]+'-'+ug+'*Gscaled','ORIGINAL_ROW14_G_IDENTITY')
    assert {rec['index'] for rec in data['other_constant_rows']}==set(constants)-{14}
    for rec in data['other_constant_rows']:eq(constants[rec['index']]+'-'+add('Fmultiple'+str(rec['index']),rec['F_multiplier'])+'*Fscaled','EVERY_OTHER_CONSTANT_F_MULTIPLE')
    checks+=['if(Constant4-Funit*Fscaled+1==0){ERROR("FAULT_NOT_REJECTED");}','print("STAGE10_ZERO_OFFSET_IDEAL_EQUALITY_COMPLETE FAULT_REJECTED");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_stage10_zero_offset';parts=arithmetic_parts(base,polys,stamp);script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(A,B,r,z),lp;short=0;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+checks)+'\n');log=Path(str(base)+'.solver.txt');report=run(script,log,'STAGE10_ZERO_OFFSET_IDEAL_EQUALITY_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in [path,sp,qp]},artifacts=[files.pack(p) for p in parts+[script,log]],scope='Exact ideal equality of all original zero-offset constants with the weighted canonical F/G ideal, using only r and r+8 as inverted nonconstant factors.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
