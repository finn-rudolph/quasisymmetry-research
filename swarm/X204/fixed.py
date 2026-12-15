"""Constant K. E=1/T, A=E X, B=E² DT. Differentiate by E D.
Use Q to solve for E³ D²T, then express C,M,N as ordinary polynomials.
The formulas used over the valuation ring have denominators cleared.
"""
from correct import identities, cofactor
from reduce import *
from gen import jetpoly
from disk import Ring
from math import lcm
from collections import defaultdict

r,rows,rel=identities()
for tag in 'QCMN':defin(tag,r,rows[tag])
names='K r I P e j P1 A1 H40 H31 H22 H13 H04 H50 H41 H32 H23 H14 H05'.split()
s=Ring(['E','A','B','U','V','S']+names)
E,A,B,U,V,S,K,R=s.get('E A B U V S K r')
s.K=K
s.r=R
s.rules=[K*R-1]
s.der={'E':-B*E,'A':A*A-A*B+2*R*E-R**2*E**2}
def weight(n):
    if n=='X':return 1
    if n[0] in ('p','t'):return 1+int(n[1:])
    return 0
def wt(k):
    return max(sum(weight(n)*d for n,d in zip(r.names,m)) for m,c in rows[k].terms())
def form(f,env,target):
    y=s.zero
    for m,c in f.terms():
        w=0
        v=s.const(c)
        for n,d in zip(r.names,m):
            if not d:continue
            j=weight(n)
            if j:
                v*=env[n]**d
                w+=j*d
            else:v*=s.g[n]**d
        assert w<=target
        y+=v*E**(target-w)
    return y
env=dict(X=A,p0=A,t0=s.one,t1=B,t2=s.zero)
for i in range(1,3):
    x=env['p'+str(i-1)]
    env['p'+str(i)]=s.D(x)+i*B*x
s.der['B']=s.red(-3*form(rows['Q'],env,4)/8-2*B**2)
for j,v in [('p',A),('t',s.one)]:
    for i in range(1,6):
        v=s.red(s.D(v)+i*B*v)
        env[j+str(i)]=v
scaled={k:s.red(form(rows[k],env,wt(k))) for k in 'QCMN'}
assert not scaled['Q']
scaled['M']=s.red(K*scaled['M'])
s.rules=[]
scaled['Cd']=s.D(scaled['C'])
scaled['Md']=s.D(scaled['M'])
den={k:lcm(*(int(c.q) for _,c in f.terms())) for k,f in scaled.items()}
ff={k:den[k]*f for k,f in scaled.items()}
def co(n):
    return jet(n)
def fx(n):
    if n in s.names[:6]:return n
    return jet(n)
def nm(n):
    if n=="S":return "L"
    if n in s.names[:6]:return n
    return 'd.'+n
def pdata():
    t='structure Params (R : Type*) where\n'
    t+=''.join('  '+q+' : R\n' for q in names)+'\n'
    t+='variable {R S : Type*} [CommRing R] [CommRing S]\n\n'
    t+='def Params.map (d : Params R) (f : R →+* S) : Params S where\n'
    t+=''.join(f'  {n} := f d.{n}\n' for n in names)+'\n'
    t+=vs
    t+='def Jet.params (z : Jet F) : Params F where\n'
    t+=''.join(f'  {n} := {jet(n)}\n' for n in names)+'\n'
    return t

