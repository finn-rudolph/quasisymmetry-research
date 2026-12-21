"""M278 referee: maximal power of k in X162's raw P5 rows (free shear, no transported pairs).
On any conic D does not raise the k-degree (Dk = -k x/lambda, Dx and the jets P_i, T_i have k-degree <= 0), so this
bounds the k-degree of the particular rows on every conic, for every lambda."""
import sys
sys.path.insert(0, "swarm/X162")
import cartesian as C
rows = C.raw(4, plateau=False)
ik, iki = C.names.index('k'), C.names.index('ki')
for key, f in rows.items():
    print(key, "max k-power", max(m[ik] for m in f.to_dict()), " max ki-power", max(m[iki] for m in f.to_dict()))
