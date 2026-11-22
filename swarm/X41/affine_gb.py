# Last updated 2026-11-22 18:18 by X41 (Codex)
"""Certified generic-fibre GB from the unconditional five-variable reduction.

No run without parent authorization. Invoke local Python through swarm/sw run.
The default computation is over Q(h0,g0); finite-field variants reject source
denominator primes. liftstd supplies forward membership, lift supplies reverse
membership, and all S-pairs plus matrix identities are checked exactly. Every
coefficient denominator of the saved identities is retained for later analysis:
generic degree does NOT assert flatness on the original guard alone.

Local: SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run X41 swarm/X41/affine_gb.py
       --stage 10 --seconds 10500 --tag affine10_Q_dp
Cluster: python -B swarm/X41/affine_gb.py --stage 10 --seconds 169200
         --tag affine10_Q_dp_cluster  (suggested 1 core,16 GB,48 hours)
Generation/smoke only: --generate-only or --smoke (the latter is a tiny planted
ideal, not the affine system). --replay repeats certificate checks in a fresh
Singular process without computing a GB. --verify-only replays saved artifacts.
"""
import argparse, gzip, hashlib, json, os, re, signal, subprocess, time
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from singular_log_audit import fatal_messages

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
LIMIT=1800000


def ref(path):
    return str(path.relative_to(ROOT))


def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        while block:=f.read(1024*1024):h.update(block)
    return h.hexdigest()


def pack(path):
    """Keep every retained file below 2MB; manifest preserves byte identities."""
    if not path.exists():return None
    rec={'name':path.name,'bytes':path.stat().st_size,'sha256':sha(path)}
    if rec['bytes']<=LIMIT:
        rec['encoding']='raw';rec['parts']=[{'name':path.name,'sha256':rec['sha256']}]
        return rec
    zipped=Path(str(path)+'.gz')
    with path.open('rb') as source,zipped.open('wb') as dst:
        with gzip.GzipFile(fileobj=dst,mode='wb',mtime=0) as out:
            while block:=source.read(1024*1024):out.write(block)
    path.unlink();rec['encoding']='gzip'
    if zipped.stat().st_size<=LIMIT:
        rec['parts']=[{'name':zipped.name,'sha256':sha(zipped)}]
    else:
        rec['parts']=[]
        with zipped.open('rb') as source:
            k=0
            while block:=source.read(LIMIT):
                part=Path(str(zipped)+f'.part{k:04d}');part.write_bytes(block)
                rec['parts'].append({'name':part.name,'sha256':sha(part)});k+=1
        zipped.unlink()
    return rec


def restore(rec,folder):
    target=folder/rec['name']
    if target.exists():
        assert sha(target)==rec['sha256'],'existing artifact differs: '+str(target)
        return target
    assert rec['encoding']=='gzip'
    # Chunk concatenation is streamed; do not load a large certificate into RAM.
    joined=Path(str(target)+'.restore.gz')
    with joined.open('wb') as out:
        for part in rec['parts']:
            p=folder/part['name'];assert sha(p)==part['sha256']
            with p.open('rb') as f:
                while block:=f.read(1024*1024):out.write(block)
    with gzip.open(joined,'rb') as source,target.open('wb') as out:
        while block:=source.read(1024*1024):out.write(block)
    joined.unlink();assert sha(target)==rec['sha256']
    return target


def input_parts(base,polys,stamp,expression_limit=500000):
    """Small executable source pieces, including if one row exceeds 2MB."""
    pieces=[];chunk=[];size=0
    def flush():
        nonlocal chunk,size
        if not chunk:return
        target=Path(str(base)+f'.input{len(pieces):03d}.sing')
        target.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+'\n'.join(chunk)+'\n')
        assert target.stat().st_size<LIMIT
        pieces.append(target);chunk=[];size=0
    for i,p in enumerate(polys,1):
        # Source polynomials are expanded with no parentheses or signed powers.
        terms=re.findall(r'[+-]?[^+-]+',p.replace(' ',''))
        assert ''.join(terms)==p.replace(' ','')
        lines=[f'I[{i}]=0;'];expression=''
        for term in terms:
            if expression and len(expression)+len(term)>expression_limit:
                lines.append(f'I[{i}]=I[{i}]+('+expression.lstrip('+')+');');expression=''
            expression+=term
        if expression:lines.append(f'I[{i}]=I[{i}]+('+expression.lstrip('+')+');')
        for line in lines:
            if size+len(line)+1>LIMIT-100:flush()
            chunk.append(line);size+=len(line)+1
    flush();return pieces


