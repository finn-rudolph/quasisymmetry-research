# Last updated 2026-11-22 20:02 by X41 (Codex), independent assistant
"""Independent weighted-source and finite-algebra gcd divisibility checks.
Complements check_exceptional_lines.py without repeating resultants or Bezout.
"""
import gzip,json,re,subprocess,time
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded,read as read_certificate
import affine_gb as files
from singular_log_audit import fatal_messages

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def read(name):return read_certificate(name)[0]
def weighted(text,ratio,W,names):
    terms={}
    for co,mon in parse_terms(text):
        powers=[mon.get(n,0) for n in names];assert set(mon)<=set(names)
        ih,ig,ix,iy=powers
        if ratio==0 and ih:continue
        gap=W-ih-ig-3*ix-5*iy;assert gap>=0 and gap%2==0
        key=(ix,iy,gap//2);terms[key]=terms.get(key,Fraction(0))+co*(1 if ratio==0 else ratio**ig)
    return '+'.join(str(co)+''.join('*'+n+'^'+str(k) for n,k in zip(('A','B','z'),m) if k) for m,co in sorted(terms.items()) if co).replace('+-','-')

def main():
    start=time.monotonic();quads=HERE/'runs'/'quadratic_elimination.json';candidates=HERE/'runs'/'candidate_presentation.json'
    q=json.loads(quads.read_text());c=json.loads(candidates.read_text());polys=[];checks=[];decl=[];sources=[quads,candidates]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];')
    forward_reduce=HERE/'runs'/'candidate_forward_reduce.json';direct=json.loads(forward_reduce.read_text())
    for ratio,tag in [(-6,'minus6'),(2,'ratio2'),(0,'hzero_original')]:
        source='gamma_minus6' if ratio==-6 else ('guard_ratio2' if ratio==2 else 'guard_hzero_original');d=read(source);e=read('gamma_'+tag+'_exception')
        sources += [HERE/'runs'/(source+'.json.gz'),HERE/'runs'/('gamma_'+tag+'_exception.json.gz')]
        labels=('D[0,0,7]','D[6,0,1]')
        originals=[q['F'],q['G']]+[next(row['poly'] for row in c['residual'] if row['stage']==11 and row['label']==lab) for lab in labels]
        if ratio==0:originals=[q['F'],q['G']]+[next(row['H'] for row in direct['nonzero_remainders'] if row['label']==lab) for lab in labels]
        stored=[d['F'],d['G']]+[row['H'] for row in d['rows']]
        for i,(f,g,W) in enumerate(zip(originals,stored,(11,14,16,16) if ratio==0 else (11,14,18,18))):
            name=tag+str(i);add(name+'old',weighted(f,ratio,W,q['names']));add(name+'new',g)
            checks+=['if('+name+'old!='+name+'new){ERROR("WEIGHTED_SOURCE_FAILED '+name+'");}']
        add(tag+'Q',e['Q8_monic']);add(tag+'root',e['A0']);add(tag+'P',e.get('P_used',d.get('P8_monic','0')))
        for i,name in enumerate(('b','c') if ratio==-6 else ('U','V')):add(tag+'pair'+str(i),d[name])
        used=e.get('N_used',[row.get('remainder','0') for row in d['rows']])
        for i,n in enumerate(used):add(tag+'N'+str(i),n)
        checks += ['ideal '+tag+'mod='+tag+'Q;attrib('+tag+'mod,"isSB",1);']
        for i in range(2):checks+=['if(reduce(subst('+tag+'pair'+str(i)+',A,'+tag+'root),'+tag+'mod)!=0){ERROR("PAIR_DIVISIBILITY_FAILED");}']
        for suffix in ('P','N0','N1'):
            name=tag+suffix
            checks += ['if(reduce(subst('+name+',A,'+tag+'root),'+tag+'mod)!=0){ERROR("DOUBLE_ROOT_VALUE_FAILED");}',
              'if(reduce(subst(diff('+name+',A),A,'+tag+'root),'+tag+'mod)!=0){ERROR("DOUBLE_ROOT_DERIVATIVE_FAILED");}']
        checks+=['print("WEIGHTED_SOURCE_AND_MONIC_GCD_DIVISIBILITY_OK '+tag+'");']
    # Verify all original-forward row reductions and the legacy h^2 factor.
    forward=HERE/'runs'/'candidate_forward.json';fd=json.loads(forward.read_text())
    comparison=HERE/'runs'/'candidate_compare.json';cmp=json.loads(comparison.read_text())
    assert direct['source_forward_sha256']==files.sha(forward)
    assert cmp['source_forward_reduce_sha256']==files.sha(forward_reduce)
    sources += [forward,forward_reduce,comparison]
    def original(text):
        for old,new in [('h0','h'),('g0','g'),('a2v','A'),('a3v','B')]:text=re.sub(r'\b'+old+r'\b',new,text)
        return text
    add('Forig',original(direct['F']));add('Gorig',original(direct['G']))
    assert len(fd['rows'])==len(direct['rows'])==87
    nonzero=[]
    for i,(row,rec) in enumerate(zip(fd['rows'],direct['rows'])):
        assert (row['stage'],row['label'])==(rec['stage'],rec['label'])
        for name,key,src in [('N','numerator',row),('CF','F_multiplier',rec),('CG','G_multiplier',rec),('H','remainder',rec),('CH','remainder_multiplier',rec)]:add('Row'+str(i)+name,original(src[key]))
        prefix='Row'+str(i)
        checks += ['if(g^2*'+prefix+'N-'+prefix+'CF*Forig-'+prefix+'CG*Gorig-'+prefix+'CH*'+prefix+'H!=0){ERROR("ORIGINAL_FORWARD_REDUCTION_FAILED '+str(i)+'");}']
        if rec['remainder']!='0':
            nonzero.append(rec['label']);terms=parse_terms(rec['remainder_multiplier'])
            assert len(terms)==1 and set(terms[0][1])<={'g0'} and terms[0][0]
    assert nonzero==['D[0,0,7]','D[6,0,1]']
    for i,rec in enumerate(cmp['comparisons']):
        for name,key in [('Old','old'),('New','new'),('CF','F_multiplier'),('CG','G_multiplier'),('CN','new_multiplier')]:add('Cmp'+str(i)+name,original(rec[key]))
        prefix='Cmp'+str(i)
        checks += ['if(g^2*'+prefix+'Old-'+prefix+'CF*Forig-'+prefix+'CG*Gorig-'+prefix+'CN*'+prefix+'New!=0){ERROR("OLD_NEW_COMPARISON_FAILED");}',
          'if('+prefix+'CN-(1/960)*h^2*g^2!=0){ERROR("H_SQUARED_FACTOR_FAILED");}',
          'if(subst('+prefix+'Old,h,0)-'+('1' if i==0 else '(-1)')+'*g^2*(16*A-9*g)*subst(Forig,h,0)!=0){ERROR("LEGACY_HZERO_MULTIPLE_FAILED");}']
    checks += ['print("ALL_87_FORWARD_REDUCTIONS_AND_LEGACY_H_SQUARED_FACTOR_OK");']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/'check_exceptional_sources'
    chunks=arithmetic_parts(base,polys,stamp)
    script=Path(str(base)+'.sing');lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(A,B,z,h,g,b8),lp;ideal I;']
    lines+=['execute(read("'+files.ref(p)+'"));' for p in chunks]+decl+checks+['print("SOURCE_CERTIFICATE_COMPLETE");quit;']
    script.write_text('\n'.join(lines)+'\n');run=subprocess.run(['Singular','-q',files.ref(script)],capture_output=True,text=True,timeout=60)
    text=run.stdout+run.stderr;log=Path(str(base)+'.solver.txt');log.write_text(text);fatal=fatal_messages(text)
    ok=run.returncode==0 and not fatal and 'SOURCE_CERTIFICATE_COMPLETE' in text
    out={'updated':stamp+' by X41 (Codex)','passed':ok,'seconds':time.monotonic()-start,
      'sources':{files.ref(p):files.sha(p) for p in sources},'artifacts':[files.pack(p) for p in chunks+[script,log]],'fatal_log_messages':fatal}
    Path(str(base)+'.json').write_text(json.dumps(out,indent=2)+'\n');print(text.rstrip());print('PASSED',ok,'SECONDS',round(out['seconds'],3))
    if not ok:raise SystemExit(1)

if __name__=='__main__':main()
