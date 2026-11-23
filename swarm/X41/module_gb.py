# Last updated 2026-11-22 21:29 by X41 (Codex), independent assistant
"""Exact module certificates for the fourteen necessary cubic consequences.

Only toy and fixed-parameter runs are authorized locally. Generic generation is
cheap; executing it additionally requires --allow-generic. No ideal completion
of the original 260 maximal minors is used. A returned module basis is checked
by two matrix identities, all module S-pairs, and an independent staircase
count; its small-presentation maximal minors are retained with exact replay.
"""
import argparse,gzip,json,os,re,signal,subprocess,time
from fractions import Fraction
from pathlib import Path
import affine_gb as files
from parameter_inputs import parse_terms
from singular_log_audit import fatal_messages

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent

CHECKS=r'''
proc minor3(matrix M,int a,int b,int c)
{
  return(M[1,a]*(M[2,b]*M[3,c]-M[2,c]*M[3,b])
        -M[1,b]*(M[2,a]*M[3,c]-M[2,c]*M[3,a])
        +M[1,c]*(M[2,a]*M[3,b]-M[2,b]*M[3,a]));
}
proc checkModule(module MM,module GG,matrix FF,matrix BB,matrix FM)
{
  matrix EE=matrix(MM)*FF-matrix(GG);
  if(size(ideal(EE))!=0){ERROR("FORWARD_IDENTITY_FAILED");}
  print("FORWARD_IDENTITY_OK");
  EE=matrix(GG)*BB-matrix(MM);
  if(size(ideal(EE))!=0){ERROR("REVERSE_IDENTITY_FAILED");}
  print("REVERSE_IDENTITY_OK");
  if(nrows(matrix(MM))!=3 || nrows(matrix(GG))!=3){ERROR("WRONG_AMBIENT_RANK");}
  attrib(GG,"isSB",1);
  int i,j,k,n,ct,co;intvec ei,ej;poly lm,mi,mj;vector sp,rr;
  for(i=1;i<=size(GG);i++){
    if(GG[i]==0 || leadcoef(GG[i])!=1){ERROR("ZERO_OR_NONMONIC_BASIS_VECTOR");}
    ei=leadexp(GG[i]);mi=leadmonom(GG[i])[ei[3],1];
    for(j=i+1;j<=size(GG);j++){
      ej=leadexp(GG[j]);
      if(ei[3]==ej[3]){
        mj=leadmonom(GG[j])[ej[3],1];lm=1;
        for(k=1;k<=2;k++){n=ei[k];if(ej[k]>n){n=ej[k];}lm=lm*var(k)^n;}
        sp=(lm/mi)*GG[i]-(lm/mj)*GG[j];rr=reduce(sp,GG);
        if(rr!=0){ERROR("MODULE_S_PAIR_FAILED");}ct++;
      }
    }
  }
  print("BUCHBERGER_OK "+string(ct));
  if(size(reduce(MM,GG))!=0){ERROR("MODULE_INPUT_REDUCTION_FAILED");}
  matrix XX=FF;XX[1,1]=XX[1,1]+1;
  EE=matrix(MM)*XX-matrix(GG);
  if(size(ideal(EE))==0){ERROR("FAULT_INJECTION_MISSED");}
  print("FAULT_INJECTION_REJECTED");
  matrix GM=matrix(GG);int minorindex=0;
  for(i=1;i<=ncols(GM);i++){for(j=i+1;j<=ncols(GM);j++){for(k=j+1;k<=ncols(GM);k++){
    minorindex++;if(FM[1,minorindex]!=minor3(GM,i,j,k)){ERROR("FITTING_MINOR_FAILED");}
  }}}
  if(minorindex!=ncols(FM)){ERROR("FITTING_COUNT_FAILED");}
  print("FITTING_MINORS_OK "+string(minorindex));
  // Independent standard-monomial count in each of the three components.
  // No calls to kbase/hilb/vdim are used in this count.
  int dd,dimco,found,unit,pureA,pureB,pos,nxt,threshold;dd=-1;
  bigint length;length=0;bigint area;
  for(co=1;co<=3;co++){
    found=0;unit=0;pureA=-1;pureB=-1;
    for(i=1;i<=size(GG);i++){
      ei=leadexp(GG[i]);
      if(ei[3]==co){
        found=1;if(ei[1]==0 && ei[2]==0){unit=1;}
        if(ei[2]==0 && (pureA<0 || ei[1]<pureA)){pureA=ei[1];}
        if(ei[1]==0 && (pureB<0 || ei[2]<pureB)){pureB=ei[2];}
      }
    }
    dimco=1;if(!found){dimco=2;}
    if(pureA>=0 && pureB>=0){dimco=0;}
    if(unit){dimco=-1;}
    if(dimco>dd){dd=dimco;}
    if(dimco==0){
      pos=0;
      while(pos<pureA){
        nxt=pureA;threshold=pureB;
        for(i=1;i<=size(GG);i++){
          ei=leadexp(GG[i]);if(ei[3]==co){
            if(ei[1]<=pos && ei[2]<threshold){threshold=ei[2];}
            if(ei[1]>pos && ei[1]<nxt){nxt=ei[1];}
          }
        }
        area=nxt-pos;area=area*threshold;length=length+area;pos=nxt;
      }
    }
    print("COMPONENT_DIM "+string(co)+" "+string(dimco));
  }
  if(dd!=dim(GG)){ERROR("MODULE_DIMENSION_DISAGREEMENT");}
  if(dd<=0 && length!=vdim(GG)){ERROR("MODULE_LENGTH_DISAGREEMENT");}
  print("MODULE_DIMENSION "+string(dd));
  if(dd<=0){print("MODULE_LENGTH "+string(length));}
  else{print("MODULE_POSITIVE_DIMENSION_NO_FINITE_LENGTH");}
  for(i=1;i<=size(GG);i++){print("LEADING_VECTOR "+string(leadexp(GG[i])));}
}
'''

