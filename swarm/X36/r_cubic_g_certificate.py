"""Bounded exact-Q lift for the generic pressure G003 base condition.

No output artifact exceeds 1.5 MB. Verify the literal rational Bezout
identity independently with python-flint. Run via swarm/sw run X36.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time
from flint import fmpq_mpoly,fmpq_mpoly_ctx

ROOT=Path('swarm/X36/runs')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=60)
    ap.add_argument('--verify-only',action='store_true')
    args=ap.parse_args()
    stem=ROOT/'RcubicG_p0_L10_G003'
    meta=json.loads(Path(str(stem)+'.input.json').read_text())
    source=''.join(Path(p).read_text() for p in meta['parts'])
    names,field,body=source.split('\n',2);assert field=='0'
    eqtexts=body.strip().split(',\n')
    script='ring r=0,('+names+'),dp;\noption(redSB);\nideal I='+','.join(eqtexts)+';\n'
    script+='ideal G=std(I); print("BASIS"); print(string(G));\n'
    script+='if(size(G)==1 && G[1]==1){matrix T=lift(I,ideal(1)); print("CERTIFICATE"); int j; for(j=1;j<=size(I);j++){print(string(T[j,1]));}}\nquit;\n'
    sin=ROOT/'RcubicG_certificate.sing';sin.write_text(script)
    manifest=ROOT/'RcubicG_certificate.json'
    if args.verify_only:
        result=json.loads(manifest.read_text())
        assert result['source_sha256']==hashlib.sha256(source.encode()).hexdigest()
    else:
        started=time.monotonic();parts=[];total=0
        run=subprocess.Popen(['timeout',str(args.seconds),'Singular','-q',str(sin)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        buf=b'';limit=False
        while True:
            chunk=run.stdout.read(65536)
            if not chunk:break
            total+=len(chunk);buf+=chunk
            while len(buf)>=1500000:
                path=ROOT/f'RcubicG_certificate.part{len(parts)}.txt';path.write_bytes(buf[:1500000]);parts.append(str(path));buf=buf[1500000:]
            if total>15000000:
                run.terminate();limit=True;break
        if buf:
            path=ROOT/f'RcubicG_certificate.part{len(parts)}.txt';path.write_bytes(buf);parts.append(str(path))
        try:returncode=run.wait(timeout=5)
        except subprocess.TimeoutExpired:run.kill();returncode=run.wait()
        result=dict(returncode=returncode,seconds=time.monotonic()-started,output_limit=limit,
                    output_parts=parts,source_sha256=hashlib.sha256(source.encode()).hexdigest())
    answer=''.join(Path(p).read_text() for p in result['output_parts'])
    result['output_sha256']=hashlib.sha256(answer.encode()).hexdigest()
    if result['returncode']==0 and not result.get('output_limit') and 'CERTIFICATE\n' in answer:
        texts=answer.split('CERTIFICATE\n',1)[1].strip().splitlines()
        assert len(texts)==len(eqtexts),(len(texts),len(eqtexts))
        C=fmpq_mpoly_ctx.get(names.split(','),ordering='degrevlex')
        fs=[fmpq_mpoly(s,C) for s in eqtexts]
        multipliers=[fmpq_mpoly(s,C) for s in texts]
        identity=sum((a*b for a,b in zip(fs,multipliers)),C.constant(0))
        assert identity==C.constant(1),'Literal Q Bezout identity failed'
        result.update(unit=True,exact_identity_verified=True,multiplier_terms=[len(f) for f in multipliers])
    else:result.update(unit=False,exact_identity_verified=False)
    manifest.write_text(json.dumps(result,indent=2)+'\n')
    print('CUBIC_G_Q_CERTIFICATE',json.dumps(result),flush=True)

if __name__=='__main__':main()
