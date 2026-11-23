# Last updated 2026-11-22 22:24 by X41 (Codex), independent assistant
"""Independent exact integer/common-denominator guard-factor replay.
No FLINT, SymPy, Singular, Groebner calculation, or numerical inference.
"""
import argparse,itertools,json,resource,subprocess,sys,time
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import read
from rational_certificate import QPoly,ZERO,ONE,Z,powmod
import affine_gb as files
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=('g_m16','g_m8','g_2','g_8'),required=True);args=ap.parse_args();line=args.line;degree=37 if line=='g_2' else 38;start=time.monotonic()
    loaded=[read(n) for n in ['guard_on_exact_'+line+'_d'+str(degree),'guard_explicit_'+line+'_core','guard_on_factor_'+line,'guard_on_finite_'+line+'_p65521_sans'+str(degree),'guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else ''),'guard_offsets_'+line]]
    data,core,factors,on,module,source=[d for d,path in loaded];W=QPoly.rational(data['W']);assert W.degree()==degree and W.c[-1]==W.d
    factor=next(rec for rec in factors['factors'] if rec['degree']==degree);f=QPoly.rational(factor['coefficients']);assert W==f.scale(Fraction(f.d,f.c[-1]))
    prior=HERE/'runs'/('check_guard_core_source_'+line+'.json');pr=json.loads(prior.read_text());assert pr['passed']
    for d,path in loaded[1:]:assert pr['sources'][files.ref(path)]==files.sha(path)
    testW=QPoly.rational(['-1/3','0','1']);assert (Z*Z).mod(testW)==QPoly.rational(['1/3']) and not testW.mod(testW);assert (ONE+Z)*(ONE-Z)==ONE-Z*Z
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();report={'updated':stamp+' by X41 (Codex)','line':line,'passed':False,'degree':degree,'sources':{files.ref(path):files.sha(path) for d,path in loaded}|{files.ref(prior):files.sha(prior)}}
    output=HERE/'runs'/('check_guard_on_integer_'+line+'.json')
    def checkpoint(label):
        report.update(last_completed=label,seconds=time.monotonic()-start,peak_RSS_KB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss);output.write_text(json.dumps(report,indent=2)+'\n');print(label,'SECONDS',round(report['seconds'],3),'RSS',report['peak_RSS_KB'],flush=True);assert report['peak_RSS_KB']<200000,'RESOURCE INTERRUPTION: light RSS boundary; certificate incomplete'
    units={ONE};inverse_elements={};
    for i,u in enumerate(data['units']):
        a,b,c=[QPoly.rational(u[k]) for k in ('element','inverse','bezout_W')];assert a*b+W*c==ONE;assert (a*b).mod(W)==ONE;units.add(b);inverse_elements[a]=b;checkpoint('EXACT_INTEGER_UNIT_'+str(i))
    a=next(iter(inverse_elements));b=inverse_elements[a];assert (a*(b+ONE)).mod(W)!=ONE;report['fault_injection_rejected']=True
    def red(v):return v.mod(W)
    def parse_b(text):
        groups={}
        for co,m in parse_terms(text):
            j=m.pop('B',0);k=m.pop('z',0);assert not m;groups.setdefault(j,{})[k]=groups.setdefault(j,{}).get(k,Fraction(0))+co
        return trim([QPoly.rational([groups.get(j,{}).get(k,0) for k in range(max(groups.get(j,{}),default=-1)+1)]).mod(W) for j in range(max(groups,default=-1)+1)])
    def trim(v):
        while v and not v[-1]:v.pop()
        return v
    def bp(v):return trim([QPoly.rational(a).mod(W) for a in v])
    def add(a,b):return trim([red((a[i] if i<len(a) else ZERO)+(b[i] if i<len(b) else ZERO)) for i in range(max(len(a),len(b)))])
    def mul(a,b):
        if not a or not b:return []
        out=[ZERO]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]=out[i+j]+x*y
        return trim([red(v) for v in out])
    def scale(a,s):return trim([red(v*s) for v in a])
    assert len(data['euclidean_traces'])==1;t=data['euclidean_traces'][0];left,right=map(bp,t['initial']);assert left==parse_b(core['B_cover']['polynomial']) and right==parse_b(on['universal_compatibility'])
    assert parse_b(core['B_cover']['normalizing_factor'])[0] in inverse_elements
    for i,(q,s) in enumerate(zip(t['quotients'],t['remainder_scales'])):
        q=bp(q);s=QPoly.rational(s);assert s in units;remainder=add(left,[-v for v in mul(q,right)]);assert len(remainder)<len(right) or not remainder;left,right=right,scale(remainder,s);checkpoint('EXACT_INTEGER_EUCLID_'+str(i))
    final=QPoly.rational(t['final_scale']);assert final in units and not right;common=scale(left,final);assert common==bp(t['gcd'])==bp(data['B_gcd'])
    a0,b0=map(QPoly.rational,(data['A0'],data['B0']));assert common==[-b0,ONE]
    D=parse_b(core['A_denominator'])[0];C=parse_b(core['A_constant'])[0];assert D in inverse_elements and not red(D*a0+C)
    direction=list(map(QPoly.rational,data['kernel']['direction']));n=len(direction);assert n==len(source['normal_names'])
    images={**{'e'+str(i):v for i,v in enumerate(direction)},'A':a0,'B':b0};powers={name:[ONE] for name in images};monomials={():ONE}
    def monomial(key):
        if key not in monomials:
            total=ONE
            for name,k in key:
                while len(powers[name])<=k:powers[name].append(red(powers[name][-1]*images[name]))
                total=red(total*powers[name][k])
            monomials[key]=total
        return monomials[key]
    def evaluate(text,scalar=False):
        groups={}
        for co,ex in parse_terms(text):
            k=ex.pop('z',0);assert set(ex)<=set(images);delta=sum(ex.get('e'+str(i),0) for i in range(n)) if scalar else 0;key=(delta,tuple(sorted(ex.items())));groups.setdefault(key,{})[k]=groups.setdefault(key,{}).get(k,Fraction(0))+co
        out=[ZERO]*(max((key[0] for key in groups),default=-1)+1)
        for (delta,key),cs in groups.items():v=QPoly.rational([cs.get(k,0) for k in range(max(cs)+1)]);out[delta]=out[delta]+monomial(key)*v
        return trim([red(v) for v in out])
    matrix=[]
    for i,row in enumerate(module['linear_rows']):
        values=[(evaluate(s) or [ZERO])[0] for s in row['coefficients']];assert not red(sum((x*y for x,y in zip(values,direction)),ZERO));matrix.append(values);checkpoint('EXACT_INTEGER_ORIGINAL_MATRIX_ROW_'+str(i))
    def det(M):
        out=ZERO
        for pp in itertools.permutations(range(len(M))):
            term=ONE.scale((-1)**sum(pp[i]>pp[j] for i in range(len(pp)) for j in range(i+1,len(pp))))
            for i,j in enumerate(pp):term=red(term*M[i][j])
            out=out+term
        return red(out)
    ids=data['kernel']['rows'];free=data['kernel']['free'];cofactors=[]
    for j in range(n):cofactors.append(det([[matrix[i][k] for k in range(n) if k!=j] for i in ids]).scale((-1)**j))
    assert cofactors==list(map(QPoly.rational,data['kernel']['cofactors'])) and cofactors[free] in inverse_elements
    assert all(not red(v-cofactors[free]*w) for v,w in zip(cofactors,direction));checkpoint('EXACT_INTEGER_ACTUAL_COFACTORS_AND_KERNEL')
    for rec in data['original_checks']:
        text=source['rows'][rec['index']]['polynomial'];assert max(sum(m.get('e'+str(i),0) for i in range(n)) for c,m in parse_terms(text))==rec['original_degree'];v=evaluate(text,True);assert v==bp(rec['polynomial'])
        if rec['index']==data['forcing_row']:assert len(v)==2 and not v[0] and v[1] in inverse_elements
        checkpoint('EXACT_INTEGER_ORIGINAL_FORCING_ROW_'+str(rec['index']))
    assert data['forcing_row']==(1 if line=='g_2' else 0);report.update(passed=True,unit_witnesses=len(data['units']),euclidean_steps=len(t['quotients']),actual_matrix_rows=len(matrix),forcing_row=data['forcing_row'],scope='Independent native Python integer/common-denominator arithmetic. All Q coefficient Bezout identities, source Euclid, actual original matrix/kernel and exact unit-linear forcing row. No irreducibility, modular inference, numerical arithmetic, or source FLINT reuse.')
    checkpoint('GUARD_EXACT_INTEGER_CERTIFICATE_COMPLETE')
if __name__=='__main__':main()