CHECKS=r'''
proc checkCertificate(ideal II, ideal GG, matrix FF, matrix BB)
{
  matrix EE=matrix(II)*FF-matrix(GG);
  if(size(ideal(EE))!=0){ERROR("FORWARD_IDENTITY_FAILED");}
  print("FORWARD_IDENTITY_OK");
  EE=matrix(GG)*BB-matrix(II);
  if(size(ideal(EE))!=0){ERROR("REVERSE_IDENTITY_FAILED");}
  print("REVERSE_IDENTITY_OK");
  // reduce performs division by this list. The S-pairs below CHECK the claim.
  attrib(GG,"isSB",1);
  int i,j,k,n,ct; intvec ei,ej; poly lm,sp,rr;
  for(i=1;i<=size(GG);i++){
    if(GG[i]==0){ERROR("ZERO_BASIS_ENTRY");}
    if(leadcoef(GG[i])!=1){ERROR("NONMONIC_BASIS_ENTRY");}
    for(j=i+1;j<=size(GG);j++){
      ei=leadexp(GG[i]);ej=leadexp(GG[j]);lm=1;
      for(k=1;k<=nvars(basering);k++){
        n=ei[k];if(ej[k]>n){n=ej[k];}lm=lm*var(k)^n;
      }
      sp=(lm/lead(GG[i]))*GG[i]-(lm/lead(GG[j]))*GG[j];
      rr=reduce(sp,GG);
      if(rr!=0){ERROR("BUCHBERGER_FAILED");}ct++;
    }
  }
  print("BUCHBERGER_OK "+string(ct));
  if(size(reduce(II,GG))!=0){ERROR("INPUT_REDUCTION_FAILED");}
  // An injected error must change the checked polynomial identity.
  FF[1,1]=FF[1,1]+1;
  EE=matrix(II)*FF-matrix(GG);
  if(size(ideal(EE))==0){ERROR("FAULT_INJECTION_MISSED");}
  print("FAULT_INJECTION_REJECTED");
}
'''


def dump_procedures(stamp):
    return r'''
proc saveMatrix(matrix AA,string nm,string path)
{
  write(path,"// Last updated STAMP by X41 (Codex)");
  write(path,"matrix "+nm+"["+string(nrows(AA))+"]["+string(ncols(AA))+"];");
  int i,j;
  for(i=1;i<=nrows(AA);i++){for(j=1;j<=ncols(AA);j++){
    if(AA[i,j]!=0){write(path,nm+"["+string(i)+","+string(j)+"]="+string(AA[i,j])+";");}
  }}
}
proc saveDenominators(matrix AA,string nm,string path)
{
  int i,j; poly pp;number dd;
  for(i=1;i<=nrows(AA);i++){for(j=1;j<=ncols(AA);j++){
    pp=AA[i,j];
    while(pp!=0){
      dd=denominator(leadcoef(pp));
      if(dd!=1){write(path,nm+"["+string(i)+","+string(j)+"] "+string(dd));}
      pp=pp-lead(pp);
    }
  }}
}
'''.replace('STAMP',stamp)


