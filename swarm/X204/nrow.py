"""Fourth corrected row, grouped by profile degree just like R43."""
from grade import blocks,adddefs,merge
from reduce import vs,defin,unfold,poly,chunks
from gen import emit,balanced,simp

def build_n(r,rows,terms):
    prev='Md RawR43'
    for tag in ['Q','Qd','Qdd','Qddd','C','Cd','M','Md']:
        defin(tag,r,rows[tag])
    t=vs
    for tag in terms:
        part=blocks(r,rows[tag])
        if tag=='vR43':
            adddefs(tag,r,part)
            continue
        t+=adddefs(tag,r,part)
        rhs=balanced([f'z.{tag}g{j}' for j in part])
        t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 7000000 in -- regroup differentiated residuals
theorem Jet.sort_{tag} (z : Jet F) : z.{tag} = {rhs} := by
'''
        t+=simp(unfold(tag)+sum((unfold(tag+'g'+str(j)) for j in part),[]))+'  ring\n\n'
    emit('GradeRows',prev,'Separate degrees before applying the fourth multiplier.',t)
    t=vs
    part=blocks(r,rows['N'])
    for i,f in part.items():
        lhs=[]
        rules=[]
        expr=r.zero
        for tag,v in terms.items():
            for j,b in blocks(r,v).items():
                for l,a in blocks(r,rows[tag]).items():
                    if min(3,j+l)!=i:continue
                    name=tag+'g'+str(l)
                    lhs.append('('+poly(r,b)+') * z.'+name)
                    rules+=unfold(name)
                    expr+=a*b
        q,rem=divmod(expr-f,r.K*r.r-1)
        assert not rem
        name='Ng'+str(i)
        t+=defin(name,r,f)
        t+=defin('co'+name,r,q)
        equation=balanced(lhs)
        t+=f'''set_option maxRecDepth 8192 in
set_option maxHeartbeats 12000000 in -- collect one profile degree of the differential subtraction
theorem Flow.identity_{name} (h : Flow z) :
    {equation} = z.{name} := by
'''
        t+=simp(unfold(name)+sorted(set(rules)))
        t+='  linear_combination (norm := (simp only ['+', '.join(unfold('co'+name))+']; ring1)) z.co'+name+' * h.unit\n\n'
    t+=merge('N',part)
    equation=' +\n      '.join('('+poly(r,x)+') * z.'+tag for tag,x in terms.items())
    t+=f'''set_option maxHeartbeats 2000000 in -- recombine the four degrees
theorem Flow.identity_N (h : Flow z) :
    {equation} = z.N := by
'''
    t+=simp(['Jet.vR43','Jet.N']+['← h.identity_Ng'+str(i) for i in part]+
        ['Jet.sort_'+k for k in terms if k!='vR43'])+'  ring\n\n'
    emit('N','GradeRows','Corrected N from R43, via X157/disk (2).',t)
