"""Differential multipliers for the four corrected V rows, adapted from
X157/vcheck.py. Normalize every derivative before forming linear combinations.
All comparisons use the centered transverse gauge and retain H40."""
from gen import Disk, emit, simp
from reduce import defin, poly, unfold, chunks, vs, dd
from vcheck import pull, make, source, extract, read_mult, parse

def identities():
    base=make(4)
    a,Y,F=base
    a,out=source(4,True,base)
    r=Disk('V',4,'c30 c21 c12 I4 e31 e13 e22 j4',bc=1)
    r.run()
    K,X,u=r.K,r.X,r.r
    P,I,j,t,p,e,H04,H13,H22,P1,A1,H40,H05,H14,H23=r.get(
        'P I j t0 p0 e H04 H13 H22 P1 A1 H40 H05 H14 H23')
    subs=dict(c30=H22/3,c21=H13-e*j/12,c12=3*H04-7*j*j/72-P/2,
              I4=(P**2-P1-A1)/8,j4=H40,
              e13=-P*j/6+5*j**3/108-2*j*H04+4*H05,
              e22=-17*P*e/64+3*P/32+e*j**2/24-3*e*H04/2-j*H13/4+3*H14/2,
              e31=e*e*j/24-e*H13/3+2*H23/3)
    def get(f):return r.sub(pull(r,a,f),**subs)
    ms=read_mult(a)
    def m(t,w):return get(extract(a,ms[t],w))
    rows={k:get(out[k]) for k in 'QCMN'}
    for k in ('20','32','30','43'):
        rows['vR'+k]=r.sub(r.rows[int(k[0]),int(k[1])],d=0,H31=0)
    for k,lim in [('Q',4),('C',2),('M',1)]:
        for i in range(lim):rows[k+'d'*(i+1)]=r.D(rows[k+'d'*i])
    rel={'Q':{'vR20':r.one/3}}
    c32={'vR32':r.one/4,'Q':-(K*X**2+u)/2,'Qd':K*X/4}
    rel['C']=c32.copy()
    for i in range(3):
        tag='Q'+'d'*i
        rel['C'][tag]=rel['C'].get(tag,r.zero)+m('CQ'+str(i),1-i)
    assert m('MC1',-2)==2*X
    zlim=[-4*u*X*p+4*X**2*t-3*e/8+j*p/2,
          3*K*X**3/2+3*u*X/2+u*p-2*X*t-j/4,
          -3*K*X**2/4-u/4]
    rel['M']={'vR30':r.one/2,'vR32':(2*u**2-4*u*t)/4}
    for tag,x in c32.items():
        rel['M'][tag]=r.red(rel['M'].get(tag,r.zero)+(4*X*p+m('MC0',-1))*x)
    for i in range(3):
        tag='Q'+'d'*i
        rel['M'][tag]=r.red(rel['M'].get(tag,r.zero)+m('MQ'+str(i),-i)-zlim[i])
    g=a.g
    n0=extract(a,Y["C43"],7)+a.k**4*(g['x']-2*g['P0'])*g['j4']*4/5
    n0-=a.k**2*g['x']*g['pp']*(3-2*g['b20'])/15
    z=r.red(rows['vR43']/5-get(n0))
    rel['N']={'vR43':r.one/5}
    def take(k,f):
        nonlocal z
        if not f:return
        rel['N'][k]=r.red(rel['N'].get(k,r.zero)-f)
        z=r.red(z-f*rows[k])
    G=p*p+t*t
    for n in range(6,1,-1):
        if n==3: take('Q',K*r.g['t3']/10)
        if n==2:
            take('Q',r.diff(z,'p2')*3//(8*p))
            break
        if n in (4,3): take('M'+'d'*(n-3),-K/30 if n==4 else 4*K*X/15)
        A,B=[r.diff(z,m+str(n)) for m in ('p','t')]
        take('Q'+'d'*(n-2),(r.red(A*p+B*t)//G)*3/8)
        take('C'+'d'*(n-3),r.red(A*t-B*p)//G)
    assert not z
    for key,f in parse(a,'drop43').items():
        w=dict(Q=4,C=5,M=4)[key[0]]+len(key)-1
        k=key.replace('1','d')
        rel['N'][k]=r.red(rel['N'].get(k,r.zero)-get(extract(a,f,7-w)))
    for k,terms in rel.items():
        for tag in list(terms):
            if not terms[tag]:del terms[tag]
        assert not r.red(sum(x*rows[tag] for tag,x in terms.items())-rows[k]),k
    r.rules=[]
    return r,rows,rel

def cofactor(k,r,p):
    q,rem=divmod(p,r.K*r.r-1)
    assert not rem
    if not q:return '', '  ring\n\n'
    if len(q)<40:
        return '', '  linear_combination ('+poly(r,q)+') * h.unit\n\n'
    name='co'+k
    txt=defin(name,r,q)
    return txt,'  linear_combination (norm := (simp only ['+', '.join(unfold(name))+']; ring1)) z.'+name+' * h.unit\n\n'

def init(k,rows,r):
    if k in ('vR20','vR32','vR30','vR43'):
        defin(k,r,rows[k])
        return ''
    return defin(k,r,rows[k])

def identity(r,rows,k,terms):
    t=init(k,rows,r)
    co,proof=cofactor(k,r,sum(x*rows[tag] for tag,x in terms.items())-rows[k])
    t+=co
    equation=' +\n      '.join('('+poly(r,x)+') * z.'+tag for tag,x in terms.items())
    t+=f"""set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in -- collect the differential combination over K r = 1
theorem Flow.identity_{k} (h : Flow z) :
    {equation} = z.{k} := by
"""
    t+=simp(unfold(k)+sum((unfold(key) for key in terms),[]))
    t+=proof
    return t

def diff(r,rows,k):
    s=k[:-1]
    t=init(k,rows,r)
    co,proof=cofactor(k,r,r.D(rows[s])-rows[k])
    t+=co
    t+=f"""set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in -- take a jet derivative with the transverse rates
theorem Flow.diff_{s} (h : Flow z) : z.D z.{s} = z.{k} := by
"""
    t+=simp(unfold(k)+unfold(s)+dd)
    t+=proof
    return t

if __name__=='__main__':
    r,rows,rel=identities()
    for k,terms in rel.items():
        for tag in list(terms):
            if not terms[tag]:del terms[tag]
        print(k,len(rows[k]),{s:str(v) if len(v)<10 else len(v) for s,v in terms.items()})
    for s in ['vR20','vR32','vR30','vR43']:init(s,rows,r)
    txt=vs+identity(r,rows,'Q',rel['Q'])+diff(r,rows,'Qd')+diff(r,rows,'Qdd')
    emit('Q','Low','Q is the first V residual divided by three.',txt)
    for k,deps in [('C','Q Raw32'),('M','C Raw30')]:
        emit(k,deps,'Corrected '+k+' of X157/disk (2) by differential subtraction.',
             vs+identity(r,rows,k,rel[k]))
    prev='M'
    for tag in ['Qddd','Cd','Md']:
        emit(tag,prev,'Differentiate '+tag[:-1]+' once along the field.',vs+diff(r,rows,tag))
        prev=tag
    from nrow import build_n
    build_n(r,rows,rel['N'])
