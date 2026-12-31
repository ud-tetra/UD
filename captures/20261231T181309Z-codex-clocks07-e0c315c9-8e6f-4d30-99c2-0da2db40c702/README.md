# Observer clocks v0.7 · Replay

Read [What can one observer recover?](UD_One_Record_Geometry_and_Return_Paths_v0.7.md) for the proofs, worked examples, limits and versioned sources. The three questions concern a clock from one history, shared faces from timing alone, and a receiver surrounded by initially quiet cells. The state uses a continuous dimensionless parameter. Every test here is mathematical or synthetic. No physical promotion, registry decision or independent review.

## Run

Use CPython 3.12.16 on 64-bit Linux for the recorded environment. Create a clean virtual environment in the extracted directory.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B replay.py
```

The verification itself runs offline. It verifies SHA256SUMS, checks the plan digest, regenerates each JSON object with assertions enabled and compares it to the record. Success ends with PASS 8 result files. Each producer reads already verified inputs in this directory. No archived report is modified. Integers, masks, classifications, strings and witness vectors must agree exactly. Rounded floating results use relative tolerance 2e-6 and absolute tolerance 1e-9 for the replay comparison only. Platform and linear algebra libraries can affect the ill-conditioned diagnostic in single.py. Inspect a disagreement before reusing it. The mathematical bounds in the paper and explicit assertions in the scripts apply separately.

## Read the evidence

- PLAN.md fixes the main timing comparison. sources.json records external file versions and checksums. claims.csv is a scoped development ledger. The prior published work remains intact.
- timing.py constructs the enclosure and both primary screens. In timing.json each graph's remaining_hex string concatenates 40 ten-digit hexadecimal masks in preparations order. Bit j flags graph_order[j]. A set bit means unexcluded. Sensor pairs in the examples are [bin number, cell number] with time in the open bin between bin number divided by the resolution and the next endpoint. The path and ring launch is separate from the 40 starts. To regenerate any panel record use timing.report(timing.rows(graph), start, resolution).
- aliases.py, refine.py and admissible.py implement the explicitly retrospective arguments. In admissible.json, keys in ties are decimal graph mask, hyphen, zero-based preparation index. The second item of a witness gives the alternate graph. For scaled witnesses the third item gives the diagonal. The extra_ticks case is proved in §3.5. Initial velocity may vary between explanations.
- audit.py checks all primary outcomes with a separate spectral computation. prefix.py recomputes the simultaneous matrix test at 49 cutoffs for each worked example, using only reports whose bins have ended. This is a post-panel visualization. No monotonicity of the numerical count of remaining candidates is assumed. Each prefix uses all 38 graph hypotheses.
- single.py checks the resonance example, exact path visibility and a deliberately sensitive numerical reconstruction. return_path.py verifies the incidence algebra and example formulas. Its last two discrepancies concern the first-order flow at the listed sample times. Its recurrence uses the exact integer pairs and reports rounded projections.
- Each producer writes its JSON to standard output. The replay is a constructor check. No accuracy estimate for a wider population should be inferred from enumerating these cases.

Physical Promotion = 0. Contact admission, hardware calibration, biological sensing and the mapping to physical time remain open.
