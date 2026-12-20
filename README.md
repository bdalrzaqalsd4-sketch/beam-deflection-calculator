# Beam Deflection Calculator (Statics)

Python calculator for reactions, maximum bending moment, and maximum deflection of a simply supported beam under center point load or uniformly distributed load.

## How It Works & How to Run
1. Validate positive geometry/material inputs (`L`, `E`, `I`) and non-negative loads (`P`, `w`).
2. Compute support reactions (`R_A`, `R_B`), maximum bending moment (`M_max`), and maximum deflection (`delta_max`) for the selected load case.
3. Run the script from the terminal:
   ```bash
   python beam_analysis.py
