"""Endpoint test, after the first weight A vanishes."""
import runpy

runpy.run_path("swarm/X293/edge.py",init_globals={"zero_A":True})
