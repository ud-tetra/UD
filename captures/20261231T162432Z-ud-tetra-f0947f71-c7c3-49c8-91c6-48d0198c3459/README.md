# Correlation beyond the windows · v0.1

31 December 2026 · UD mathematical development · Physical Promotion = 0

Start with [the addendum](UD_Correlation_Beyond_the_Windows_v0.1.md) and [the claims ledger](claims.csv). This release extends [Correlation persistence v0.1](https://github.com/ud-tetra/UD/blob/cbb023e0fcad908f714fc82e2371b9b040d16488/captures/20261231T015237Z-ud-tetra-f6cb289e-cb7a-4a62-a943-40b2bfaa4da3/UD_Correlation_Persistence_v0.1.md). It leaves that record unchanged.

## Replay

Run in this directory after inspecting the source. Tested with Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5 and SciPy 1.17.0. Allow at least 1 GiB free memory. No input downloads, credentials, solvers or random draws are needed after dependencies are installed.

```sh
python3 -m pip install sympy==1.14.0 numpy==2.3.5 scipy==1.17.0
python3 -B replay.py
```

The first command can be skipped with the dependencies available. Keep assertions enabled. The replay validates SHA256SUMS and all three JSON receipts. It stops on a mismatch.

| Program | What is actually checked |
|---|---|
| [check.py](check.py) | Exact grounded solves on 9, 12, 15 and 18 cells. Pairing, face reduction, window determinants, rank, escape counts, finite separation bounds, cut weights and short lead moments. See [checks.json](checks.json). |
| [mini.py](mini.py) | Five cells with smaller, single-cell windows. Direct signed wedge transitions in exact integer arithmetic and 225 rational entries, with both controls. See [mini.json](mini.json). |
| [full9.py](full9.py) | Nine cells, full 9,492,561 configurations. Direct wedge transitions with both controls and all 961 entries certified by distinct prime residues and an integer size bound. See [full9.json](full9.json) and §7. |

Every finite result is conditional on the stated matrices, launch and observables. The proof-time points are computed bounds, with no finite precision trajectory simulation. The compactness, infinite-lead and all-length arguments require reading the proof. The two programs provide different calculation routes within the same research effort. An external reproduction, a native source law and an unrestricted binding result remain open.
