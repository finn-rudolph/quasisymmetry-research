"""Bounded msolve from chunked X36 input, no oversized on-disk files.

Run through swarm/sw run X36 locally. Cluster allocation/launch belongs
to the orchestrator. Both solver streams are chunked below 2 MB.
"""
import argparse
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import time


def memfd(name):
    if hasattr(os,'memfd_create'):return os.memfd_create(name)
    libc=ctypes.CDLL(None,use_errno=True)
    fd=libc.memfd_create(name.encode(),0)
    if fd<0:raise OSError(ctypes.get_errno(),'memfd_create')
    return fd


def save_parts(fd,stem):
    os.lseek(fd,0,os.SEEK_SET);parts=[];digest=hashlib.sha256();tail=b''
    while True:
        data=os.read(fd,1500000)
        if not data:break
        path=str(stem)+'.part'+str(len(parts));Path(path).write_bytes(data)
        parts.append(path);digest.update(data);tail=(tail+data)[-2000:]
    return dict(parts=parts,sha256=digest.hexdigest(),tail=tail.decode(errors='replace'))


def main():
    ap=argparse.ArgumentParser();ap.add_argument('manifest')
    ap.add_argument('--seconds',type=int,default=9000)
    ap.add_argument('--threads',type=int,default=16)
    ap.add_argument('--basis',type=int,choices=[1,2],default=1)
    args=ap.parse_args();assert 1<=args.seconds<=10800
    path=Path(args.manifest);assert path.resolve().is_relative_to(Path('swarm/X36').resolve())
    meta=json.loads(path.read_text());data=b''.join(Path(p).read_bytes() for p in meta['parts'])
    assert len(data)==meta['bytes']
    # Inputs are expanded by the source exporter; verify all coefficient
    # tokens (not exponent tokens) are residues before invoking msolve.
    prime=int(data.splitlines()[1]);assert prime>0
    polynomials=b'\n'.join(data.splitlines()[2:]).decode()
    assert '-' not in polynomials,'Non-reduced negative modular coefficient'
    for term in re.split(r'[+,\n]',polynomials):
        if term.strip():assert 0<=int(term.strip().split('*')[0])<prime
    source=hashlib.sha256(data).hexdigest()
    infd,outfd,logfd=(memfd(n) for n in ('x36_in','x36_answer','x36_log'))
    try:
        offset=0
        while offset<len(data):offset+=os.write(infd,data[offset:offset+1500000])
        os.lseek(infd,0,os.SEEK_SET)
        ts=time.monotonic()
        command=['timeout',str(args.seconds),'msolve','-f',f'/proc/self/fd/{infd}',
                 '-o',f'/proc/self/fd/{outfd}','-t',str(args.threads),'-g',str(args.basis)]
        run=subprocess.run(command,stdout=logfd,stderr=logfd,pass_fds=(infd,outfd,logfd))
        stem=str(path).removesuffix('.input.json')+f'.solve_g{args.basis}'
        answer=save_parts(outfd,stem+'.answer');log=save_parts(logfd,stem+'.stdout')
        result=dict(input_manifest=str(path),source_sha256=source,prime=prime,
                    command=command,returncode=run.returncode,seconds=time.monotonic()-ts,
                    unit=run.returncode==0 and bool(re.search(r'\[\s*1\s*\]\s*:\s*$',answer['tail'])),
                    answer=answer,log=log)
        Path(stem+'.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:result[k] for k in ('input_manifest','returncode','seconds','unit')}),flush=True)
    finally:
        for fd in (infd,outfd,logfd):os.close(fd)

if __name__=='__main__':main()
