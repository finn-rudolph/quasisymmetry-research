# Last updated 2026-11-24 12:01 by M85 (Claude Fable 5.2)
# M85: chart specs added to M83's (source this file; it sources swarm/M83/work/units.sh).
# The corner charts of the vertex blow-up with theta = the PRODUCT of the boundary variables (no th= entry):
. swarm/M83/work/units.sh
U_utP="${U_utT/th=T;/}"; U_vtP="${U_vtT/th=T;/}"; U_rtP="${U_rtT/th=T;/}"; U_qtP="${U_qtT/th=T;/}"
U_Z2P="${U_Z2/th=T;/}"; U_Z3P="${U_Z3/th=T;/}"; U_ZNP="${U_ZN/th=T;/}"
ORD[utP]="${ORD[utT]}"; ORD[vtP]="${ORD[vtT]}"; ORD[rtP]="${ORD[rtT]}"; ORD[qtP]="${ORD[qtT]}"
ORD[Z2P]="${ORD[Z2]}"; ORD[Z3P]="${ORD[Z3]}"; ORD[ZNP]="${ORD[ZN]}"