DUMP=r'''
proc saveMatrix(matrix AA,string nm,string path)
{
  write(path,"// Last updated STAMP by X41 (Codex), module certificate");
  write(path,"matrix "+nm+"["+string(nrows(AA))+"]["+string(ncols(AA))+"];");
  int i,j;poly pp,chunk;string lhs;
  for(i=1;i<=nrows(AA);i++){for(j=1;j<=ncols(AA);j++){
    pp=AA[i,j];chunk=0;lhs=nm+"["+string(i)+","+string(j)+"]";
    while(pp!=0){
      chunk=chunk+lead(pp);pp=pp-lead(pp);
      if(size(string(chunk))>100000 || pp==0){
        write(path,lhs+"="+lhs+"+("+string(chunk)+");");chunk=0;
      }
    }
  }}
}
proc saveDenominators(matrix AA,string nm,string path)
{
  int i,j;poly pp;number dd;
  for(i=1;i<=nrows(AA);i++){for(j=1;j<=ncols(AA);j++){
    pp=AA[i,j];while(pp!=0){
      dd=denominator(leadcoef(pp));
      if(dd!=1){write(path,nm+"["+string(i)+","+string(j)+"] "+string(dd));}
      pp=pp-lead(pp);
    }
  }}
}
'''

def specialized(text,fixed):
    result={}
    for c,mon in parse_terms(text):
        assert set(mon)<={'A','B','r','z'}
        for v,x in zip(('r','z'),fixed):c*=x**mon.pop(v,0)
        e=tuple(mon.get(v,0) for v in ('A','B'))
        result[e]=result.get(e,Fraction(0))+c
    return '+'.join(str(c)+''.join('*'+v+'^'+str(k) for v,k in zip(('A','B'),e) if k)
                    for e,c in sorted(result.items()) if c).replace('+-','-') or '0'

