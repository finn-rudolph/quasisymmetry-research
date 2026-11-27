# Last updated 2026-11-27 06:26 by X47
"""Modular images and exact flatness checks for the simple-root order-four coefficient ideal."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import pickle

from qslib import msolve, singular

P = 65521
NAMES = ['x','z','s','a','iv']

def originals(src, guard_weight=4):
    names,rows=pickle.loads(Path(src).read_bytes())
    assert list(names)==NAMES[:-1]
    result=[{(3*int(x),int(z),2*int(s),2*int(a),0):Fraction(*c)
             for (x,z,s,a),c in f.items()} for f in rows]
    # z(8z-1)(24z-1)(32z-1) = 6144z^4 -1216z^3 +64z^2 - z.
    guard={(0,k,2,0,guard_weight):c for k,c in [(4,6144),(3,-1216),(2,64),(1,-1)]}
    guard[(0,)*5]=-1
    return result+[guard]

def key(m):
    return sum(m),tuple(-v for v in reversed(m))

def integer_basis(answer,p):
    out={}
    for f in answer.basis:
        d={m:int(c)%p for m,c in msolve.parse_polynomial(f,NAMES).items() if int(c)%p}
        lead=max(d,key=key);scale=pow(d[lead],-1,p)
        assert lead not in out
        out[lead]={m:c*scale%p for m,c in d.items()}
    return out

def digest_leads(G):
    return sha256(repr(sorted(G,key=key)).encode()).hexdigest()

def snapshot(src,out,prime,threads=4,seconds=150,gb=2.7,guard_weight=4):
    out.mkdir(parents=True,exist_ok=True)
    file=out/f'mod_{prime}.ms'
    info=msolve.write_input(file,originals(src,guard_weight),prime,NAMES,keep_unused=True)
    run=msolve.run_msolve(file,mode='g2',linalg=2,max_pairs=300,threads=threads,timeout=seconds,max_rss_gb=gb)
    print('prime',prime,info.sha256,run.summary(),flush=True)
    if not run.answer.ok:return False
    basis=integer_basis(run.answer,prime)
    print('prime',prime,'leading digest',digest_leads(basis),'coefficients',sum(map(len,basis.values())),flush=True)
    dest=out/f'mod_{prime}.pkl'
    temp=dest.with_suffix('.writing')
    temp.write_bytes(pickle.dumps(basis));temp.replace(dest)
    return True

def p_from_thin(src,basis_path,out,gb=2.7):
    ans=msolve.read_answer(basis_path,'g2')
    assert ans.ok and ans.char==P and tuple(ans.variables)==tuple(NAMES+['H'])
    prows=[f for f in ans.basis if 'H' not in f]
    thins=[f for f in ans.basis if 'H' in f]
    assert len(thins)==1 and msolve.parse_polynomial(thins[0],NAMES+['H'])=={(0,0,0,0,0,1):1}
    # H belongs to the thin ideal, so reduction modulo H gives precisely the coefficient ideal.
    # Confirm the same modular basis from the original exact hreg data if running an independent p snapshot.
    temp=type('Basis',(),{'basis':prows})()
    pp=integer_basis(temp,P)
    prep=originals(src)
    sc=[singular.ring(P,NAMES),'ideal B='+',\n'.join(prows)+';', 'attrib(B,"isSB",1);',
        singular.ideal(prep,NAMES,char=P),singular.emit('incl','size(reduce(I,B))==0')]
    chk=singular.run('\n'.join(sc),timeout=75,max_rss_gb=gb)
    print('p baseline',chk.summary(),chk.values if chk.ok else chk.reason,
          'leading digest',digest_leads(pp),'coefs',sum(map(len,pp.values())),flush=True)
    assert chk.ok and chk.values['incl']=='1'
    out.mkdir(parents=True,exist_ok=True)
    (out/f'thin_{P}.pkl').write_bytes(pickle.dumps(pp))

def main(a):
    if a.thin_basis:
        p_from_thin(a.coefficients,a.thin_basis,a.out,a.gb)
    for q in a.primes:
        if not snapshot(a.coefficients,a.out,q,a.threads,a.seconds,a.gb,a.guard_weight):
            raise SystemExit(3)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('coefficients');p.add_argument('out',type=Path)
    p.add_argument('--thin-basis');p.add_argument('--primes',nargs='+',type=int,default=[])
    p.add_argument('--seconds',type=int,default=150);p.add_argument('--gb',type=float,default=2.7)
    p.add_argument('--threads',type=int,default=4);p.add_argument('--guard-weight',type=int,default=4)
    main(p.parse_args())
