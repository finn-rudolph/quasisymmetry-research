# Last updated 2026-11-22 20:33 by X41 (Codex), independent assistant
"""Independent exact Singular quartic/discriminant and infinity replay; no GB."""
import json,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    dp=HERE/'runs/resonance_elliptic.json';sp=HERE/'runs/quadratic_elimination.json'
    d=json.loads(dp.read_text());s=json.loads(sp.read_text());assert d['source_sha256']==files.sha(sp)
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];')
    def check(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    add('F',s['F']);add('G',s['G'])
    for name,key in [('cc','quadratic_coefficient'),('bb','linear_coefficient'),('ff','constant_coefficient'),('D','quartic_D'),('Delta','quartic_discriminant'),('InvI','binary_quartic_I'),('InvJ','binary_quartic_J'),('Ftop','F_top'),('Gtop','G_top')]:add(name,d[key])
    for i,text in enumerate(d['quartic_coefficients_ascending']):add('C'+str(i),text)
    check('F-cc*a3v^2-bb*a3v-ff','F_QUADRATIC_SOURCE')
    check('cc+4608*(6*h0+g0)','F_QUADRATIC_LEADING')
    check('D-bb^2+4*cc*ff','DOUBLE_COVER_DISCRIMINANT')
    check('D-'+ '-'.join('C'+str(i)+'*a2v^'+str(i) for i in range(5)),'ALL_QUARTIC_COEFFICIENTS')
    check('C4-24576^2','QUARTIC_LEADING_CONSTANT')
    check('InvI-(12*C4*C0-3*C3*C1+C2^2)','BINARY_QUARTIC_I')
    check('InvJ-(72*C4*C2*C0+9*C3*C2*C1-27*C4*C1^2-27*C3^2*C0-2*C2^3)','BINARY_QUARTIC_J')
    check('27*Delta-4*InvI^3+InvJ^2','INVARIANT_DISCRIMINANT')
    check('resultant(D,diff(D,a2v),a2v)-24576^2*Delta','DEFINING_RESULTANT')
    for name,key in [('Delta','discriminant'),('InvI','I'),('InvJ','J')]:
        add('At'+name,d['specialization_1_6'][key]);check('subst(subst('+name+',h0,1),g0,6)-At'+name,'EXACT_POINT_'+name)
    checks += ['if(AtDelta==0){ERROR("DISCRIMINANT_IDENTICALLY_ZERO");}']
    for name,text,degree in [('F',s['F'],3),('G',s['G'],4)]:
        hom=[];top=[]
        for co,mon in parse_terms(text):
            deg=mon.get('a2v',0)+mon.get('a3v',0);assert deg<=degree
            term=str(co)+''.join('*'+var+'^'+str(power) for var,power in mon.items())
            hom.append(term+'*Z^'+str(degree-deg))
            if deg==degree:top.append(term)
        add(name+'hom','+'.join(hom));add(name+'topSource','+'.join(top));check(name+'topSource-'+name+'top',name+'_TOP_SOURCE')
    checks += ['poly alpha=49152*h0^2-88576*h0*g0+30464*g0^2-16384;']
    check('Ftop-a2v^2*(alpha*a2v-24576*a3v)','F_TOP_INFINITY_DIVISOR')
    check('Gtop-614400*g0^2*a2v^4','G_TOP')
    check('subst(subst(subst(diff(Fhom,Z),a2v,0),a3v,1),Z,0)-cc','SMOOTH_AT_P')
    check('subst(subst(subst(Fhom,a2v,1),a3v,alpha/24576),Z,0)','Q_ON_CURVE')
    check('subst(subst(subst(diff(Fhom,a3v),a2v,1),a3v,alpha/24576),Z,0)+24576','SMOOTH_AT_Q')
    check('subst(subst(subst(Ghom,a2v,1),a3v,alpha/24576),Z,0)-614400*g0^2','G_NONVANISHING_AT_Q')
    checks += ['if(D-bb^2+4*cc*ff+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("QUARTIC_DISCRIMINANT_INFINITY_IDENTITIES_AND_FAULT_REJECTION_OK");print("RESONANCE_ELLIPTIC_AUDIT_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_resonance_elliptic';chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(a2v,a3v,Z,h0,g0),lp;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt')
    report=run(script,log,'RESONANCE_ELLIPTIC_AUDIT_COMPLETE',seconds=120)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in [dp,sp]},artifacts=[files.pack(p) for p in chunks+[script,log]],
      scope='Exact independent quartic, invariant/discriminant resultant and projective infinity checks; supports the separately audited smooth genus-one divisor proof on g*(6h+g)*(2h-g)*Delta != 0.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