def pdef(n,f,variables='E A B',mapping=True):
    args='(d : Params R) ('+variables+' : R)'
    terms=list(f.terms())
    t=''
    op=n+' d '+variables
    args1=' '.join('(φ '+v+')' for v in variables.split())
    parts=[]
    if len(terms)>42:
        for i in range(0,len(terms),32):
            tag=n+'_'+str(i//32)
            piece=s.ctx.from_dict(dict(terms[i:i+32]))
            t+=f'def {tag} {args} : R :=\n    '+poly(s,piece,nm)+'\n\n'
            parts.append(tag)
    t+=f'def {n} {args} : R :=\n    '
    t+=(balanced([tag+' d '+variables for tag in parts]) if parts else poly(s,f,nm))+'\n\n'
    chunks[n]=parts
    if mapping:
        t+=f'''set_option maxHeartbeats 3500000 in -- map every monomial of the cleared polynomial
theorem map_{n} (φ : R →+* S) {args} :
    φ ({op}) = {n} (d.map φ) {args1} := by
'''
        t+=simp([n]+parts+['Params.map']+md)+'\n'
    return t
def exp(n):return [n]+chunks.get(n,[])
def pc(n,f):
    q,rem=divmod(f,K*R-1)
    assert not rem,rem
    if not q:return '', '  ring\n\n'
    name='coef'+n
    t=pdef(name,q,mapping=False)
    return t, '  linear_combination (norm := (simp only ['+', '.join(exp(name)+['Jet.params'])+']; ring1)) ('+name+' z.params E A B) * h.unit\n\n'
if __name__=='__main__':
    for k,f in scaled.items():print(k,len(f),den[k])

from grade import blocks,merge,adddefs

scope=vs+"variable {R : Type*} [Field R] [CharZero R] {E A B : F}\n\n"
generic='variable {R S : Type*} [CommRing R] [CommRing S]\n\n'
dto=[j.replace('h.der','h.rule') for j in dd if j not in ['h.dX','h.dK','h.dr']]+["h.dK'","h.dr'","h.dA","h.dE"]
for j,p in blocks(r,rows['N']).items():
    rows['Ng'+str(j)]=p
    defin('Ng'+str(j),r,p)
merge('N',blocks(r,rows['N']))
def scaled_key(n):
    w=weight(n)
    if n=='X':return 'A'
    if w==0:return jet(n)
    return '('+('E' if w==1 else 'E ^ '+str(w))+' * '+jet(n)+')'
def homogeneous(k):
    # Replace each arclength jet by its weighted counterpart.
    terms=[]
    w=wt(k[0])
    for m,c in rows[k].terms():
        extra=w-sum(weight(n)*d for n,d in zip(r.names,m))
        term=poly(r,r.ctx.from_dict({m:c}),scaled_key)
        if extra:term='E'+(' ^ '+str(extra) if extra>1 else '')+' * ('+term+')'
        terms.append(term)
    return f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in -- homogenize each jet by its differential weight
theorem AtPole.hom_{k} (h : AtPole z E A B) :
    {balanced(terms)}
    = E ^ {w} * z.{k} := by
  rw [← h.a]
'''+simp(unfold(k))+'  ring\n\n'

def pc1(n,f):
    q,rem=divmod(f,K*R-1)
    assert not rem,rem
    if not q:return '', None
    name='coef'+n
    return pdef(name,q,mapping=False),name

def lc(name,expr=None):
    if name:
        v=['Jet.params']+exp(name)
        expr=(expr+' + ' if expr else '')+f'({name} z.params E A B) * h.unit'
        return '  linear_combination (norm := (simp only ['+', '.join(v)+']; ring1)) '+expr+'\n\n'
    return ('  linear_combination '+expr if expr else '  ring')+'\n\n'

def subst_at(k):
    tags=[]
    for n,d in zip(r.names,rows[k].degrees()):
        if d>0 and n[0] in 'pt':
            tags.append('h.'+dict(t0='e',t1='b').get(n,n))
    return simp(tags,more=' at hx')

def solve_q():
    q=rows['Q']
    c,name=pc1('Qfix',-3*form(q,env,4)/8)
    return homogeneous('Q')+c+f'''theorem AtPole.t2 (h : AtPole z E A B) :
    E ^ 3 * {jet("t2")} = {poly(s,env['t2'],fx)} := by
  have hx := h.hom_Q
  rw [h.Q, mul_zero] at hx
'''+subst_at('Q').replace('h.t2, ','').replace(', h.t2]',']')+lc(name,'(3 / 8) * hx')+f'''theorem AtPole.dB (h : AtPole z E A B) :
    z.del E B = {poly(s,s.der["B"],fx)} := by
  have hx := h.next 1 h.b
  rw [Nat.cast_one] at hx
  linear_combination h.t2 - hx

'''

def diff_stage(m):
    n=m[0]+str(int(m[1:])-1)
    i=int(n[1:])
    co,cf=pc1(m,s.D(env[n])+(i+1)*B*env[n]-env[m])
    v=co+('set_option maxRecDepth 8192 in\n' if i>=3 else '')+f'''set_option maxHeartbeats 18000000 in -- differentiate one jet of the scaled flow
theorem AtPole.{m} (h : AtPole z E A B) :
    E ^ {i+2} * {jet(m)} = {poly(s,env[m],fx)} := by
  rw [h.next {i} h.{n}]
'''
    v+=simp(dto+(['h.dB'] if m!='p2' else []))
    return v+lc(cf)

# Avoid type-class inference across large theorem statements.
def hom_args(k):
    return ['Jet.wt'+k]+['Jet.wt'+k+'_'+str(i//22) for i in range(0,len(rows[k]),22)]

def typed_homogeneous(k):
    terms=[]
    w=wt(k[0])
    for m,c in rows[k].terms():
        extra=w-sum(weight(n)*d for n,d in zip(r.names,m))
        term=poly(r,r.ctx.from_dict({m:c}),scaled_key)
        if extra:term='E'+(' ^ '+str(extra) if extra>1 else '')+' * ('+term+')'
        terms.append(term)
    main,*pieces=hom_args(k)
    body=''
    for i,t in enumerate(pieces):
        body+=f'def {t} (z : Jet F) (E A : F) : F :=\n    '+balanced(terms[22*i:22*i+22])+'\n\n'
    body+=f'def {main} (z : Jet F) (E A : F) : F :=\n    '+balanced([p+' z E A' for p in pieces])+'\n\n'
    return body+f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 8000000 in -- homogenize each jet by its differential weight
theorem AtPole.hom_{k} (h : AtPole z E A B) :
    {main} z E A = E ^ {w} * z.{k} := by
  rw [← h.a]
'''+simp(unfold(k)+hom_args(k))+'  ring\n\n'
def solve(k):
    n=k[0]
    w=wt(n)
    f=form(rows[k],env,w)*den[n]
    if k=='M':f*=K
    if n=='N':
        rhs=divmod(f,K*R-1)[1]
        define=pdef('pole'+k,rhs,mapping=False)
    else:
        rhs=ff[k]
        define=''
    c,cf=pc1(k+'fix',rhs-f)
    mul=str(den[n])+(' * z.K' if k=='M' else '')
    body=(homogeneous(k) if k=='C' else typed_homogeneous(k))+define+c
    body+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 16000000 in -- substitute the five scaled jets into the corrected row
theorem AtPole.val_{k} (h : AtPole z E A B) :
    pole{k} z.params E A B = {mul} * (E ^ {w} * z.{k}) := by
  have hx := h.hom_{k}
'''
    if k!='C':body+=simp(hom_args(k),more=' at hx').replace(' at\n    hx',' at hx')
    body+=subst_at(k)
    if k=="Ng0":body+=simp(exp("scaledp5")+exp("scaledt5")+["Jet.params"],more=" at hx")
    body+=simp(exp('pole'+k)+['Jet.params'])
    body+=lc(cf,'('+mul+') * hx')
    return body

def dcase(k):
    name='pole'+k
    factor=den[k+'d']//den[k]
    t=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 18000000 in -- use the scaled vector field before passing to the valuation ring
theorem AtPole.der_{k} (h : AtPole z E A B) :
    pole{k}d z.params E A B = {factor} * z.del E (pole{k} z.params E A B) := by
'''
    return t+simp(exp(name)+exp(name+'d')+['Jet.params']+dto+['h.dB'])+'  ring\n\n'

# Source fragment for fixed.py if fifth-order differentiation needs a split.
def diff5(m,prev):
    n=m[0]+'4'
    terms=list(env[n].terms())
    blocks=[]
    labels=[]
    rec=[]
    whole=s.zero
    for i in range(0,len(terms),25):
        tag=m+'piece'+str(i//25)
        module='Scale'+tag
        first='stage'+tag
        last='end'+tag
        f=s.ctx.from_dict(dict(terms[i:i+25]))
        diff=s.D(f)+5*B*f
        q,v=divmod(diff,s.K*s.r-1)
        whole+=v
        t=scope+pdef(first,f,mapping=False)+pdef(last,v,mapping=False)
        if q:t+=pdef('co'+tag,q,mapping=False)
        t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 9000000 in -- one portion of the weighted derivative
theorem AtPole.{tag} (h : AtPole z E A B) :
    z.del E ({first} z.params E A B) + 5*B*{first} z.params E A B =
      {last} z.params E A B := by
'''
        t+=simp(exp(first)+exp(last)+['Jet.params']+dto+['h.dB'])+lc('co'+tag if q else None)
        emit(module,prev,'A portion of the fifth weighted jet.',t)
        prev=module
        blocks.append(first)
        labels.append(last)
        rec.append('h.'+tag)
    assert whole==env[m]
    def total(xs):return balanced([x+' z.params E A B' for x in xs])
    t=scope+pdef('scaled'+m,env[m],mapping=False)
    t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 10000000 in -- add the weighted derivative pieces
theorem AtPole.{m} (h : AtPole z E A B) :
    E ^ 6 * {jet(m)} = scaled{m} z.params E A B := by
  have b : E ^ 5 * {jet(n)} = {total(blocks)} := by
    rw [h.{n}]
'''+simp(['Jet.params']+sum((exp(x) for x in blocks),[]),indent=4)+'    try ring\n'
    t+=f'''  have c : scaled{m} z.params E A B = {total(labels)} := by
'''+simp(exp('scaled'+m)+sum((exp(x) for x in labels),[]),indent=4)+'    try ring\n'
    t+='  rw [h.next 4 b,c]\n'
    t+=simp(['← '+y for y in rec]+['h.rule.add','Nat.cast_ofNat'])+'  ring\n\n'
    emit(("Scale5" if m=="t5" else "Scalep5"),prev,'Assemble the fifth weighted jet.',t)
    return ("Scale5" if m=="t5" else "Scalep5")
def build_fixed():
    prev='Low Place'
    for k in ['C','M','Cd','Md','N']:
        tag='Pole'+k
        body=(pdata() if k=='C' else generic)+pdef('pole'+k,ff[k])
        emit(tag,prev,'Cleared polynomial '+k+' in the pole coordinates.',body)
        prev=tag
    t=scope+diff_stage('p2')+solve_q()
    emit('ScaleQ','Scale PoleN','Solve Q for the scaled torsion acceleration.',t)
    prev='ScaleQ'
    for i in (3,4):
        t=scope+diff_stage('p'+str(i))+diff_stage('t'+str(i))
        emit('Scale'+str(i),prev,'Scaled p and T jets of order '+str(i)+'.',t)
        prev='Scale'+str(i)
    prev=diff5("p5",prev)
    prev=diff5("t5",prev)
    for k in ['C','M','Cd','Md']+['Ng'+str(j) for j in range(4)]:
        t=scope+(solve(k) if k[-1]!='d' else dcase(k[0]))
        emit('Scale'+k,prev,'Constant curvature, normalize '+k+'.',t)
        prev='Scale'+k
    t=scope+'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 7000000 in -- combine the four contributions to N
theorem AtPole.val_N (h : AtPole z E A B) :
    poleN z.params E A B = 960 * (E ^ 7 * z.N) := by
  rw [Jet.N, mul_add, mul_add, mul_add, mul_add, mul_add, mul_add]
'''
    t=t[:t.index('  rw [Jet.N')]+'''  simp only [Jet.N, mul_add, ← h.val_Ng0, ← h.val_Ng1, ← h.val_Ng2, ← h.val_Ng3]
'''
    t+=simp(exp('poleN')+sum((exp('poleNg'+str(j)) for j in range(4)),[]))+'  ring\n\n'
    emit('ScaleN',prev,'Assemble the constant curvature equation N.',t)

if __name__=='__main__':build_fixed()
