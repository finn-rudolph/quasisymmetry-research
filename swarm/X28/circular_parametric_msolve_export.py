"""Text-only export of exact rational inputs to msolve format."""
import json
obj=json.load(open('swarm/X28/runs/circular_parametric_linear_system.json'))
for suffix,key in [('linear','raw_equations'),('linear_reduced','pressure_reduced_equations')]:
    pols=[obj['F']]+obj[key]+['sat*x*w*(w-1)-1']
    txt='sat,h,P,x,w\n0\n'+',\n'.join(p.replace('**','^') for p in pols)+'\n'
    assert len(txt)<2000000
    path='swarm/X28/runs/circular_parametric_'+suffix+'.ms'
    with open(path,'w') as fp:fp.write(txt)
    print(path,len(txt))
