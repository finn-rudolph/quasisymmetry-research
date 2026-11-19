# Last updated 2026-11-18 21:59 by X37
"""On h!=0, express one-parity diagonal equations in H=h^2 and normalized jets."""
from flint import fmpq_mpoly_ctx, Ordering


def simplify(used, rows):
    """Select a Laurent scaling by support, then reduce later rows by earlier ones."""
    i_h = used.index("h0")
    i_b = used.index("s1v")
    i_n = used.index("nr3") if "nr3" in used else None
    names = [dict(h0="H",s1v="B",s2v="W",nr3="N")[n] for n in used]
    ctx = fmpq_mpoly_ctx.get(names,Ordering.degrevlex)
    decomposed = [(st,label,f.to_dict()) for st,label,f in rows]
    candidates = []
    for sign in (1,-1):
        for b_power in (-3,-1,1,3):
            for n_power in (range(-3,4) if i_n is not None else (0,)):
                mapped = []
                for st,label,poly in decomposed:
                    powers = {m:sign*int(m[i_h]+b_power*m[i_b]+(n_power*m[i_n] if i_n is not None else 0)) for m in poly}
                    offset = min(powers.values())
                    if any((v-offset)%2 for v in powers.values()):
                        break
                    out = {}
                    for m,c in poly.items():
                        mon = list(m)
                        mon[i_h] = (powers[m]-offset)//2
                        out[tuple(mon)] = c
                    mapped.append((st,label,ctx.from_dict(out)))
                if len(mapped) != len(rows):
                    continue
                degrees = [int(f.total_degree()) for _,_,f in mapped]
                candidates.append(((max(degrees),sum(degrees),abs(b_power)+abs(n_power),sign<0),sign,b_power,n_power,mapped))
    _, sign, b_power, n_power, mapped = min(candidates,key=lambda item:item[0])
    basis = []
    for st,label,f in sorted(mapped,key=lambda row:(row[0],row[2].total_degree(),len(row[2]),row[1])):
        # Each division replaces f by f-q*g with g already among the retained rows.
        other = f
        while other:
            for _,_,g in basis:
                _, other = divmod(other,g)
            if other == f:
                break
            f = other
        if other:
            basis.append((st,label,other/other.leading_coefficient()))
    return names,basis,(sign,b_power,n_power)
