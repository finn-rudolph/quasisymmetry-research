STATUS 12:41 | now: construct ramified expansion at a given order | since last: traced both sites and existing Euler proof | next: specialize one finite-extension theorem twice
X162 §2 allows choosing embeddings, but the pressure consumers already fix
both places. Use the actual pair in ChartAt.place. For a finite extension
use a primitive element and MomentField.Puiseux.exists_uniformizer_core
inside that extension. Lift by EulerLift.P, then normalize by a root in a
finite extension of the residue. Prove the residue degree bound by lifting
a basis. Target the differential identity by separability after mapping,
which will avoid a choice of derivative on the normalizing root.
