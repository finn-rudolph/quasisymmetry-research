# Last updated 2026-11-22 23:56 by X41 (Codex)
"""Exact Q unit identity for a strict polynomial input, with bounded witnesses."""
import argparse,gzip,hashlib,json,subprocess,time
from pathlib import Path
from qslib.msolve import parse_input
from singular_log_audit import fatal_messages
H=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);ap.add_argument('--tag',required=True)
    ap.add_argument('--rss-kb',type=int,default=300000);ap.add_argument('--seconds',type=int,default=10500);a=ap.parse_args()
    start=time.monotonic();src=Path(a.input).resolve();assert src.is_relative_to(H);raw=parse_input(src.read_text())
    assert raw.report.ok and raw.char==0;count=len(raw.polys)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
    base=H/'runs'/a.tag;script=Path(str(base)+'.sing');log=Path(str(base)+'.solver.txt')
    source=','.join(s.strip() for s in '\n'.join(src.read_text().splitlines()[2:]).strip().rstrip(',').split(','))
    code='// Last updated '+stamp+'\nring rr=0,('+','.join(raw.variables)+'),dp;\nshort=0;option(redSB);\nideal II='+source+';\n'
    code+='print("SOURCE_READY");matrix TT;ideal BB=liftstd(II,TT);\nprint("LIFTSTD_COMPLETE");\n'
    code+='if(size(BB)!=1 || BB[1]!=1){ERROR("UNIT_EXPECTED");}\nif(size(ideal(matrix(II)*TT-matrix(BB)))!=0){ERROR("EXACT_IDENTITY_FAILED");}\nprint("EXACT_Q_UNIT_IDENTITY_OK");\n'
    code+='int j;string fn;for(j=1;j<=nrows(TT);j++){fn="'+str(base)+'_row"+string(j)+".out";write(fn,"// Last updated '+stamp+'");write(fn,"CC["+string(j)+",1]="+string(TT[j,1])+";");}\n'
    code+='TT[1,1]=TT[1,1]+1;if(size(ideal(matrix(II)*TT-matrix(BB)))==0){ERROR("FAULT_NOT_REJECTED");}\nprint("FAULT_REJECTED");print("CERTIFICATE_COMPLETE");quit;\n'
    script.write_text(code);assert script.stat().st_size<1900000
    peak=0;reason=None;last=0
    with log.open('w') as fh:
        proc=subprocess.Popen(['Singular','-q',str(script)],stdout=fh,stderr=subprocess.STDOUT)
        while proc.poll() is None:
            elapsed=time.monotonic()-start
            try:rss=next(int(s.split()[1]) for s in Path(f'/proc/{proc.pid}/status').read_text().splitlines() if s.startswith('VmRSS:'));peak=max(peak,rss)
            except (OSError,StopIteration):rss=0
            if elapsed-last>20:print('PROGRESS',round(elapsed,1),'RSS_KB',rss,flush=True);last=elapsed
            if rss>a.rss_kb:reason='auxiliary memory scheduling boundary'
            if elapsed>a.seconds:reason='runtime boundary'
            if reason:
                proc.terminate()
                try:proc.wait(timeout=5)
                except subprocess.TimeoutExpired:proc.kill();proc.wait()
                break
            time.sleep(.05)
    txt=log.read_text();passed=proc.returncode==0 and 'CERTIFICATE_COMPLETE' in txt and not fatal_messages(txt)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
       'source':src.name,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'tag':a.tag,
       'passed':passed,'status':'exact source identity verified' if passed else ('resource_interruption' if reason else 'failure'),
       'reason':reason,'returncode':proc.returncode,'seconds':time.monotonic()-start,'peak_rss_kb':peak,'rows':[]}
    if passed:
        for j in range(1,count+1):
            p=Path(str(base)+f'_row{j}.out');blob=p.read_bytes();parts=[]
            for k,off in enumerate(range(0,len(blob),1400000)):
                part=Path(str(base)+f'_row{j}_part{k}.txt.gz');packed=gzip.compress(blob[off:off+1400000],mtime=0);assert len(packed)<1900000
                part.write_bytes(packed);parts.append({'file':part.name,'sha256':hashlib.sha256(packed).hexdigest()})
            out['rows'].append({'index':j,'uncompressed_sha256':hashlib.sha256(blob).hexdigest(),'parts':parts});p.unlink()
    Path(str(base)+'.json').write_text(json.dumps(out,indent=2)+'\n');print('FINAL',{k:v for k,v in out.items() if k!='rows'},flush=True)
    if not passed:raise SystemExit(75)

if __name__=='__main__':main()
