"""Tiny synthetic exact control, preserving variable names and full guard."""
from pathlib import Path
from flint import fmpq_mpoly_ctx
C=fmpq_mpoly_ctx.get(('sat','H','P','W','X','Y'),ordering='lex');s,H,P,W,X,Y=C.gens();G=X*Y*(2*Y-1-W)*(2*Y-2-W)*(Y-1-W)*((Y-1)*(3*Y-2*W)-X*Y)
f=[P,H,W,X,Y,H+W,s*G-1];Path('swarm/X35/runs/rank2_control_input.ms').write_text('sat,H,P,W,X,Y\n0\n'+',\n'.join(map(str,f))+'\n')