def run_child(script,log,seconds,probes=False):
    start=time.monotonic();last=0;limited=False;termination=[]
    def request_stop(signum,frame):termination.append(signum)
    prior={sig:signal.signal(sig,request_stop) for sig in (signal.SIGTERM,signal.SIGINT)}
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',str(script)],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
        print('CHILD_PID',child.pid,'SCRIPT',script.name,flush=True)
        try:
            while child.poll() is None:
                elapsed=time.monotonic()-start
                if elapsed-last>=60:
                    status=Path('/proc')/str(child.pid)/'status'
                    try:mem=[x.strip() for x in status.read_text().splitlines() if x.startswith(('VmRSS:','VmPeak:'))]
                    except FileNotFoundError:mem=[]
                    print('RUNNING',round(elapsed,1),' '.join(mem),'log_bytes',log.stat().st_size,flush=True);last=elapsed
                if elapsed>=seconds or termination:
                    limited=True;os.killpg(child.pid,signal.SIGTERM)
                    try:child.wait(timeout=10)
                    except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
                    break
                time.sleep(1)
        finally:
            if child.poll() is None:
                os.killpg(child.pid,signal.SIGTERM)
                try:child.wait(timeout=10)
                except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
            for sig,handler in prior.items():signal.signal(sig,handler)
    # Output is modest; certificates and denominator streams go to other files.
    raw=log.read_text(errors='replace')
    fatal=fatal_messages(raw)
    bad=bool(fatal)
    markers=['FORWARD_IDENTITY_OK','REVERSE_IDENTITY_OK','BUCHBERGER_OK','FAULT_INJECTION_REJECTED','CERTIFICATE_COMPLETE']
    if probes:markers.append('PROBE_IDENTITIES_OK')
    passed=child.returncode==0 and not bad and all(m in raw for m in markers)
    for line in raw.splitlines():
        if any(m in line for m in markers+['GENERIC_','INPUT_','LIFT_','REVERSE_LIFT','LEX_','PROBE ','error','memory','?']):
            print(line[:1000],flush=True)
    return {'completed':passed,'resource_limit':limited or bool(fatal),'fatal_log_messages':fatal,'returncode':child.returncode,'elapsed_seconds':time.monotonic()-start}


