# Last updated 2026-11-22 20:36 by X41 (Codex), independent assistant
"""Independent Singular weighted-coordinate, guard and K-unit replay; no GB."""
import argparse,json,gzip,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_hzero_fibre22 import array_poly
from check_exceptional_lines import arithmetic_parts,expanded
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,choices=(65521,65519),required=True);args=ap.parse_args();p=args.prime
    paths=[HERE/'runs'/('modular_parameter_'+s+'_p'+str(p)+'.json') for s in ('chart','rur','lifts')]+[HERE/'runs/scaled_offset_short.json.gz']
    d,rur,lift=[json.loads(path.read_text()) for path in paths[:3]];short=json.loads(gzip.decompress(paths[3].read_bytes()))
    assert d['prime']==rur['prime']==lift['prime']==p
    for name,digest in d['sources'].items():assert files.sha(HERE/name)==digest
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];')
    def check(expr,label,mod=True):checks.append('if('+('reduce('+expr+',Modulus)' if mod else '('+expr+')')+'!=0){ERROR("'+label+'");}')
    add('P',array_poly(rur['P_coefficients'],'t'))
    for name,arr in zip(('X','Y','H','One'),lift['coordinate_multipliers_of_g']):add(name,array_poly(arr,'t'))
    for name,arr in zip(('AA','BB','rr','zz'),d['weighted_coordinates']):add(name,array_poly(arr,'t'))
    checks += ['ideal Modulus=P;attrib(Modulus,"isSB",1);']
    check('One-1','G_COORDINATE');check('rr*H-1','WEIGHTED_R')
    check('zz*H^2*t-1','WEIGHTED_Z');check('AA*H^3*t-X','WEIGHTED_A');check('BB*H^5*t^2-Y','WEIGHTED_B')
    for i,(label,w) in enumerate(d['unit_witnesses'].items()):
        for suffix,key in [('Element','element'),('Inverse','inverse'),('PCofactor','P_cofactor')]:add('Unit'+str(i)+suffix,array_poly(w[key],'t'))
        check('Unit'+str(i)+'Element*Unit'+str(i)+'Inverse+P*Unit'+str(i)+'PCofactor-1','EXACT_UNIT_BEZOUT_'+label,False)
        target={'h_over_g':'H','g_squared':'t','original_scaled_guard':'zz*rr*(rr+8)*(rr+16)*(rr-2)*(rr-8)','K':'ComputedK'}[label]
        if label!='K':check('Unit'+str(i)+'Element-('+target+')','UNIT_PROVENANCE_'+label)
        else:kunit='Unit'+str(i)+'Element'
    terms=parse_terms(short['K']);assert all(set(mon)<={'A','B','r','z'} for co,mon in terms)
    assert all(Fraction(co).denominator%p for co,mon in terms)
    add('SourceK',short['K']);bounds=[max(mon.get(n,0) for co,mon in terms) for n in ('A','B','r','z')];maximum=max(bounds)
    checks += ['matrix CP[4]['+str(maximum+1)+'];matrix Coordinates[1][4]=AA,BB,rr,zz;int i;int j;',
      'for(i=1;i<=4;i++){CP[i,1]=1;for(j=2;j<='+str(maximum+1)+';j++){CP[i,j]=reduce(CP[i,j-1]*Coordinates[1,i],Modulus);}}',
      'print("WEIGHTED_COORDINATES_AND_UNREDUCED_UNIT_WITNESSES_OK");',
      'poly SourceRemaining=SourceK;poly ComputedK=0;poly term;intvec ex;',
      'while(SourceRemaining!=0){ex=leadexp(SourceRemaining);if(ex[5]!=0){ERROR("K_SOURCE_USES_T");}term=leadcoef(SourceRemaining);for(i=1;i<=4;i++){if(ex[i]!=0){term=reduce(term*CP[i,ex[i]+1],Modulus);}}ComputedK=reduce(ComputedK+term,Modulus);SourceRemaining=SourceRemaining-lead(SourceRemaining);}']
    check('ComputedK-'+kunit,'ACTUAL_K_SUBSTITUTION')
    checks += ['if(reduce(ComputedK-'+kunit+'+1,Modulus)==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("ACTUAL_K_SUBSTITUTION_AND_FAULT_REJECTION_OK");print("MODULAR_FULL_INCIDENCE_CHART_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_modular_chart_p'+str(p));chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R='+str(p)+',(A,B,r,z,t),lp;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in chunks]+decl+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt');report=run(script,log,'MODULAR_FULL_INCIDENCE_CHART_COMPLETE',seconds=180)
    report.update(updated=stamp+' by X41 (Codex)',prime=p,K_source_coefficient_checks=len(terms),sources={files.ref(path):files.sha(path) for path in paths},
      scope='Independent exact weighted-coordinate and original-guard/K-unit checks on every degree806 RUR orbit. Supports full-incidence local necessity at each lifted background; does not isolate a parameter pair from other background components.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',report['seconds'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
