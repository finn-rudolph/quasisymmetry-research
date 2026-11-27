# Last updated 2026-11-27 00:54 by X45
"""Necessary KP double-zero projection on and off the first fourth-jet pivot."""
import pickle
from flint import nmod_mpoly_ctx, Ordering
from qslib import weights,msolve
from audit import LANE, P

root=LANE/'scratch'
parsed,_=weights.read_input(root/'r1/KP2ndW1.ms')
ns=tuple(parsed.variables)
ctx=nmod_mpoly_ctx.get(ns,P,Ordering.degrevlex)
v=dict(zip(ns,ctx.gens()))
h,s,d,r=(v[n] for n in ('ph','ps','e3_3','e4_4'))
jr=ns.index('e4_4')
# Strip the inverse from the W2 guard. The input fixes its exponent to one.
guard=ctx.from_dict(parsed.polys[-1]).derivative(ns.index('zg1'))
with (root/'KP2nd_projection.pkl').open('rb') as f:
    _,orig,polys,_=pickle.load(f)
orig=list(map(ctx.from_dict,orig))
A=orig[0].derivative(jr)
L=3*h*h+3*h*s+2*d
assert not divmod(A,h*h*L)[1]
projected=guard.resultant(orig[0],jr)
targets=('e3_3','ph','ps')
pg=list(map(ctx.from_dict,polys))
print('guard terms',len(projected),'pivot factors',A.factor(),flush=True)
tiny=msolve.write_input(root/'double_kp_proj.ms',pg,P,targets,guards=[h*s*L,projected])
exceptional=msolve.extend_input(root/'r1/KP2ndW1.ms',root/'double_kp_exceptional.ms',[L])
for name,f in [('normal',tiny),('exceptional',exceptional)]:
    ans=msolve.run_msolve(f.path,mode='g2',linalg=2,threads=4,timeout=28,max_rss_gb=2.5)
    print(name,ans.summary(),f.sha256,ans.answer.vdim() if ans.answer.status!=msolve.NO_ANSWER else ans.answer.reason,flush=True)
    if ans.answer.status==msolve.BASIS:
        print('basis length',len(ans.answer.basis),flush=True)
# Work in the finite projected algebra of the ordinary patch. Its two inverse
# variables are independent of the original inverses, which are redundant here.
projected_basis=msolve.read_answer(str(tiny.path)+'.out',mode='g2')
assert projected_basis.status==msolve.BASIS and projected_basis.vdim()==138
full=msolve.write_input(root/'double_kp_finite.ms',orig+list(projected_basis.basis),P,ns)
ans=msolve.run_msolve(full.path,mode='g2',linalg=2,threads=4,timeout=42,max_rss_gb=2.5)
print('finite lift',ans.summary(),full.sha256,
      ans.answer.vdim() if ans.answer.status!=msolve.NO_ANSWER else ans.answer.reason,flush=True)
