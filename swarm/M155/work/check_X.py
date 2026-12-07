import sys
sys.path.insert(0, 'swarm/M155/gen'); sys.path.insert(0, 'swarm/M155')
import alt1
for R in ("2", "4/3"):
    cert = alt1.fe_sqrt_explore(R)
    cert["ring"]["vars"] += ["XX"]
    cert["chart"]["series"]["x"]["leading"] = "XX"
    alt1.find_orders(cert)
    d = alt1.dump_open(cert, [])
    print(R, "Da[0] =", d["eqs"].get("Da[0]"))
    print(R, "C3[0] =", d["eqs"].get("C3[0]")[:300])
cert = alt1.header(2, 0, True, [])
cert["ring"]["vars"] += ["XX"]
cert["chart"]["series"]["x"]["leading"] = "XX"
alt1.find_orders(cert)
d = alt1.dump_open(cert, [])
print("bounded R=2 Da[0] =", d["eqs"].get("Da[0]"))