def run(script,log,seconds,rss_limit):
    start=time.monotonic();last=0;peak=0;reason=None;termination=[]
    def stop(sig,frame):termination.append(sig)
    prior={sig:signal.signal(sig,stop) for sig in (signal.SIGTERM,signal.SIGINT)}
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',files.ref(script)],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
        print('MODULE_CHILD_PID',child.pid,'SCRIPT',files.ref(script),flush=True)
        try:
            while child.poll() is None:
                try:
                    status=(Path('/proc')/str(child.pid)/'status').read_text()
                    peak=max(peak,int(re.search(r'VmRSS:\s+(\d+)',status).group(1)))
                except (FileNotFoundError,AttributeError):pass
                elapsed=time.monotonic()-start
                if elapsed-last>=30:
                    print('RUNNING_SECONDS',round(elapsed,1),'PEAK_RSS_KB',peak,'LOG_BYTES',log.stat().st_size,flush=True);last=elapsed
                if elapsed>=seconds or peak>rss_limit or termination:
                    reason='TIME_LIMIT' if elapsed>=seconds else ('RSS_LIMIT' if peak>rss_limit else 'SIGNAL')
                    os.killpg(child.pid,signal.SIGTERM)
                    try:child.wait(timeout=5)
                    except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
                    break
                time.sleep(.1)
        finally:
            if child.poll() is None:
                os.killpg(child.pid,signal.SIGTERM)
                try:child.wait(timeout=5)
                except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
            for sig,handler in prior.items():signal.signal(sig,handler)
    raw=log.read_text(errors='replace');fatal=fatal_messages(raw)
    markers=['FORWARD_IDENTITY_OK','REVERSE_IDENTITY_OK','BUCHBERGER_OK','FAULT_INJECTION_REJECTED','FITTING_MINORS_OK','CERTIFICATE_COMPLETE']
    passed=child.returncode==0 and reason is None and not fatal and all(m in raw for m in markers)
    for line in raw.splitlines():
        if any(m in line for m in markers+['MODULE_','COMPONENT_','LEADING_','LIFT_','error','memory','?']):print(line[:800],flush=True)
    dim=re.search(r'^MODULE_DIMENSION (-?\d+)$',raw,re.M);length=re.search(r'^MODULE_LENGTH (\d+)$',raw,re.M)
    return {'passed':passed,'elapsed_seconds':time.monotonic()-start,'peak_RSS_KB':peak,'limit_reason':reason,
            'returncode':child.returncode,'fatal_log_messages':fatal,
            'quotient_dimension':int(dim[1]) if passed and dim else None,
            'quotient_length':int(length[1]) if passed and length else None}

