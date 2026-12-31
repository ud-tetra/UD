Unified Dynamics | Spectral readout and the SPH endpoint window | v0.1
30 December 2026. Mathematical development only. Physical Promotion = 0.

Start with UD_Spectral_Readout_and_SPH_v0.1.md. The full proof of the improved
SPH bound is in SPH_Endpoint_Lower_v0.1.md. The two are separate comparisons.

Extract all files. With Python 3.10+ and SymPy 1.14.0 installed, run

python3 -B replay.py

The driver checks SHA256SUMS and compares three fresh outputs with included JSON.
spectral.py verifies characteristic polynomials, projectors, zeros, the radial
protected spaces, the frozen tree and the two signed counterexamples.
verify_bound.py uses pair.csv to verify the all-phase endpoint lower bound.
compare.py uses trial.json to evaluate an exact feasible upper witness and
checks the single-slot release argument. The integers in trial.json were
proposed from v0.33c numerical outputs. They are the actual replay inputs.
The archive needs no external original study archives or physical data.
sources.json records identifiers for historical sources. No archived binary,
proprietary device data, or third-party packages are bundled.
