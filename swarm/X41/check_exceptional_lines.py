# Last updated 2026-11-22 18:18 by X41 (Codex), independent assistant
"""Independent Singular arithmetic replay of the -6 and 2 conditional lines.
No Groebner computation. All finite-algebra reductions use the known single
monic modulus. Resultants, norm Bezout, unit inverses and nilpotent identities
are checked exactly; chunked generated source remains below 1.8 MB per file.
"""
import argparse,gzip,json,re,resource,signal,subprocess,time
from pathlib import Path
import affine_gb as files
from parameter_inputs import parse_terms
from singular_log_audit import fatal_messages

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
def read(name):
    p=HERE/'runs'/(name+'.json.gz');return json.loads(gzip.decompress(p.read_bytes())),p
def expanded(text):return re.sub(r'\bx\b','z',text).replace('(','').replace(')','').replace(' ','').replace('+-','-')

def arithmetic_parts(base,polys,stamp):
    """Avoid Singular lexer limits on the very large Bezout rationals."""
    paths=[];lines=[];size=0
    def emit(line):
        nonlocal lines,size
        if size+len(line)>1700000:flush()
        lines.append(line);size+=len(line)+1
    def flush():
        nonlocal lines,size
        if not lines:return
        p=Path(str(base)+'.arithinput'+str(len(paths)).zfill(3)+'.sing')
        p.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(lines)+'\n');paths.append(p);lines=[];size=0
    def integer(name,digits):
        emit(name+'=0;')
        for k in range(0,len(digits),500):
            piece=digits[k:k+500];emit(name+'='+name+'*number(10)^'+str(len(piece))+'+'+(piece.lstrip('0') or '0')+';')
    emit('number bigNum,bigDen,bigCoeff;')
    for i,p in enumerate(polys,1):
        terms=re.findall(r'[+-]?[^+-]+',p);assert ''.join(terms)==p
        emit('I['+str(i)+']=0;');small=''
        def flush_small():
            nonlocal small
            if small:emit('I['+str(i)+']=I['+str(i)+']+('+small.lstrip('+')+');');small=''
        for term in terms:
            m=re.match(r'^([+-]?)([0-9]+)(?:/([0-9]+))?(.*)$',term)
            if m and max(len(m[2]),len(m[3] or '1'))>2000:
                flush_small();integer('bigNum',m[2]);integer('bigDen',m[3] or '1')
                emit('bigCoeff='+('-' if m[1]=='-' else '')+'bigNum/bigDen;')
                emit('I['+str(i)+']=I['+str(i)+']+bigCoeff'+m[4]+';')
            else:
                if len(small)+len(term)>16000:flush_small()
                small+=term
        flush_small()
    flush();return paths