def main():
    assert Path.cwd()==ROOT,'run from repository root'
    ap=argparse.ArgumentParser();ap.add_argument('--tag',default='module_Q_generic')
    ap.add_argument('--fixed',nargs=2);ap.add_argument('--toy',choices=('finite','positive','unit'))
    ap.add_argument('--prime',type=int,default=0);ap.add_argument('--order',choices=('component','term'),default='component')
    ap.add_argument('--generate-only',action='store_true');ap.add_argument('--execute-generated',action='store_true')
    ap.add_argument('--verify-only',action='store_true');ap.add_argument('--replay',action='store_true')
    ap.add_argument('--resume-lift',action='store_true',help='with execute-generated, resume from saved Basis and Forward')
    ap.add_argument('--allow-generic',action='store_true');ap.add_argument('--seconds',type=int,default=120)
    ap.add_argument('--rss-mb',type=int,default=195);a=ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_]+',a.tag) and 1<=a.seconds<=172800 and a.rss_mb>=20
    assert not (a.fixed and a.toy) and sum((a.execute_generated,a.verify_only,a.generate_only))<=1
    assert not a.resume_lift or a.execute_generated
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    base=HERE/'runs'/a.tag;manifest=Path(str(base)+'.manifest.json')
    suffixes=('.basis.sing','.forward.sing','.reverse.sing','.fitting.sing','.denominators.txt')
    outputs=[Path(str(base)+s) for s in suffixes]
    if a.execute_generated or a.verify_only:
        meta=json.loads(manifest.read_text());assert meta['driver_sha256']==files.sha(Path(__file__)),'driver changed; regenerate intentionally'
        for source,digest in meta['sources'].items():assert files.sha(ROOT/source)==digest,'source changed'
        for rec in meta['artifacts']:files.restore(rec,base.parent)
    else:
        assert not manifest.exists(),'use a new tag or explicit execute-generated/verify-only'
        source=HERE/'runs/scaled_offset_module_cubic.json.gz';raw=json.loads(gzip.decompress(source.read_bytes()))
        assert raw['names']==['A','B','r','z'] and len(raw['linear_consequences'])==14
        sources={files.ref(source):files.sha(source)}
        for name in ('scaled_offsets_full','scaled_affine11','affine11'):
            path=HERE/'runs'/(name+'.json.gz');sources[files.ref(path)]=files.sha(path)
        assert raw['source_sha256']==sources['swarm/X41/runs/scaled_offsets_full.json.gz']
        columns=[rec['coefficients'] for rec in raw['linear_consequences']]
        ids=[rec['id'] for rec in raw['linear_consequences']]
        fixed=[Fraction(x) for x in a.fixed] if a.fixed else None
        if fixed:
            r,z=fixed;assert r*z*(r+8)*(r+16)*(r-2)*(r-8)!=0
            if a.prime:assert all(x.denominator%a.prime for x in fixed)
            columns=[[specialized(s,fixed) for s in col] for col in columns]
        if a.toy:
            columns=[['r','0','0'],['0','z','0'],['0','0','A-r']]
            if a.toy=='finite':columns.append(['0','0','B^3+z*B+1'])
            if a.toy=='unit':columns.append(['0','0','1'])
            ids=['toy'+str(i) for i in range(len(columns))]
        dropped=[ids[i] for i,c in enumerate(columns) if all(s=='0' for s in c)]
        kept=[i for i,c in enumerate(columns) if not all(s=='0' for s in c)]
        ids=[ids[i] for i in kept];columns=[columns[i] for i in kept]
        assert columns and any(s!='0' for s in columns[0])
        assert a.prime==0 or a.prime>7
        for col in columns:
            for s in col:
                assert all(set(mon)<={'A','B','r','z'} and (not a.prime or co.denominator%a.prime) for co,mon in parse_terms(s))
        coeff=str(a.prime) if fixed else '('+str(a.prime)+',r,z)'
        order='(c,dp)' if a.order=='component' else '(dp,c)'
        ring='ring R='+coeff+', (A,B), '+order+';option(redSB);short=0;'
        scalars=[col[j] for j in range(3) for col in columns]
        parts=files.input_parts(base,scalars,stamp,expression_limit=150000)
        source_lines=['// Last updated '+stamp+' by X41 (Codex)',ring,'ideal I;']
        source_lines+=['execute(read("'+files.ref(p)+'"));' for p in parts]
        source_lines+=['matrix Source[3]['+str(len(columns))+'];']
        source_lines+=['Source['+str(j+1)+','+str(i+1)+']=I['+str(j*len(columns)+i+1)+'];' for j in range(3) for i in range(len(columns))]
        source_lines+=['module M=module(Source);']
        source_script=Path(str(base)+'.source.sing');source_script.write_text('\n'.join(source_lines)+'\n')
        checks=Path(str(base)+'.checks.sing');checks.write_text('// Last updated '+stamp+' by X41 (Codex)\n'+CHECKS)
        load=['// Last updated '+stamp+' by X41 (Codex)','execute(read("'+files.ref(source_script)+'"));','execute(read("'+files.ref(checks)+'"));']
        prefix=load+[DUMP.replace('STAMP',stamp)]
        compute=prefix+['matrix Forward;print("LIFT_START");module G=liftstd(M,Forward);print("LIFT_DONE "+string(size(G)));',
          'int i,j,k;number lc;for(j=1;j<=size(G);j++){lc=leadcoef(G[j]);if(lc==0){ERROR("ZERO_VECTOR_AFTER_LIFT");}if(lc!=1){G[j]=G[j]/lc;for(i=1;i<=nrows(Forward);i++){Forward[i,j]=Forward[i,j]/lc;}}}',
          'matrix Basis=matrix(G);']
        for nm,path in zip(('Basis','Forward'),outputs[:2]):compute+=['saveMatrix('+nm+',"'+nm+'","'+files.ref(path)+'");']
        resume=prefix+['execute(read("'+files.ref(p)+'"));' for p in outputs[:2]]
        resume+=['module G=module(Basis);int i,j,k;if(size(ideal(Source*Forward-Basis))!=0){ERROR("RESUME_FORWARD_IDENTITY_FAILED");}print("RESUMED_CERTIFIED_FORWARD_LIFT");']
        finish=['attrib(G,"isSB",1);list reverseDivision=division(M,G);matrix Reverse=reverseDivision[1];matrix divIdentity[size(M)][size(M)];for(i=1;i<=size(M);i++){divIdentity[i,i]=1;}if(size(reverseDivision[2])!=0 || size(ideal(reverseDivision[3]-divIdentity))!=0){ERROR("REVERSE_DIVISION_FAILED");}print("REVERSE_DIVISION_DONE");',
          'saveMatrix(Reverse,"Reverse","'+files.ref(outputs[2])+'");',
          'int n=size(G);if(n<3){ERROR("TOO_FEW_GENERATORS_FOR_EXPECTED_FULL_RANK_MODULE");}int total=(n*(n-1)*(n-2)) div 6;matrix Fitting[1][total];int index=0;',
          'for(i=1;i<=n;i++){for(j=i+1;j<=n;j++){for(k=j+1;k<=n;k++){index++;Fitting[1,index]=minor3(Basis,i,j,k);}}}',
          'checkModule(M,G,Forward,Reverse,Fitting);']
        finish+=['saveMatrix(Fitting,"Fitting","'+files.ref(outputs[3])+'");',
          'write("'+files.ref(outputs[4])+'","Last updated '+stamp+' by X41 (Codex); every coefficient denominator, repetitions retained");']
        for nm in ('Source','Basis','Forward','Reverse','Fitting'):finish+=['saveDenominators('+nm+',"'+nm+'","'+files.ref(outputs[4])+'");']
        finish+=['print("CERTIFICATE_COMPLETE");quit;']
        compute+=finish;resume+=finish
        script=Path(str(base)+'.compute.sing');script.write_text('\n'.join(compute)+'\n')
        resume_script=Path(str(base)+'.resume.sing');resume_script.write_text('\n'.join(resume)+'\n')
        verify=load+['execute(read("'+files.ref(p)+'"));' for p in outputs[:4]]
        verify+=['module G=module(Basis);checkModule(M,G,Forward,Reverse,Fitting);print("CERTIFICATE_COMPLETE");quit;']
        verifier=Path(str(base)+'.verify.sing');verifier.write_text('\n'.join(verify)+'\n')
        meta={'updated':stamp+' by X41 (Codex)','driver_sha256':files.sha(Path(__file__)),
          'mode':('toy_'+a.toy) if a.toy else ('fixed' if fixed else 'generic'),'sources':sources,
          'source_ids':ids,'dropped_zero_columns':dropped,'fixed_parameters':[str(x) for x in fixed] if fixed else None,
          'coefficient_field':coeff,'module_order':order,'original_guard':'z*r*(r+8)*(r+16)*(r-2)*(r-8)',
          'interpretation':'Necessary module only. Generic finite support is not yet a full resonance classification. All output coefficient denominators must be retained as additional specialization guards.',
          'artifacts':[files.pack(p) for p in parts+[source_script,checks,script,resume_script,verifier]],'status':'generated_not_run'}
        manifest.write_text(json.dumps(meta,indent=2)+'\n')
    if a.generate_only:
        print('GENERATED',files.ref(manifest),'MODE',meta['mode'],'SOURCE_COLUMNS',len(meta['source_ids']),flush=True);return
    if meta['mode']=='generic' and not a.verify_only:assert a.allow_generic,'generic execution requires explicit --allow-generic'
    if a.verify_only:assert all(p.exists() for p in outputs),'missing saved certificate'
    else:
        if a.resume_lift:assert all(p.exists() for p in outputs[:2]),'missing saved forward lift'
        for p in (outputs[2:] if a.resume_lift else outputs):
            if p.exists():p.unlink()
    log=Path(str(base)+('.replay.txt' if a.verify_only else '.solver.txt'))
    script=Path(str(base)+('.verify.sing' if a.verify_only else ('.resume.sing' if a.resume_lift else '.compute.sing')))
    execution_started=time.monotonic()
    result=run(script,log,a.seconds,a.rss_mb*1024)
    meta['replay' if a.verify_only else 'computation']=result
    artifacts={r['name']:r for r in meta['artifacts']}
    for p in outputs+[log]:
        if p.exists():artifacts[p.name]=files.pack(p)
    if a.replay and result['passed'] and not a.verify_only:
        for rec in artifacts.values():files.restore(rec,base.parent)
        replay_log=Path(str(base)+'.replay.txt')
        remaining=max(1,a.seconds-int(time.monotonic()-execution_started))
        replay=run(Path(str(base)+'.verify.sing'),replay_log,remaining,a.rss_mb*1024)
        meta['replay']=replay;artifacts[replay_log.name]=files.pack(replay_log)
        for p in outputs:
            if p.exists():artifacts[p.name]=files.pack(p)
    meta['artifacts']=list(artifacts.values());meta['updated']=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
    passed=result['passed'] and (not a.replay or meta.get('replay',{}).get('passed'))
    interrupted=bool(result['limit_reason']) or bool(meta.get('replay',{}).get('limit_reason'))
    meta['status']='exact_certificate_checked' if passed else ('RESOURCE_INTERRUPTION_INCOMPLETE_CERTIFICATE' if interrupted else 'FAILED_CERTIFICATE')
    manifest.write_text(json.dumps(meta,indent=2)+'\n')
    print('STATUS',meta['status'],'MANIFEST',files.ref(manifest),flush=True)
    if not passed:raise SystemExit(75)

if __name__=='__main__':main()
