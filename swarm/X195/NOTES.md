STATUS 20:49 | now: longitudinal jet differentiation | since last: checked the coordinates and corrected the frame comment | next: derivative commutation, then projections and polynomial comparison

Work in lean-pressure only. The target is QS.RankDisk.jet_velocity in RankDiskReconstructVelocity.
Source X157/disk with M253 review. At fixed moving x,z the change y=z-s(l)x costs -s'x in
the axial derivative. The moving field has +q s' x in the z component. The tangent term
in (N/k)' is -T. No change to the frozen formula. No V or L assumption should enter.

Plan to differentiate the projected displacement along the moving field, using M244's
Frenet equations, and compare jets via M253's partial and product rules. For the missing
D rule, induct on total degree using jet_du and jet_dv and symmetry of the second derivative.
Keep all new modules upstream of RankDiskReconstructVelocity so downstream lanes stay untouched.
