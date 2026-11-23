# Last updated 2026-11-22 21:51 by X41 (Codex), independent assistant
"""Exact source-to-T-cubic and original necessary-kernel chart replay."""
import json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent

def main():
    names=['scaled_offset_T_compact','scaled_offset_T_matrix','scaled_offset_T','scaled_offset_short','scaled_offset_module_cubic']
    loaded=[read(n) for n in names];model,matrix,source,short,module=[x[0] for x in loaded]
    assert model['source_sha256']==files.sha(loaded[1][1])
    for data in (matrix,source):
        for name,digest in data['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    prior=HERE/'runs/check_scaled_offset_module_cubic.json';old=json.loads(prior.read_text());assert old['passed'] and old['sources'][files.ref(loaded[4][1])]==files.sha(loaded[4][1])
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    for name,key in (('P','P'),('q','q'),('H','H'),('C','C')):add(name,model[key])
    check('q-(2*r-3*z+6)','Q_DEFINITION');check('H-16*q','H_DEFINITION')
    add('T',source['T']);check('T-H*A-C','T_DEFINITION')
    add('Ksource',source['K']);add('Kshort',short['K']);check('Ksource-Kshort','ACTUAL_CFREE_SOURCE_K')
    degree=source['K_A_degree'];assert degree==7
    grouped={}
    for c,m in parse_terms(short['K']):
        a=m.pop('A',0);b=m.pop('B',0);assert a+2*b<=degree and set(m)<={'r','z'}
        grouped.setdefault((a,b),[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
    expr=[]
    for j,((a,b),terms) in enumerate(grouped.items()):
        nm=add('KC'+str(j),'+'.join(terms));expr.append(nm+'*(-C)^'+str(a)+'*number(16)^'+str(degree-a)+'*q^'+str(degree-a-2*b)+'*b^'+str(b))
    assert len(source['factorization']['factors'])==1 and source['factorization']['factors'][0][1]==1
    check('+'.join(expr)+'-('+source['factorization']['unit']+')*P','EXACT_RAW_K_TO_COMPACT_P')
    add('OldP',matrix['P']);check('subst(P,b,q^2*B)-OldP','EXACT_COMPACT_CUBIC_CHANGE')
    for j,(new,oldtext) in enumerate(zip(model['direction'],matrix['direction'])):
        add('Pi'+str(j),new);add('OldPi'+str(j),oldtext);check('subst(Pi'+str(j)+',b,q^2*B)-OldPi'+str(j),'EXACT_COMPACT_DIRECTION_'+str(j))
    byid={r['id']:r for r in module['linear_consequences']};rownames={}
    for i,rec in enumerate(matrix['restricted_matrix']):
        power=rec['H_clearing_power'];src=byid[rec['id']];add('Unit'+str(i),rec['removed_parameter_unit']);checks.append('assertUnit(Unit'+str(i)+');');rownames[rec['id']]=i
        for j,(text,expected) in enumerate(zip(src['coefficients'],rec['coefficients'])):
            grouped={}
            for c,m in parse_terms(text):
                a=m.pop('A',0);assert a<=power and set(m)<={'B','r','z'}
                grouped.setdefault(a,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
            expr=[]
            for a,values in grouped.items():
                nm=add('MC'+str(i)+'_'+str(j)+'_'+str(a),'+'.join(values));expr.append(nm+'*(-C)^'+str(a)+'*H^'+str(power-a))
            add('M'+str(i)+'_'+str(j),expected);check(('+'.join(expr) or '0')+'-Unit'+str(i)+'*M'+str(i)+'_'+str(j),'ORIGINAL_NECESSARY_ROW_RESTRICTION_'+str(i)+'_'+str(j))
    add('CrossContent',matrix['cross_primitive_content']);a,b=rownames['row_2'],rownames['row_3']
    for j,k,l in ((0,1,2),(1,2,0),(2,0,1)):
        check('M'+str(a)+'_'+str(k)+'*M'+str(b)+'_'+str(l)+'-M'+str(a)+'_'+str(l)+'*M'+str(b)+'_'+str(k)+'-CrossContent*OldPi'+str(j),'EXACT_POLYNOMIAL_KERNEL_CONSTRUCTION_'+str(j))
    assert len(matrix['row_kernel_identities'])==len(rownames)==14
    for rec in matrix['row_kernel_identities']:
        i=rownames[rec['row']];add('KernelQuot'+str(i),rec['P_quotient']);assert rec['remainder']=='0'
        check('+'.join('M'+str(i)+'_'+str(j)+'*OldPi'+str(j) for j in range(3))+'-OldP*KernelQuot'+str(i),'ALL_ORIGINAL_NECESSARY_KERNEL_ROWS_'+str(i))
    check('subst(C,z,(2*r+6)/3)+(1515*r^3-6408*r^2+4484*r+144)/3','Q_ZERO_T_PARAMETER_CUBIC')
    checks+=['print("ORIGINAL_K_CUBIC_AND_ALL14_NECESSARY_KERNEL_IDENTITIES_OK");print("T_CHART_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_T_chart';parts=arithmetic_parts(base,polys,stamp)
    unitproc='proc assertUnit(poly f){if(f==0){ERROR("ZERO_UNIT");}list factors=r,z,r+8,r+16,r-2,r-8,2*r-3*z+6;int k;ideal d;for(k=1;k<=size(factors);k++){d=factors[k];attrib(d,"isSB",1);while(deg(f)>0 && reduce(f,d)==0){f=f/factors[k];}}if(deg(f)!=0 || f==0){ERROR("UNDECLARED_PARAMETER_DIVISOR");}return(1);}'
    script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(A,B,b,r,z),lp;ideal I;',unitproc]+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n')
    log=Path(str(base)+'.solver.txt');report=run(script,log,'T_CHART_CERTIFICATE_COMPLETE',seconds=180)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(prior):files.sha(prior)},raw_K_to_cubic_scalar=source['factorization']['unit'],
      scope='Exact original necessary-module restriction to T, compact cubic/source-K identity, all14 kernel pairings, and q=0 parameter cubic. No reverse rank-drop classification or coverage of all kernel directions is inferred.',
      artifacts=[files.pack(path) for path in parts+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
