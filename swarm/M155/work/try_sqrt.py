import sys, json
sys.path.insert(0, "swarm/M155/gen"); sys.path.insert(0, "swarm/M155")
import alt1, check
R = sys.argv[1]
cert = alt1.fe_sqrt_explore(R)
orders = alt1.find_orders(cert)
print("orders", orders)
d = alt1.dump_open(cert, [])
json.dump(d, open(f"swarm/M155/work/sqrt_lead_{R.replace('/','_')}.json", "w"))
for n, f in d["eqs"].items():
    print(n, f[:300])