def main():
    assert Path.cwd()==ROOT,'run from the repository root'
    ap=argparse.ArgumentParser()
    ap.add_argument('--stage',type=int,choices=(10,11),default=10)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--order',default='dp')
    ap.add_argument('--seconds',type=int,default=10500)
    ap.add_argument('--tag',default='affine10_Q_dp')
    ap.add_argument('--generate-only',action='store_true')
    ap.add_argument('--smoke',action='store_true')
    ap.add_argument('--replay',action='store_true')
    ap.add_argument('--verify-only',action='store_true')
    ap.add_argument('--candidate-relations',action='store_true',help='check and retain three conjectured low-normal remainders and membership identities')
    a=ap.parse_args()
    assert 1<=a.seconds<=172800 and re.fullmatch(r'[A-Za-z0-9_]+',a.tag)
    assert a.prime==0 or a.prime>7
    assert re.fullmatch(r'(dp|lp|wp\([1-9][0-9]*(,[1-9][0-9]*)*\))',a.order)
    base=HERE/'runs'/a.tag;manifest=Path(str(base)+'.manifest.json')
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    if a.verify_only:
        meta=json.loads(manifest.read_text())
        for rec in meta['artifacts']:restore(rec,base.parent)
        result=run_child(Path(str(base)+'.verify.sing'),Path(str(base)+'.replay.txt'),a.seconds,bool(meta['candidate_relations']))
        meta['replay']=result;meta['updated']=stamp+' by X41 (Codex)'
        meta['artifacts']=[pack(base.parent/r['name']) for r in meta['artifacts']]
        meta['artifacts'].append(pack(Path(str(base)+'.replay.txt')))
        manifest.write_text(json.dumps(meta,indent=2)+'\n')
        raise SystemExit(0 if result['completed'] else 75)
    source=HERE/'runs'/f'affine{a.stage}.json.gz'
    data=json.loads(gzip.decompress(source.read_bytes()))
    names=data['remaining_variables']
    polys=[];labels=[];seen=set()
    for row in data['rows']:
        p=row['polynomial']
        if p not in seen:seen.add(p);polys.append(p);labels.append((row['stage'],row['label']))
    guards=data['guards']
    if a.smoke:
        assert a.tag!='affine10_Q_dp','use a separate smoke tag'
        names=['x','y'];polys=['x^2-h0','y-g0*x','x*y-g0*h0'];guards=[];labels=['planted']*3
    candidates=[
      '2*vr2-g0+4*h0',
      'g0*vs1-8*a2v-8*h0^3+14*h0^2*g0-g0^3-8*h0+6*g0',
      '12*g0*vr3-24*g0*a2v+96*h0*a2v-3*g0^4+18*h0*g0^3+18*h0^2*g0^2-180*h0^3*g0+96*h0^4+16*g0^2-108*h0*g0+96*h0^2']
    if a.smoke:candidates=['y-g0*x','x^2-h0','x']
    if a.order.startswith('wp('):assert len(a.order[3:-1].split(','))==len(names)
    for label,p in [('row '+str(i),p) for i,p in enumerate(polys)]+[('guard',g) for g in guards]:
        terms=parse_terms(p)
        for co,mon in terms:
            assert set(mon)<=set(names)|{'h0','g0'}
            if a.prime and co.denominator%a.prime==0:raise ValueError(f'BAD PRIME in {label}')
        if label=='guard' and a.prime and not any(co.numerator%a.prime for co,mon in terms):
            raise ValueError('BAD PRIME: guard vanishes identically')
    pieces=input_parts(base,polys,stamp)
    ring=f'ring R=({a.prime},h0,g0),('+','.join(names)+'),'+a.order+';'
    preamble=['// Last updated '+stamp+' by X41 (Codex)','short=0; option(redSB);',ring,'ideal I;']
    preamble+=['execute(read("'+ref(p)+'"));' for p in pieces]
    Gpath=Path(str(base)+'.G.sing');Tpath=Path(str(base)+'.T.sing');Upath=Path(str(base)+'.U.sing')
    denpath=Path(str(base)+'.denominators.txt');basispath=Path(str(base)+'.staircase.txt')
    artifacts=[Gpath,Tpath,Upath,denpath,basispath]
    probe_paths=[Path(str(base)+suffix) for suffix in ('.PM.sing','.RM.sing','.VV.sing')]
    if a.candidate_relations:artifacts+=probe_paths
    for p in artifacts:
        if p.exists():raise FileExistsError('Refusing stale certificate artifact; choose a fresh tag: '+ref(p))
    body=preamble+[CHECKS,dump_procedures(stamp),
      'print("INPUT_ROWS "+string(size(I)));',
      'matrix TT; print("LIFT_STARTED"); ideal G=liftstd(I,TT); print("LIFT_FINISHED");',
      'int i,j;number lc;',
      'for(j=1;j<=size(G);j++){lc=leadcoef(G[j]);G[j]=G[j]/lc;for(i=1;i<=nrows(TT);i++){TT[i,j]=TT[i,j]/lc;}}',
      'attrib(G,"isSB",1);',
      'print("GENERIC_DIM "+string(dim(G))+" BASIS_SIZE "+string(size(G))+" VDIM "+string(vdim(G)));',
      'saveMatrix(matrix(G),"GM","'+ref(Gpath)+'");',
      'saveMatrix(TT,"TT","'+ref(Tpath)+'");',
      'print("REVERSE_LIFT_STARTED"); matrix UU=lift(G,I); print("REVERSE_LIFT_FINISHED");',
      'saveMatrix(UU,"UU","'+ref(Upath)+'");',
      'checkCertificate(I,G,TT,UU);',
      'write("'+ref(denpath)+'","Last updated '+stamp+' by X41 (Codex); coefficient denominators, all must be units");',
      'saveDenominators(matrix(I),"I","'+ref(denpath)+'");',
      'saveDenominators(matrix(G),"G","'+ref(denpath)+'");',
      'saveDenominators(TT,"TT","'+ref(denpath)+'");',
      'saveDenominators(UU,"UU","'+ref(denpath)+'");',
      'if(dim(G)==0){write("'+ref(basispath)+'",kbase(G));}']
    probe_checks=[
      'matrix PE=matrix(G)*VV-PM+RM;',
      'if(size(ideal(PE))!=0){ERROR("PROBE_IDENTITY_FAILED");}',
      'int pi;for(pi=1;pi<=ncols(PM);pi++){print("PROBE "+string(pi)+" ZERO_REMAINDER "+string(RM[1,pi]==0));}',
      'print("PROBE_IDENTITIES_OK");']
    if a.candidate_relations:
        body+=['matrix PM[1][3]='+','.join(candidates)+';',
          'matrix RM[1][3];matrix VV[size(G)][3];matrix vc;ideal pc;int ci,cj;',
          'for(ci=1;ci<=3;ci++){RM[1,ci]=reduce(PM[1,ci],G);pc=PM[1,ci]-RM[1,ci];if(size(pc)!=0){vc=lift(G,pc);for(cj=1;cj<=size(G);cj++){VV[cj,ci]=vc[cj,1];}}}']
        body+=probe_checks
        for nm,path in zip(('PM','RM','VV'),probe_paths):
            body+=['saveMatrix('+nm+',"'+nm+'","'+ref(path)+'");',
                   'saveDenominators('+nm+',"'+nm+'","'+ref(denpath)+'");']
    body+=['print("CERTIFICATE_COMPLETE");','quit;']
    driver=Path(str(base)+'.sing');driver.write_text('\n'.join(body)+'\n')
    replay=preamble+[CHECKS,'execute(read("'+ref(Gpath)+'"));','ideal G=ideal(GM);',
      'execute(read("'+ref(Tpath)+'"));','execute(read("'+ref(Upath)+'"));',
      'checkCertificate(I,G,TT,UU);']
    if a.candidate_relations:
        replay+=['execute(read("'+ref(path)+'"));' for path in probe_paths]+probe_checks
    replay+=['print("CERTIFICATE_COMPLETE");','quit;']
    verifier=Path(str(base)+'.verify.sing');verifier.write_text('\n'.join(replay)+'\n')
    meta={'updated':stamp+' by X41 (Codex)','source':ref(source),
      'source_sha256':sha(source),'driver_sha256':sha(driver),'stage':a.stage,'prime':a.prime,
      'order':a.order,'variables':names,'input_rows':len(polys),'input_row_labels':labels,
      'source_guards':guards,'seconds':a.seconds,'smoke':a.smoke,
      'candidate_relations':candidates if a.candidate_relations else [],
      'scope':'Generic fibre only until every coefficient denominator is factored and its zero locus handled. Certificate checks use Singular exact arithmetic; independent checker/referee still required.',
      'escalation':'Local timeout/memory is not a mathematical result. Use SW_TIMEOUT10800/SW_MEM_GB6, then cluster 1 core16GB48h or more.'}
    print('PREPARED',ref(base),'source_sha256',meta['source_sha256'],'driver_sha256',meta['driver_sha256'],
          'rows',len(polys),'variables',names,'prime',a.prime,'order',a.order,flush=True)
    if a.generate_only:
        meta['state']='generated';meta['artifacts']=[pack(p) for p in pieces+[driver,verifier]]
        manifest.write_text(json.dumps(meta,indent=2)+'\n');return
    log=Path(str(base)+'.solver.txt');result=run_child(driver,log,a.seconds,a.candidate_relations)
    meta['run']=result;extra=[]
    remaining=a.seconds-result['elapsed_seconds']
    if a.replay and result['completed'] and remaining>=1:
        rlog=Path(str(base)+'.replay.txt');meta['replay']=run_child(verifier,rlog,int(remaining),a.candidate_relations);extra.append(rlog)
    meta['artifacts']=[rec for p in pieces+[driver,verifier,log]+artifacts+extra if (rec:=pack(p)) is not None]
    meta['updated']=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
    manifest.write_text(json.dumps(meta,indent=2)+'\n')
    print('STATUS',result,'MANIFEST',ref(manifest),flush=True)
    if not result['completed']:
        print('RESOURCE_OR_SOLVER_INTERRUPTION: preserve artifacts and escalate; not a mathematical result.',flush=True)
        raise SystemExit(75)
    if a.replay and not meta.get('replay',{}).get('completed',False):raise SystemExit(75)


if __name__=='__main__':main()
