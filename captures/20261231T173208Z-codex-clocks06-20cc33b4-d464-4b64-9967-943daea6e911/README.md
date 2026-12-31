# Shared clocks and a transfer test · UD v0.6

**Development · 31 December 2026 · Physical Promotion = 0.**

Start with [the addendum](UD_Clock_Selection_Distance_and_Transfer_v0.6.md) and [claim ledger](claims.csv). The [two-path test](BENCH.md) includes the SI calibration, input assignments, work integrals, controls and rejection rules. The quiet receiver and the changed inductances distinguish this experiment from Observer Clocks v0.5. The [sources](sources.json) pin earlier mathematics and governance. No registry or device claim is advanced.

## Replay

Use Python 3.12 with the versions in requirements.txt, plus ngspice 44.2 on PATH. The recorded run used Python 3.12.16 on Linux x86-64 and Debian's ngspice 44.2+ds-1. The simulator itself is not bundled. From this directory run the following.

```sh
python3 -B replay.py
```

Pass `--exe /absolute/path/to/ngspice` for a local installation or `--math-only` to skip the circuit simulations explicitly. The replay checks SHA256SUMS, asserts the algebraic and finite results, and compares regenerated JSON recursively with floating-point tolerances of 0.000002 relative or 0.000000001 absolute. These are replay settings. Physical criteria appear in BENCH.md. Simulator versions can shift integration meshes. Inspect the separately regenerated output if comparing a different version.

| Producer | Stored output | Scope |
|---|---|---|
| clock_check.py | clock.json | Signed incidence, shortest paths, projector, rate separation, restricted rows and flow |
| joint.py | joint.json | Finite bin quadrature and high-precision propagation |
| packet_check.py | packet.json | 16-state restriction, conjugacy, symbolic endpoint and flux integrals |
| circuit.py | circuit.json | Actual ngspice execution, interpreted normalized traces and adverse controls |

To regenerate all 72 fine-grid netlists and synthetic time series in a fresh directory, run the command below. Use a new directory outside the capture. The site replay also includes these records in the synthetic directory.

```sh
python3 -B circuit.py --export ../new-traces > ../new-results.json
```

Each file stem encodes board, donor, polarity, setting, normalized series loss and opposing capacitor perturbation. Columns are physical time in seconds and dimensionless p, q, j, m. The initial row is the imposed preparation. The remaining rows interpolate simulator timestamps to the grid. Controlled sources in the SPICE decks implement ideal transformer relations. No measured traces are included. The tabulated targets were known in advance. The numerical checkout is neither an independent review nor a blinded hardware run. To use the comparator programmatically, import score from circuit.py and supply a calibrated 4 × 257 array of p, q, j, m, board name pair or tanks and donor index 0 for A or 1 for B. Keep the setting hidden until predictions are recorded. Real data need separate qualification, key custody and energy certificates.

## Computational scope

The six-label screen enumerates all nonempty subsets and is exponential in the number of candidate tetrahedra. Integer matrix powers are dense and have bit cost growing with distance. A single direct radius scan uses one symmetric eigensolve per ball, cubic in the number of accessible cells. The current implementation is an audit, without a performance or scalability claim. The four-cell finite-window calculation in joint.py integrates over the two start-value wedges by scaling each interval to a unit segment, using polar coordinates on the two slopes and integrating the radial Gaussian exactly. It uses 8-point Gauss–Legendre rules on each segment and 48 points per angular quadrant. The asymptotic test propagates the incidence generator with 80-decimal-digit arithmetic. This separate implementation check shares its constructor with the proofs.

Source placement and review status are in the enclosing GitHub event and manifest. The replay archive is a development record. Retain the original signed data and any independent audit separately.
