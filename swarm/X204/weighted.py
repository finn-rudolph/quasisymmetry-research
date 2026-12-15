"""Leading Q,C for T at twice the weight, and C,N at weight one.
Use the same representation of the scaled jet for either weighting.
The integer polynomials can be specialized through any ring map."""
from signjets import *
def weight(n,j):
    if n=='X':return 1
    if n[0] in 'pt':return int(n[1:])+(1 if n[0]=='p' else j)
    return 0

def norm(k,j):
    den=lcm(*(int(c.q) for _,c in rows[k].terms()))
    def wt(m):return sum(weight(n,j)*d for n,d in zip(r.names,m))
    w=max(wt(m) for m,c in rows[k].terms())
    out=s.zero
    for m,c in rows[k].terms():
        term=E**(w-wt(m))*den*c
        for n,d in zip(r.names,m):
            if d:term*=s.g['Z' if n=='X' else n]**d
        out+=term
    return den,w,out

def build(k,j,prev):
    den,w,out=norm(k,j)
    tag='weight'+k+str(j)
    print(tag,'denominator',den,'weight',w,'terms',len(out))
    t=generic+pdef(tag,out)+vs+f'''
set_option maxRecDepth 10000 in
set_option maxHeartbeats 13000000 in -- clear the jet scaling and collect the whole row
theorem Jet.{tag}_eq (z : Jet F) (H : F) :
    {tag} z.params (z.weighted H {j}) = {den}*H^{w}*z.{k} := by
'''+simp(chunks[tag]+unfold(k)+['Jet.weighted','Jet.params',"Function.iterate_succ_apply'",'Function.iterate_zero_apply','Nat.reduceAdd'])+'  ring\n\n'
    emit('Weight'+k+str(j),prev,'Homogenize '+k+' with spin weight '+str(j)+'.',t)

def split_ordinary(prev):
    den,w,out=norm('N',1)
    parts=[]
    for i,group in blocks(r,rows['N']).items():
        name='weightNg'+str(i)
        parts.append(name)
        k='Ng'+str(i)
        f=s.zero
        for m,c in group.terms():
            term=E**(w-sum(weight(n,1)*d for n,d in zip(r.names,m)))*den*c
            for n,d in zip(r.names,m):
                if d:term*=s.g['Z' if n=='X' else n]**d
            f+=term
        out-=f
        t=generic+pdef(name,f)+vs+f'''
set_option maxRecDepth 10000 in
set_option maxHeartbeats 9000000 in -- collect one profile degree of the ordinary comparison
theorem Jet.{name}_eq (z : Jet F) (H : F) :
    {name} z.params (z.weighted H 1) = {den}*H^{w}*z.{k} := by
'''+simp(chunks[name]+unfold(k)+['Jet.weighted','Jet.params',"Function.iterate_succ_apply'",'Function.iterate_zero_apply','Nat.reduceAdd'])+'  ring\n\n'
        module='WeightNg'+str(i)
        emit(module,prev,'Weight-one N at profile degree '+str(i)+'.',t)
        prev=module
    assert not out
    t=generic+join_poly('weightN1',parts)+vs+f'''
theorem Jet.weightN1_eq (z : Jet F) (H : F) :
    weightN1 z.params (z.weighted H 1) = {den}*H^{w}*z.N := by
'''+simp(['weightN1','Jet.N','mul_add']+['z.'+p+'_eq' for p in parts])+'\n'
    print(simp(chunks['weightN1'],indent=4))
    emit('WeightN1',prev,'Weight-one N comparison.',t)

if __name__=='__main__':
    build('Q',2,'Weighted Q')
    build('C',2,'WeightQ2 C')
    build('C',1,'WeightC2')
    split_ordinary('WeightC1 N')
