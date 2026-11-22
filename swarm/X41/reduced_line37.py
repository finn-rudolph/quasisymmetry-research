# Last updated 2026-11-22 15:54 by X41 (Codex), reduced-line assistant
"""One bounded Sigma11 projection probe: h0=1, g0 symbolic, modulo37.

Exactly one msolve call, 60 seconds, 3 GB via swarm/sw run. Eliminates three low
normal coordinates, six background coefficients and the guard inverse, retaining
g0. Known positive control: g0=19, from prior/sigcensus. No second run or plane.
"""
import gzip, hashlib, json, re, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpz, fmpq_mpoly_ctx, Ordering
from qslib import msolve

HERE=Path(__file__).resolve().parent
P=37
NAMES=['vs1','vr2','vr3']+['a%dv'%i for i in range(2,8)]+['invguard','g0']


def terms(text):
    source=text.replace(' ','');pieces=re.findall(r'([+-]?)([^+-]+)',source)
    assert ''.join(s+b for s,b in pieces)==source
    out=[]
    for sign,body in pieces:
        c=Fraction(-1 if sign=='-' else 1);powers={}
        for fac in body.split('*'):
            if '^' in fac:n,e=fac.split('^');e=int(e)
            else:n,e=fac,1
            if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',n):powers[n]=powers.get(n,0)+e
            else:
                assert e==1;c*=Fraction(n)
        if c:out.append((c,powers))
    return out


def polynomial(text,ctx):
    pos={n:i for i,n in enumerate(NAMES)};d={}
    for c,powers in terms(text):
        mon=[0]*len(NAMES)
        for n,e in powers.items():
            if n=='h0':continue
            assert n in pos,('unexpected variable',n)
            mon[pos[n]]+=e
        m=tuple(mon);d[m]=d.get(m,Fraction(0))+c
    return ctx.from_dict({m:fmpq(c.numerator,c.denominator) for m,c in d.items() if c})


def primitive(f):
    den,num=fmpz(1),fmpz(0)
    for c in f.coeffs():den=den.lcm(c.q)
    for c in f.coeffs():num=num.gcd(c.p*(den//c.q))
    return f*fmpq(den,num),int(den)%P==0


def at19(text):
    ans=0
    for c,mon in terms(text):
        assert set(mon)<= {'g0'}
        ans=(ans+c.numerator*pow(c.denominator,-1,P)*pow(19,mon.get('g0',0),P))%P
    return ans


def main():
    started=time.time()
    source=HERE/'runs'/'reduced_L11.json.gz'
    data=json.loads(gzip.decompress(source.read_bytes()))
    print('source sha256',hashlib.sha256(source.read_bytes()).hexdigest(),flush=True)
    print('script sha256',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),flush=True)
    ctx=fmpq_mpoly_ctx.get(NAMES,ordering=Ordering.degrevlex)
    gen=dict(zip(NAMES,ctx.gens()));zero=ctx.constant(0)
    normal=['s1v','nr2','nr3'];vnames=['vs1','vr2','vr3']
    polys=[];denominator_rows=[]
    for row in data['residual']:
        f=polynomial(row['r'].get('s0','0'),ctx)
        for n,v in zip(normal,vnames):f+=polynomial(row['r'].get(n,'0'),ctx)*gen[v]
        if f:
            f,bad=primitive(f)
            if bad:denominator_rows.append((row['st'],row['lab']))
            polys.append(f)
    g=gen['g0'];guard=g*(8+g)*(16+g)*(2-g)*(8-g)
    assert (19*(8+19)*(16+19)*(2-19)*(8-19))%P!=0
    polys.append(gen['invguard']*guard-1)
    print('rational denominator divisible by37 rows',denominator_rows,flush=True)
    print('scope: primitive integer model of exact guarded reduction; positive control requires g=19',flush=True)
    inp=HERE/'runs'/'reduced_line37.ms';out=HERE/'runs'/'reduced_line37.answer.txt'
    info=msolve.write_input(inp,polys,P,NAMES)
    print('input sha256',info.sha256,'rows',len(polys),'variables',NAMES,
          'eliminate first10 retain g0',flush=True)
    run=msolve.run_msolve(inp,out,timeout=60,mode='g2',threads=4,elim=10)
    a=run.answer
    print('solver seconds',run.seconds,'maxrss_kb',run.max_rss_kb,'ok',a.ok,'reason',a.reason,flush=True)
    if not a.ok:
        print('NO ANSWER; no conclusion about the projection',flush=True)
    elif a.is_unit:
        print('UNIT ANSWER FAILS known g=19 positive control; do not use as an exclusion',flush=True)
    else:
        el=a.elimination_ideal()
        print('elimination ideal number of elements',len(el),flush=True)
        for f in el:
            print('eliminant',f if len(f)<1500 else f[:1450]+' [truncated; full in answer file]',flush=True)
            print('at known control g=19',at19(f),flush=True)
            assert at19(f)==0,'positive control rejected'
        print('positive control eliminant check PASSED' if el else 'zero elimination ideal: control uninformative',flush=True)
    print('DONE total seconds',round(time.time()-started,2),flush=True)

if __name__=='__main__':main()
