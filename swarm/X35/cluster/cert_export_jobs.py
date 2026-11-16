"""Create four exact rational lift jobs, without starting a solver."""
import hashlib
import json
from pathlib import Path
from cert_bezout import export_job

base = Path("swarm/X35/cluster")
sources = {
    "generic_h": Path("swarm/X30/runs/generic_h.ms"),
    "generic_reduced": Path("swarm/X30/runs/resume_generic_reduced.ms"),
    "toric_generic": Path("swarm/X35/toric_generic_Q.ms"),
}
manifest = {}
for name, original in sources.items():
    copied = base / ("cert_" + name + ".ms")
    assert copied.read_bytes() == original.read_bytes()
    manifest[name] = dict(original=str(original), copy=str(copied),
                          sha256=hashlib.sha256(copied.read_bytes()).hexdigest())
    for order in ("original", "degree"):
        prefix = base / ("cert_" + name + "_" + order)
        manifest[name][order] = export_job(copied, prefix, "liftstd", order)
    if name == "toric_generic":
        for power in (1, 2, 4, 8):
            tag = "guard" + str(power)
            prefix = base / ("cert_" + name + "_" + tag)
            manifest[name][tag] = export_job(copied, prefix, "liftstd", "degree", guard_power=power)
(base / "cert_sources.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
