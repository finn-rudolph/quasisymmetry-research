# Last updated 2026-11-22 17:32 by X41 (Codex), structural assistant
"""Exact light cubic/quartic specialization at g=-6h; no GB or solver."""
import itertools,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse,clear_substitution
H=Path(__file__).resolve().parent
d=json.loads((H/'runs/quadratic_elimination.json').read_text());names=d['names']
c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);h,g,X,Y=c.gens();zero=c.constant(0);one=c.constant(1)
start=time.time()
def specialize(s):return clear_substitution(parse(s,c,names),1,one,6*h,c)
F=specialize(d['F']);G=specialize(d['G'])
def coefficients(f,index):
    grouped={}
    for mon,co in f.to_dict().items():
        mm=list(mon);power=mm[index];mm[index]=0
        grouped.setdefault(power,{})[tuple(mm)]=co
    return [c.from_dict(grouped.get(k,{})) for k in range(max(grouped,default=0)+1)]
f0,b=coefficients(F,3);ell,f,e=coefficients(G,3)
assert F==b*Y+f0 and G==e*Y**2+f*Y+ell
b0,b1,b2=coefficients(b,2);e0,e1=coefficients(e,2)
R=e*f0**2-f*b*f0+ell*b**2
assert R==b*b*G-(e*b*Y+f*b-e*f0)*F
assert specialize(d['resultant'])==e*R
assert len(coefficients(R,2))==9
delta=b2*e0**2-b1*e0*e1+b0*e1**2
def determinant(M):
    n=len(M);out=zero
    for perm in itertools.permutations(range(n)):
        term=one
        for i,j in enumerate(perm):term*=M[i][j]
        inversions=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        out+=(-term if inversions%2 else term)
    return out
def resultant(A,B):
    m=len(A)-1;n=len(B)-1;rows=[]
    for k in range(n):rows.append([zero]*k+list(reversed(A))+[zero]*(n-k-1))
    for k in range(m):rows.append([zero]*k+list(reversed(B))+[zero]*(m-k-1))
    return determinant(rows)
bc=resultant(coefficients(b,2),coefficients(f0,2))
assert resultant(coefficients(b,2),coefficients(e,2))==delta
ce=clear_substitution(f0,2,e1,e0,c)
fe=clear_substitution(f,2,e1,e0,c)
bp=clear_substitution(b.derivative(2),2,e1,e0,c)
assert f0.degrees()[2]==3 and f.degrees()[2]==2 and b.derivative(2).degrees()[2]==1
tnum=e1*ce-fe*bp
Delta=314876*h**4+9833*h**2-207
xe=(297*h**3-35*h)/4
beval=clear_substitution(b,2,one,-xe,c)
ceval=ce/e1**3
feval=fe/e1**2
teval=tnum/e1**3
assert beval==576*h**2*Delta
assert clear_substitution(e,2,one,-xe,c)==0
assert Delta.gcd(ceval).is_constant()
assert Delta.gcd(teval).is_constant()
assert Delta.gcd(feval).is_constant()
assert Delta.gcd(bc).is_constant()
assert Delta.gcd(Delta.derivative(0)).is_constant()
def reduce_delta(p):
    while p and p.degrees()[0]>=4:
        power=p.degrees()[0]
        lead={}
        for mon,co in p.to_dict().items():
            if mon[0]!=power:continue
            mm=list(mon);mm[0]=0;lead[tuple(mm)]=co
        p-=c.from_dict(lead)*h**(power-4)*Delta/314876
    return p
rco=coefficients(R,2);qco=[zero]*8;qco[7]=rco[8]
for k in range(6,-1,-1):qco[k]=rco[k+1]+xe*qco[k+1]
Q7=sum((a*X**i for i,a in enumerate(qco)),zero)
remainder=rco[0]+xe*qco[0]
assert R==(X-xe)*Q7+remainder
assert not reduce_delta(remainder)
Q7=reduce_delta(Q7)
assert not reduce_delta(R-(X-xe)*Q7)
Q7monic=reduce_delta(Q7*(314876*h**2+9833)/(207*13359066277478400))
assert coefficients(Q7monic,2)[7]==1
assert not reduce_delta(R-13359066277478400*h**2*(X-xe)*Q7monic)
items={'b':b,'c':f0,'e':e,'f':f,'ell':ell,'R8':R,
       'leading_R8':coefficients(R,2)[8],'delta_infinity':delta,
       'delta_graph_bc':bc,'c_at_e_root_numerator':ce,
       'R_simple_spurious_test':tnum,'Delta':Delta,'x_e':xe,
       'b_at_xe':beval,'c_at_xe':ceval,'f_at_xe':feval,'simple_test_at_xe':teval,
       'R7_monic_mod_Delta':Q7monic}
record={};factor_records={}
for label,p in items.items():
    record[label]=str(p)
    print('POLY',label,'terms',len(p),'degrees',p.degrees(),flush=True)
    if label in ['b','c','e','f','ell']:
        print('EXACT',label,p,flush=True)
    if not p.degrees()[2] and not p.degrees()[3]:
        unit,factors=p.factor();check=c.constant(unit)
        for q,power in factors:check*=q**power
        assert check==p
        factor_records[label]={'unit':str(unit),'factors':[[str(q),int(power)] for q,power in factors]}
        print('FACTORS',label,[(str(q),int(power)) for q,power in factors],flush=True)
for label,p in [('c_at_e_root_numerator',ce),('R_simple_spurious_test',tnum),('delta_graph_bc',bc)]:
    gg=delta.gcd(p)
    record['gcd_infinity_'+label]=str(gg)
    print('GCD infinity',label,gg,flush=True)
def univar_divmod(A,B):
    assert B and not any(B.degrees()[1:])
    Q=zero
    while A and A.degrees()[0]>=B.degrees()[0]:
        term=(A.leading_coefficient()/B.leading_coefficient())*h**(A.degrees()[0]-B.degrees()[0])
        Q+=term;A-=term*B
    return Q,A
def bezout(A,B):
    r0,r1=A,B;s0,s1=one,zero;t0,t1=zero,one
    while r1:
        q,r=univar_divmod(r0,r1)
        r0,r1=r1,r;s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
    assert r0.is_constant()
    s0=s0/r0;t0=t0/r0
    assert s0*A+t0*B==one
    return [str(s0),str(t0)]
bezout_records={label:bezout(Delta,p) for label,p in
                [('c_at_xe',ceval),('f_at_xe',feval),('simple_test_at_xe',teval),
                 ('delta_graph_bc',bc),('Delta_derivative',Delta.derivative(0))]}
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'names':names,'polynomials':record,'factorizations':factor_records,
     'bezout_against_Delta':bezout_records,
     'identities_checked':['F=bY+c','G=eY^2+fY+ell','R8=b^2G-(ebY+fb-ec)F',
                           'old_resultant_specialized=e*R8','delta_infinity=Res_X(b,e)',
                           'b(x_e)=576h^2*Delta','Delta squarefree',
                           'gcd(Delta,c(x_e))=gcd(Delta,e1*c(x_e)-f(x_e)*bprime(x_e))=1',
                           'gcd(Delta,Res_X(b,c))=1',
                           'R8=13359066277478400*h^2*(X-x_e)*R7_monic mod Delta'],
     'scope':'Conditional family on g=-6h, with originalD equivalent to h!=0; no low-formula necessity claim.'}
payload=(json.dumps(out,indent=2)+'\n').encode();assert len(payload)<2000000
(H/'runs/guard_minus6.json').write_bytes(payload)
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
