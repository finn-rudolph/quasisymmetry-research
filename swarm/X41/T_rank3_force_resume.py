# Last updated 2026-11-22 23:37 by X41 (Codex), moving-family assistant
"""Resume the checkpointed cubic core; only the needed adjugate column.

Run only in the coordinated heavy slot if --rss-kb exceeds200000. All stages
are checkpointed and bounded-size evidence parts are retained on interruption.
"""
import argparse,hashlib,json,subprocess,time
from pathlib import Path
from constructed_norm_integer import load,save,stamp

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=10600);ap.add_argument('--rss-kb',type=int,default=200000);args=ap.parse_args();start=time.monotonic()
    corestem=HERE/'runs/T_rank3_core';core=load(corestem);text=core['singular_source'];assert hashlib.sha256(text.encode()).hexdigest()==core['source_sha256']
    raw=HERE/'runs/T_rank3_force_core.out';raw.write_text(text)
    output=HERE/'runs/T_rank3_forced.out'
    if output.exists():output.unlink()
    now=stamp();code='// Last updated '+now+'\n<"'+str(raw)+'";\nshort=0;\n'
    code+='number normQ=NQ/Lambda^5;\n'
    code+='poly n0=MQ[2,2]*MQ[3,3]-MQ[2,3]*MQ[3,2];\nprint("ADJUGATE_ENTRY0_READY");\n'
    code+='poly n1=MQ[2,3]*MQ[3,1]-MQ[2,1]*MQ[3,3];\nprint("ADJUGATE_ENTRY1_READY");\n'
    code+='poly n2=MQ[2,1]*MQ[3,2]-MQ[2,2]*MQ[3,1];\nprint("ADJUGATE_ENTRY2_READY");\n'
    code+='poly invQ=(n0+b*n1+b^2*n2)/normQ;\n'
    code+='if(reduce(Qpoly*invQ-1,BP)!=0){ERROR("Q_INVERSE_FAILURE");}\nprint("Q_INVERSE_CHECKED");\n'
    code+='write("'+str(output)+'","// Last updated '+now+'");\nwrite("'+str(output)+'","poly invQ="+string(invQ)+";");\n'
    code+='poly delta=reduce(-reduce(LL,BP)*invQ,BP);\nif(reduce(Qpoly*delta+LL,BP)!=0){ERROR("SCALAR_FAILURE");}\n'
    code+='write("'+str(output)+'","poly delta="+string(delta)+";");\nprint("SCALAR_CHECKED_AND_SAVED");\n'
    code+='poly offsetU=reduce(delta*Pi[1],BP);write("'+str(output)+'","poly offsetU="+string(offsetU)+";");print("OFFSET_U_SAVED");\n'
    code+='poly offsetV=reduce(delta*Pi[2],BP);write("'+str(output)+'","poly offsetV="+string(offsetV)+";");print("OFFSET_V_SAVED");\n'
    code+='poly offsetW=reduce(delta*Pi[3],BP);write("'+str(output)+'","poly offsetW="+string(offsetW)+";");print("OFFSET_W_SAVED");\n'
    code+='print("PASS exact forced scalar and allthreeoffsets");quit;\n'
    script=HERE/'runs/T_rank3_force_resume.sing';script.write_text(code);log=HERE/'runs/T_rank3_force_resume.solver.txt';peak=0;reason=None;last=0
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',str(script)],stdout=out,stderr=subprocess.STDOUT)
        while child.poll() is None:
            elapsed=time.monotonic()-start
            try:current=int(next(s.split()[1] for s in Path(f'/proc/{child.pid}/status').read_text().splitlines() if s.startswith('VmRSS:')));peak=max(peak,current)
            except (OSError,StopIteration):current=0
            if current>args.rss_kb:reason='scheduled RSS bound'
            if elapsed>args.seconds:reason='scheduled runtime bound'
            if reason:child.terminate();child.wait();break
            if elapsed-last>=20:print('MONITOR seconds',round(elapsed,1),'child_rss_kb',current,flush=True);last=elapsed
            time.sleep(.05)
    transcript=log.read_text();completed=child.returncode==0 and 'PASS exact forced scalar' in transcript and not any(s.lstrip().startswith('?') for s in transcript.splitlines())
    artifacts={}
    if output.exists():
        blob=output.read_bytes();artifacts['forced']=save(HERE/'runs/T_rank3_forced',{'updated':stamp(),'singular_source':blob.decode(),'source_sha256':hashlib.sha256(blob).hexdigest(),'completed':completed})
        output.unlink()
    raw.unlink()
    result={'updated':stamp(),'core_manifest_sha256':hashlib.sha256(corestem.with_name(corestem.name+'.manifest.json').read_bytes()).hexdigest(),
        'completed':completed,'seconds':time.monotonic()-start,'child_peak_rss_kb':peak,'returncode':child.returncode,'resource_interruption':reason,
        'completed_stages':[s for s in transcript.splitlines() if any(k in s for k in ['READY','CHECKED','SAVED'])],'artifacts':artifacts,
        'scope':'Exact forcedscalar in the cubic algebra, onLambda*NormQ units. All44originalsource rows and nonzerooffset/kernel chart conditions still required; interruptions are scheduling only.'}
    (HERE/'runs/T_rank3_force_resume.json').write_text(json.dumps(result,indent=2)+'\n');print('FINAL',result,flush=True)
    if not completed:raise SystemExit(2)

if __name__=='__main__':main()
