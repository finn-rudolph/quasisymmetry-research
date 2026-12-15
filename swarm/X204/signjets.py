"""Finite nonzero curvature. Normalize by p, then separate the two signed
components. These are Lean identities on the same free V jets as correct.py.
Only the top two degrees need expanding in the signed variables."""
from math import lcm
from correct import identities
from reduce import jet,poly,defin,unfold,vs,chunks,md
from grade import merge,blocks
from gen import emit,balanced,simp
from disk import Ring

r,rows,_=identities()
for tag in 'QCM':defin(tag,r,rows[tag])
for j,f in blocks(r,rows['N']).items():defin('Ng'+str(j),r,f)
merge('N',blocks(r,rows['N']))
names='K r I P e j P1 A1 H40 H31 H22 H13 H04 H50 H41 H32 H23 H14 H05'.split()
s=Ring('L E U Z V'.split()+names+[j+str(i) for j in 'ptb' for i in range(6)])
L,E,U,Z,V=s.get('L E U Z V')
def symbol(n):
    if n in names:return 'd.'+n
    if n=='L':return 'f.I'
    if n in ('E','U','Z','V'):return 'f.'+n
    return '(f.'+n[0].upper()+' '+n[1:]+')'
def pdef(n,f,mp=True):
    terms=list(f.terms())
    pieces=[]
    args='(d : Params R) (f : Frame R)'
    t=''
    if len(terms)>50:
        for i in range(0,len(terms),32):
            tag=n+'_'+str(i//32)
            pieces.append(tag)
            small=s.ctx.from_dict(dict(terms[i:i+32]))
            t+=f'def {tag} {args} : R :=\n    '+poly(s,small,symbol)+'\n\n'
    t+=f'def {n} {args} : R :=\n    '
    t+=(balanced([p+' d f' for p in pieces]) if pieces else poly(s,f,symbol))+'\n\n'
    chunks[n]=[n]+pieces
    if mp:
        t+=f'''set_option maxHeartbeats 4000000 in -- maps of the integer polynomials
theorem map_{n} (φ : R →+* S) {args} :
    φ ({n} d f) = {n} (d.map φ) (f.map φ) := by
'''+simp(chunks[n]+['Frame.map','Params.map']+md)+'\n'
    if 'Ng' in n or n.startswith('signed') and 'M' in n:
        t=t.replace('def ', 'set_option maxHeartbeats 900000 in -- long products in the homogeneous coefficients\ndef ')
    return t

def transform(k,m,terms=None):
    den=lcm(*(int(c.q) for _,c in rows[k].terms()))
    top=base=s.zero
    for mono,c in (rows[k] if terms is None else terms).terms():
        v=s.const(c*den)
        a,b=m+2,m
        for n,d in zip(r.names,mono):
            if not d: continue
            if n=='X':
                v*=Z**d
                a-=d
                continue
            if n[0] in 'pt':
                w=int(n[1:])
                a-=(w+1)*d
                b-=w*d
            v*=s.g[n]**d
        assert min(a,b)>=0,(k,a,b)
        if a<2:top+=v*E**a*U**b
        else:
            assert b>0,(k,a,b)
            base+=v*E**(a-2)*U**(b-1)
    trans={'t'+str(i):-L*(s.g['p'+str(i)]-E**2*V*s.g['b'+str(i)]) for i in range(6)}
    co,rem=divmod(s.sub(top,**trans),L**2+1)
    lead,tail=divmod(rem,E**2*V)
    assert not tail,(k,tail)
    print(k,den,'top,base,front,cofactor',len(top),len(base),len(lead),len(co))
    return den,top,base,lead,co

generic='variable {R S : Type*} [CommRing R] [CommRing S]\n\n'
def generate(k,prev):
    m='QCMN'.index(k)+2
    den,top,base,lead,co=transform(k,m)
    a,b,c,d=[n+k for n in ['signedTop','signedBase','signedFront','signedCo']]
    t=generic+pdef(a,top,False)+pdef(b,base)+pdef(c,lead)+pdef(d,co,False)
    t+=vs+'''variable {I H J : F} {o : F → ℚ}

'''
    t+=hom(k,a,b,den,m)+cancel(k,a,c,d)+value(k,b,c)
    emit('Signed'+k,prev,'Signed initial polynomials of '+k+' at finite K.',t)

def hom(k,a,b,den,m):
    return f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 11000000 in -- collect the derivative weights of the raw row
theorem Signed.hom_{k} (w : Signed z o J I) (H : F) :
    let f := z.frame I H
    {a} z.params f + f.E^2*f.U*{b} z.params f =
      {den}*f.E^2*(f.E*f.U)^{m}*z.{k} := by
  intro f
  have p (i : ℕ) : f.P i = f.E*(f.E*f.U)^i*z.D^[i] z.p := by
    dsimp only [f]
    rw [z.EU w.p]
    dsimp only [Jet.frame,Jet.jet]
    ring
  have t (i : ℕ) : f.T i = f.E*(f.E*f.U)^i*z.D^[i] z.T := by
    dsimp only [f]
    rw [z.EU w.p]
    rfl
  have x : f.Z = f.E*z.X := rfl
'''+simp(chunks[a]+chunks[b]+unfold(k)+['Jet.params','p','t','x','Function.iterate_succ_apply\'','Function.iterate_zero_apply','Nat.reduceAdd'])+'  ring\n\n'

def cancel(k,a,c,d):
    t=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 11000000 in -- cancellation of the two leading signed orders
theorem Signed.top_{k} (w : Signed z o J I) (h : Flow z) (H : F) :
    let f := z.frame I H
    {a} z.params f = f.E^2*f.V*{c} z.params f := by
  intro f
  have j : f.I^2 = -1 := w.imag
  have t (i : ℕ) : f.T i = -f.I*(f.P i - f.E^2*f.V*f.B i) := w.T h H i
'''+simp(chunks[a]+chunks[c]+['t'])
    t+='  linear_combination (norm := (simp only ['+', '.join(chunks[d])+']; ring1)) ('+d+' z.params f) * j\n\n'
    return t

def value(k,b,c):
    return f'''theorem Signed.val_{k} (w : Signed z o J I) (h : Flow z) (H : F) (h0 : z.{k} = 0) :
    let f := z.frame I H
    f.V*{c} z.params f + f.U*{b} z.params f = 0 := by
  intro f
  have n : f.E ≠ 0 := inv_ne_zero w.p
  have e := w.hom_{k} H
  dsimp only at e
  rw [w.top_{k} h H,h0,mul_zero] at e
  apply mul_left_cancel₀ (pow_ne_zero 2 n)
  rw [mul_zero,mul_add,← mul_assoc,← mul_assoc]
  exact e

'''

def join_poly(n,parts,mp=True):
    chunks[n]=[n]+sum((chunks[p] for p in parts),[])
    args='(d : Params R) (f : Frame R)'
    t=f'def {n} {args} : R :=\n    '+balanced([p+' d f' for p in parts])+'\n\n'
    if mp:
        t+=f'''theorem map_{n} (φ : R →+* S) {args} :
    φ ({n} d f) = {n} (d.map φ) (f.map φ) := by
'''+simp([n,'map_add','map_zero']+['map_'+p for p in parts])+'\n'
    return t

def top_pieces(k,A,B,C,D,den,m,top,front,co):
    t=''
    headers=vs+'variable {I H J : F} {o : F → ℚ}\n\n'
    def part(poly,i):
        return s.ctx.from_dict({m:v for m,v in poly.terms() if m[2]==i})
    powers=sorted({m[2] for m,v in top.terms()})
    subs=['u'+str(i) for i in powers]
    for i,u in zip(powers,subs):
        t+=pdef(A+u,part(top,i),False)+pdef(C+u,part(front,i))+pdef(D+u,part(co,i),False)
    t+=join_poly(A,[A+u for u in subs],False)+join_poly(C,[C+u for u in subs])
    t+=headers
    t+=hom(k,A,B,den,m)
    for u in subs:t+=cancel(k+u,A+u,C+u,D+u)
    t+=f'''theorem Signed.top_{k} (w : Signed z o J I) (h : Flow z) (H : F) :
    let f := z.frame I H
    {A} z.params f = f.E^2*f.V*{C} z.params f := by
'''
    if subs:t+=simp([A,C,'mul_add']+[f'w.top_{k}{u} h H' for u in subs])
    else:t+=f'  simp [{A},{C}]\n'
    t+='\n'
    return t

def split_M(prev):
    den,top,base,front,co=transform('M',4)
    A,B,C,D=['signed'+p+'M' for p in ('Top','Base','Front','Co')]
    t=generic+pdef(B,base)+top_pieces('M',A,B,C,D,den,4,top,front,co)
    t+=value('M',B,C)
    emit('SignedM',prev,'Signed M comparison by speed power.',t)

def split_N(prev):
    # First collect the homogeneous identity by profile degree as for Jet.N.
    # In each degree the top terms at each U-power cancel separately.
    a,b,c,d=['signed'+p+'N' for p in ('Top','Base','Front','Co')]
    headers=vs+'variable {I H J : F} {o : F → ℚ}\n\n'
    groups=blocks(r,rows['N'])
    for j,terms in groups.items():
        k='Ng'+str(j)
        den,top,base,front,co=transform('N',5,terms)
        t=generic
        A,B,C,D=[n+'g'+str(j) for n in (a,b,c,d)]
        t+=pdef(B,base)
        t+=top_pieces(k,A,B,C,D,den,5,top,front,co)
        emit('Signed'+k,prev,'Signed N at profile degree '+str(j)+'.',t)
        prev='Signed'+k
    t=generic+''.join(join_poly(n,[n+'g'+str(j) for j in groups],n!=a) for n in (a,b,c))
    t+=headers+f'''theorem Signed.hom_N (w : Signed z o J I) (H : F) :
    let f := z.frame I H
    {a} z.params f + f.E^2*f.U*{b} z.params f =
      {den}*f.E^2*(f.E*f.U)^5*z.N := by
  simp only [{a}, {b}, Jet.N]
  linear_combination w.hom_Ng0 H + w.hom_Ng1 H + w.hom_Ng2 H + w.hom_Ng3 H

theorem Signed.top_N (w : Signed z o J I) (h : Flow z) (H : F) :
    let f := z.frame I H
    {a} z.params f = f.E^2*f.V*{c} z.params f := by
  simp only [{a},{c},mul_add,w.top_Ng0 h H,w.top_Ng1 h H,w.top_Ng2 h H,w.top_Ng3 h H]

'''
    t+=value('N',b,c)
    emit('SignedN',prev,'Assemble the signed N comparison.',t)

def isolate(k,m):
    from math import factorial
    den,top,base,lead,co=transform(k,m)
    K,r0,I,j,e=s.get('K r I j e')
    sub=dict(E=0,Z=1)
    for i in range(6):
        sub['p'+str(i)]=factorial(i)*U**i
        sub['t'+str(i)]=-L*sub['p'+str(i)]
        sub['b'+str(i)]=[1,-U,0,0,0,0][i]
    limit=s.sub(V*lead+U*base,**sub)
    D=(2-e)*K
    M=I**2-L*j
    factor={'Q':s.one,'C':6*L,'M':4*r0,'N':s.const(4)}[k]*U**m
    want={'Q':-8*V+4*M+D-4*K,'C':152*V+8*M-3*D+7*K,
          'M':1754*V+32*M-40*D+130*K,'N':-17864*V-716*M-335*D+1220*K}[k]
    c1,res=divmod(limit-factor*want,L**2+1)
    c2,res=divmod(res,K*r0-1)
    assert not res,(k,res)
    print(k,'resonant limit',len(limit),len(c1),len(c2))
    a='signedFront'+k
    b='signedBase'+k
    n='initial'+k
    t=generic
    t+=f'''def {n} (d : Params R) (f : Frame R) : R :=
    {poly(s,want,symbol)}

variable {{L : Type*}} [Field L] [CharZero L] {{f : Frame L}} {{θ g : ℚ}}

set_option maxRecDepth 8192 in
set_option maxHeartbeats 10000000 in -- evaluate the initial polynomial on the resonant signed jets
theorem Initial.value_{k} (h : Initial f (-θ) g θ) (u : f.U = -(θ:L)) (x : f.Z = 1)
    (sm : g = 0 ∨ f.V = 0) (d : Params L) (unit : d.K*d.r = 1) :
    f.V*{a} d f + f.U*{b} d f =
      ({poly(s,factor,symbol)})*{n} d f := by
'''
    args=chunks[a]+chunks[b]+[n,'h.E']+[f'zero_pow (by decide : {i} ≠ 0)' for i in range(2,13)]
    args+=['zero_mul','mul_zero','add_zero','zero_add']
    t+=simp(args)
    for br in range(2):
        if not br:t+='  rcases sm with rfl|v\n'
        t+='  · norm_num [x,u,h.T,h.P,h.B,falling'+(',v' if br else '')+']\n'
        def coef(c,n):
            z=s.sub(c,V=0) if br else c
            return '('+poly(s,z,lambda key:'(-(θ:L))' if key=='U' else symbol(key))+') * '+n
        t+='    linear_combination '+coef(c1,'h.I')+' + '+coef(c2,'unit')+'\n'
    t+='\n'
    # The first imports the full polynomial identities. The rest form a short chain.
    prev='SignedN Reduction' if k=='Q' else 'Initial'+'QCMN'[m-3]
    emit('Initial'+k,prev,'Evaluate '+k+' on the resonant signed profile.',t)
if __name__=='__main__':
    for k,prev in [('Q','Frame Q'),('C','SignedQ C'),('M','SignedC M'),('N','SignedM N')]:
        if k=='N':split_N(prev)
        elif k=='M':split_M(prev)
        else:generate(k,prev)
    for m,k in enumerate('QCMN',2):isolate(k,m)
