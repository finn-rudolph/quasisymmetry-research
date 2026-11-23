# Last updated 2026-11-22 23:47 by X41 (Codex), independent assistant
"""Exact original T-substitution/factors and deterministic resultant pencils."""
import argparse,json,math,subprocess
from pathlib import Path
from fractions import Fraction
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,read
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--case',choices=('JL','RS'),required=True);args=ap.parse_args();data,dp=read('stage10_T_parameter');bg,bp=read('stage10_background_probe');qcmodel,qp=read('scaled_offset_T_Qcurve');sources=[dp,bp,qp];case=next(q for q in data['cases'] if ''.join(q['pair'])==args.case);previous=HERE/'runs/check_stage10_sources.json';prior=json.loads(previous.read_text());assert prior['passed'] and prior['sources'][files.ref(bp)]==files.sha(bp);sources.append(previous)
    polys=[];decl=[];checks=[];serial=0;actual_degrees={}
    def add(prefix,text):
        nonlocal serial
        serial+=1;name=prefix+str(serial);text=text.replace('+-','-')
        for c,m in parse_terms(text):assert c.denominator%65521
        polys.append(text);decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def eq(expr,label):checks.append('if(('+expr+')!=0){ERROR("'+label+'");}')
    def shard(info,prefix):
        parts=[];degree=-1
        for filename in info['sum_shards']:
            d,path=read(filename.removesuffix('.json.gz'));assert d['names']==data['names'];sources.append(path);parts.append(add(prefix,d['polynomial']));degree=max(degree,max((m.get('r',0) for c,m in parse_terms(d['polynomial']) if c),default=-1))
        name=prefix+'Sum'+str(serial);checks.append('poly '+name+'='+('+'.join(parts) or '0')+';');actual_degrees[name]=degree;return name
    ta=add('TLeading',data['T_A_leading']);tc=add('TConstant',data['T_constant']);T=add('SourceT',bg['polynomials']['T']);eq(T+'-'+ta+'*A-'+tc,'ACTUAL_T_LINEAR_SOURCE');eq(ta+'-16*(2*r-3*z+6)','ACTUAL_T_A_LEADING');eq('subst('+tc+',z,(2*r+6)/3)+(1515*r^3-6408*r^2+4484*r+144)/3','EXACT_FINITE_QZERO_CONTAINER')
    primitive={};groups=[];denominators=[]
    for key in case['pair']:
        rec=data['substitutions'][key];degree=rec['A_degree'];terms={}
        for c,m in parse_terms(bg['polynomials'][key]):a=m.pop('A',0);assert a<=degree;terms.setdefault(a,[]).append(str(c)+''.join('*'+v+'^'+str(e) for v,e in m.items()))
        expr='+'.join(add('SourceACoefficient','+'.join(cs))+'*(-'+tc+')^'+str(a)+'*'+ta+'^'+str(degree-a) for a,cs in terms.items());raw=add('Cleared',rec['cleared']);eq('('+expr+')-'+raw,'EXACT_ORIGINAL_T_SUBSTITUTION_'+key);assert rec['content']=='1';out=add('Primitive'+key,rec['primitive']);primitive[key]=out;eq(raw+'-'+out,'NO_DISCARDED_BACKGROUND_CONTENT_'+key)
        dd={};den=1
        for c,m in parse_terms(rec['primitive']):b=m.pop('B',0);assert not m.get('A',0);dd.setdefault(b,[]).append((c,m));den=math.lcm(den,c.denominator)
        denominators.append(den);coeff=[]
        for b in range(max(dd),-1,-1):
            rr=dd.get(b,[]);s='+'.join(str(int(c*den))+''.join('*'+v+'^'+str(e) for v,e in m.items()) for c,m in rr) or '0';name=add('IntegerBCoefficient',s);coeff.append((name,max((m.get('r',0) for c,m in rr),default=-1000000)))
        groups.append(coeff)
    rawres=shard(case['resultant'],'Resultant');product='('+case['unit']+')';factor_info=[]
    for info,e in case['factors']:
        f=shard(info,'Factor');product+='*'+f+'^'+str(e);factor_info.append((info,e,f))
        if info['term_count']==320:known=add('KnownQc',qcmodel['Qc']);checks.append('if('+f+'/leadcoef('+f+')!='+known+'/leadcoef('+known+')){ERROR("ACTUAL_OLD_QC_CURVE");}')
    eq(rawres+'-('+product+')','EXACT_FULL_RESULTANT_FACTOR_PRODUCT')
    m,n=len(groups[0])-1,len(groups[1])-1;N=m+n;matrix=[]
    for i in range(n):matrix.append([('0',-1000000)]*i+groups[0]+[('0',-1000000)]*(n-1-i))
    for i in range(m):matrix.append([('0',-1000000)]*i+groups[1]+[('0',-1000000)]*(m-1-i))
    dpbound={0:0}
    for row in matrix:
        new={}
        for mask,value in dpbound.items():
            for j,(text,d) in enumerate(row):
                if mask>>j&1 or d<0:continue
                mm=mask|(1<<j);new[mm]=max(new.get(mm,-1000000),value+d)
        dpbound=new
    bound=dpbound[(1<<N)-1];assert actual_degrees[rawres]<=bound;scale=denominators[0]**n*denominators[1]**m
    checks+=['matrix Sylvester['+str(N)+']['+str(N)+']='+','.join(text for row in matrix for text,d in row)+';matrix Specialized['+str(N)+']['+str(N)+'];poly Got;poly Expected;int sample;int Completed=0;',
      'for(sample=20;sample<='+str(20+bound)+';sample++){Specialized=subst(Sylvester,r,sample);Got=det(Specialized);Expected='+str(scale)+'*subst('+rawres+',r,sample);if(Got!=Expected){ERROR("ACTUAL_EXACT_RESULTANT_PENCIL");}Completed++;if(Completed%16==0){print("EXACT_SOURCE_PENCILS "+string(Completed));}}',
      'if(Completed!='+str(bound+1)+'){ERROR("INCOMPLETE_PROVED_DEGREE_GRID");}if(Got+1==Expected){ERROR("FAULT_NOT_REJECTED");}print("STAGE10_T_'+args.case+'_RESULTANT_COMPLETE FAULT_REJECTED");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_stage10_T_resultants_'+args.case);parts=arithmetic_parts(base,polys,stamp);script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring R=0,(A,B,r,z),lp;short=0;ideal I;']+['execute(read("'+files.ref(path)+'"));' for path in parts]+decl+checks)+'\n');assert script.stat().st_size<1800000;log=Path(str(base)+'.solver.txt');report=run(script,log,'STAGE10_T_'+args.case+'_RESULTANT_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',case=args.case,nominal_B_degrees=[m,n],global_r_degree_bound=bound,exact_source_pencils=bound+1,source_integer_resultant_scale=str(scale),sources={files.ref(p):files.sha(p) for p in sources},artifacts=[files.pack(p) for p in parts+[script,log]],scope='Independent original T restriction, zero discarded contents, complete exact factor product including knownQc; deterministic source Sylvester determinant identity from a global assignment degree bound plus full exact Q[z] evaluation grid.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('CASE',args.case,'PASS',report['passed'],'BOUND',bound,'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
