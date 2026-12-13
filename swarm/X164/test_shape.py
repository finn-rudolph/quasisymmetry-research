import sympy as s, json
A,w,x,r=s.symbols('A om x r')
f=s.sympify(json.load(open('swarm/X31/runs/pressure_double_reduced.json'))[0]['poly'])
print(s.factor(f.subs({r:-A,x:3*A/(4*(A**4-1))})))
