
# Beam Deflection Calculator (Statics)

Python calculator for reactions, maximum bending moment, and maximum deflection of a simply supported beam under center point load or uniformly distributed load.

## Inputs & Units
- Length L: m (L > 0)
- Point load P: N (P >= 0)
- Distributed load w: N/m (w >= 0)
- Modulus of elasticity E: Pa (E > 0)
- Moment of inertia I: m^4 (I > 0)

## Equations
- Center point load: R_A = R_B = P/2, M_max = P*L/4, delta_max = P*L^3 / (48*E*I)
- Uniformly distributed load: R_A = R_B = w*L/2, M_max = w*L^2 / 8, delta_max = 5*w*L^4 / (384*E*I)

## Verification Cases
1. Center point load: L = 4 m, P = 10000 N, E = 200 GPa, I = 1e-5 m^4
2. Uniform load: L = 6 m, w = 2000 N/m, E = 200 GPa, I = 2e-5 m^4

## Saved Run Example
R_A = R_B = 5000.00 N
M_max = 10000.00 N*m
delta_max = 6.6667 mm

## Limitations
- Assumes linear elastic behavior, homogeneous isotropic material, small deflections, and ideal pin/roller supports.