def make(ratio):
    source='guard_ratio2' if ratio==2 else 'gamma_minus6';tag='gamma_ratio2' if ratio==2 else 'gamma_minus6'
    d,sp=read(source);nb,np=read(tag+'_normbezout');e,ep=read(tag+'_exception')
    assert not nb.get('string_shards'),'extend generator for sharded source if needed'
    if ratio!=2:
        # The earlier minus-six artifact predates explicit normalization keys;
        # its source P is already monic and its source remainders degree<8.
        e.setdefault('P_used',d['P8_monic']);e.setdefault('P_scale','1')
        e.setdefault('N_used',[row['remainder'] for row in d['rows']])
        e.setdefault('N_division_quotients',['0','0'])
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/('check_'+tag)
    polynomials=[];decl=[];lookup={}
    def add(name,text):
        polynomials.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polynomials))+'];');lookup[name]=text
        return name
    for name,key in [('F','F'),('G','G'),('bb','b'),('cc','c'),('ee','e'),('ff','f'),('ell','ell')]:add(name,d[key])
    add('Psource',d['R' if ratio==2 else 'P8_monic'])
    if ratio==2:
        for name,key in [('aa','a'),('UU','U'),('VV','V'),('LL','resultant_membership_L'),('graphNorm','graph_resultant')]:add(name,d[key])
    else:
        add('Delta',d['Delta']);add('graphNorm',d['graph_Q8'])
    for i,row in enumerate(d['rows']):
        for name,key in [('HH','H'),('NN','N'),('MM','norm')]:add(name+str(i),row[key])
        add('Clear'+str(i),row['clearing_quotient' if ratio==2 else 'denominator_clearing_quotient'])
        if ratio!=2:
            add('Div'+str(i),row['quotient']);add('Rem'+str(i),row['remainder'])
        add('NormQuot'+str(i),nb['norm_quotients'][i]);add('NormBez'+str(i),nb['bezout'][i])
    if 'target_gcd' in nb:add('NormTarget',nb['target_gcd'])
    else:decl.append('poly NormTarget=('+d['graph_Q8']+')^6;')
    for name,key in [('QQ','Q8_monic'),('Aroot','A0'),('PairGcd','bc_gcd'),('Pused','P_used'),('Pscale','P_scale'),('ThreeGcd','A_three_gcd'),('VerticalGcd','vertical_gcd')]:add(name,e[key])
    for i in range(2):
        add('PairBez'+str(i),e['bc_bezout'][i]);add('Nused'+str(i),e['N_used'][i]);add('Ndiv'+str(i),e['N_division_quotients'][i])
    for i in range(3):
        add('ThreeBez'+str(i),e['A_three_bezout'][i]);add('Vertical'+str(i),e['vertical_polys'][i]);add('VertBez'+str(i),e['vertical_bezout'][i])
    for i,rec in enumerate(e['coefficient_unit_inverses']):
        for name,key in [('Unit','element'),('Inverse','inverse'),('BezQ','bezout_Q'),('BezU','bezout_element')]:add(name+str(i),rec[key])
    # Independent coefficient collection for the divided difference in A.
    vertical_sources=[d['F' if ratio==2 else 'G']]+[r['H'] for r in d['rows']]
    difference_lines=[]
    for j,text in enumerate(vertical_sources):
        groups={}
        for c,mon in parse_terms(text):
            degree=mon.pop('A',0)
            if degree:groups.setdefault(degree,[]).append(str(c)+''.join('*'+n+'^'+str(k) for n,k in mon.items()))
        pieces=[]
        for k,terms in sorted(groups.items()):
            name=add('Coeff'+str(j)+'_'+str(k),'+'.join(terms).replace('+-','-'))
            pieces.append(name+'*('+ '+'.join('A^'+str(k-1-i)+'*Aroot^'+str(i) for i in range(k))+')')
        difference_lines.append('poly Diff'+str(j)+'=reduce('+ '+'.join(pieces)+',modulus);')
    chunks=arithmetic_parts(base,polynomials,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=0,(A,B,z),lp;ideal I;']
    lines+=['execute(read("'+files.ref(p)+'"));' for p in chunks]+decl
    lines+=['proc check(poly f,string label){if(f!=0){ERROR("IDENTITY_FAILED "+label);} }',
      'ideal modulus=QQ;attrib(modulus,"isSB",1);',
      'proc checkmod(poly f,string label){check(reduce(f,modulus),label);}']
    if ratio==2:
        lines += ['check(F-(aa*B^2+bb*B+cc),"F coefficients");check(G-(ee*B^2+ff*B+ell),"G coefficients");',
          'check(aa*G-ee*F-UU*B-VV,"linear relation");',
          'check(aa*Psource-(UU^2+ee*LL)*F+aa*LL*G,"resultant membership");',
          'check(resultant(F,G,B)-Psource,"quadratic resultant");',
          'check(resultant(UU,VV,A)-graphNorm,"graph resultant");',
          'check(reduce(graphNorm,modulus),"graph factor");']
    else:
        lines += ['check(F-bb*B-cc,"F coefficients");check(G-(ee*B^2+ff*B+ell),"G coefficients");',
          'check(13359066277478400*Psource-bb^2*G+(ee*bb*B+ff*bb-ee*cc)*F,"P membership");',
          'poly graphComputed=resultant(bb,cc,A);graphComputed=graphComputed/leadcoef(graphComputed);check(graphComputed-graphNorm,"graph resultant");',
          'check(graphNorm-QQ,"graph factor");if(deg(gcd(QQ,Delta))!=0){ERROR("DELTA_GCD_FAILED");}']
    for i,row in enumerate(d['rows']):
        q=str(i);lead='UU' if ratio==2 else 'bb';linear='(UU*B+VV)' if ratio==2 else 'F';rem='NN'+q if ratio==2 else 'Rem'+q
        lines += ['check('+lead+'^'+str(row['B_degree'])+'*HH'+q+'-NN'+q+'-'+linear+'*Clear'+q+',"denominator clearing '+q+'");']
        if ratio!=2:lines+=['check(NN'+q+'-Div'+q+'*Psource-Rem'+q+',"P remainder '+q+'");']
        lines += ['check(resultant(Psource,'+rem+',A)-MM'+q+',"necessary norm '+q+'");',
          'check(MM'+q+'-NormTarget*NormQuot'+q+',"norm quotient '+q+'");']
    lines += ['check(NormBez0*MM0+NormBez1*MM1-NormTarget,"norm Bezout");',
      'check(NormTarget-'+('z*QQ^4' if ratio==2 else 'QQ^6')+',"norm target factorization");',
      'print("GLOBAL_NORMS_AND_BEZOUT_OK");']
    for i,rec in enumerate(e['coefficient_unit_inverses']):
        q=str(i);lines += ['check(BezQ'+q+'*QQ+BezU'+q+'*Unit'+q+'-1,"coefficient Bezout '+q+'");',
          'checkmod(Inverse'+q+'*Unit'+q+'-1,"coefficient inverse '+q+'");']
    pair=('UU','VV') if ratio==2 else ('bb','cc')
    lines+=['checkmod(PairBez0*'+pair[0]+'+PairBez1*'+pair[1]+'-PairGcd,"pair Bezout");',
      'checkmod(PairGcd-(A-Aroot),"pair gcd root");checkmod(Pused-Pscale*Psource,"P normalization");']
    for i in range(2):
        q=str(i);rem='NN'+q if ratio==2 else 'Rem'+q
        lines+=['checkmod('+rem+'-Ndiv'+q+'*Pused-Nused'+q+',"finite remainder '+q+'");']
    lines += ['checkmod(ThreeBez0*Pused+ThreeBez1*Nused0+ThreeBez2*Nused1-ThreeGcd,"three Bezout");',
      'poly root=A-Aroot;checkmod(ThreeGcd-root^2,"double root gcd");',
      'print("FINITE_ALGEBRA_INVERSES_AND_BEZOUT_OK");']
    for i,src in enumerate(['F' if ratio==2 else 'G','HH0','HH1']):
        lines+=['checkmod(subst('+src+',A,Aroot)-Vertical'+str(i)+',"vertical substitution '+str(i)+'");']
    lines += ['checkmod(VertBez0*Vertical0+VertBez1*Vertical1+VertBez2*Vertical2-1,"vertical unit");']+difference_lines
    for i,src in enumerate(['F' if ratio==2 else 'G','HH0','HH1']):
        lines+=['checkmod('+src+'-Vertical'+str(i)+'-root*Diff'+str(i)+',"divided difference '+str(i)+'");']
    lines+=['poly SS=reduce(VertBez0*'+('F' if ratio==2 else 'G')+'+VertBez1*HH0+VertBez2*HH1,modulus);',
      'poly RR=reduce(VertBez0*Diff0+VertBez1*Diff1+VertBez2*Diff2,modulus);',
      'checkmod(SS-1-root*RR,"S=1+qR");',
      'checkmod(SS*(1-root*RR)+root^2*RR^2-1,"nilpotent unit identity");',
      'if(reduce(SS-1-root*RR+1,modulus)==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("NILPOTENT_UNIT_IDENTITY_OK FAULT_REJECTED");print("EXCEPTIONAL_LINE_CERTIFICATE_COMPLETE");quit;']
    for old,new in [('QQ','ModulusPoly'),('RR','Runit'),('SS','Sunit'),('root','qroot')]:
        lines=[re.sub(r'\b'+old+r'\b',new,line) for line in lines]
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');assert script.stat().st_size<1800000
    return base,script,chunks,{'updated':stamp+' by X41 (Codex)','ratio':ratio,'sources':{files.ref(p):files.sha(p) for p in (sp,np,ep)},
      'source_polynomials':len(polynomials),'coefficient_unit_inverses':len(e['coefficient_unit_inverses']),
      'scope':'Independent exact Singular arithmetic replay; no GB. Known monic one-polynomial modulus reductions, norm resultants, every recorded inverse and explicit nilpotent unit identity.'}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--ratio',type=int,choices=(-6,2),required=True);ap.add_argument('--generate-only',action='store_true');a=ap.parse_args()
    base,script,chunks,report=make(a.ratio)
    if a.generate_only:
        report['state']='generated';report['artifacts']=[files.pack(p) for p in chunks+[script]];Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');return
    log=Path(str(base)+'.solver.txt');start=time.monotonic();peak=0;reason=None
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',files.ref(script)],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            while child.poll() is None:
                try:
                    status=(Path('/proc')/str(child.pid)/'status').read_text();rss=int(re.search(r'VmRSS:\s+(\d+)',status).group(1));peak=max(peak,rss)
                except (FileNotFoundError,AttributeError):pass
                if peak>200000 or time.monotonic()-start>150:
                    reason='LIGHT_MEMORY_LIMIT' if peak>200000 else 'LIGHT_TIMEOUT';osignal=signal.SIGTERM;oskill=__import__('os').killpg
                    oskill(child.pid,osignal)
                    try:child.wait(timeout=5)
                    except subprocess.TimeoutExpired:oskill(child.pid,signal.SIGKILL);child.wait()
                    break
                time.sleep(.1)
        finally:
            if child.poll() is None:child.terminate();child.wait(timeout=5)
    text=log.read_text();fatal=fatal_messages(text);ok=child.returncode==0 and not reason and not fatal and 'EXCEPTIONAL_LINE_CERTIFICATE_COMPLETE' in text
    print(text.rstrip(),flush=True);report.update(passed=ok,seconds=time.monotonic()-start,peak_RSS_KB=peak,limit_reason=reason,fatal_log_messages=fatal)
    report['artifacts']=[files.pack(p) for p in chunks+[script,log]];Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASSED',ok,'SECONDS',round(report['seconds'],3),'PEAK_RSS_KB',peak,'INPUT_CHUNKS',len(chunks),flush=True)
    if not ok:raise SystemExit(75)

if __name__=='__main__':main()
