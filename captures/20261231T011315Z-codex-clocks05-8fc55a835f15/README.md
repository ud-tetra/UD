# Observer clocks and the return test · UD v0.5

**RESULT —** Exactly interchangeable ideal signal histories can produce incompatible raw clocks. The return test separates three specified circuits. The coupled voltage pair also admits a realization with two independent tanks. All data here are synthetic or mathematical. Physical Promotion = 0.

**Read** [the mathematical addendum](UD_Observer_Clocks_and_Return_Test_v0.5.md), [the bench protocol](BENCH.md) and [the claim ledger](claims.csv). See [the project portal](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/) for context. No claim of experimental validation, irreversibility or universal clock selection.

## Reproduce

Run from the capture or extracted package directory with assertions enabled. Reference environment used Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5, SciPy 1.17.0. The clock certificate requires only the standard library. No network access or instruments are needed.

```sh
sha256sum --check SHA256SUMS
export OPENBLAS_NUM_THREADS=1
python -B clock.py --check
python -B verify.py --check
python -B bench.py --check
```

- clock.py computes clock.json using integer incidence, rational inequalities, interval-certified Taylor sums, sampled two-threshold state sets and initialized bit reachability. Its two reader indices in the report are ordered 1 then 2.
- verify.py reconstructs the graded operators and circuit coordinate maps with SymPy and checks symbolic.json.
- bench.py reads the four ideal C and L decks, assembles Kirchhoff dynamics in SI units, simulates records, runs adversarial controls and compares the entire sweep to bench.json. The parser reads capacitor, coil and initial-condition lines. An external SPICE implementation has not been tested. Rounded sweep residuals can differ in the last digit on other platforms.
- Running without `--check` rewrites result files. Use only a working copy for regeneration. The SI examples in the .cir files have unit positive test level. They specify ideal initial conditions. They do not implement a precharge fixture or autonomous switching.

## Trial format and blind scoring

The following complete checkout uses a **new** directory. It intentionally includes the synthetic key for rehearsal. Never mix it with hardware evidence.

```sh
python -B bench.py --example demo
python -B score.py blind demo > locked.json
python -B score.py reveal demo locked.json demo/synthetic-key.json
```

Hardware cutover requires a separate custodian, the external calibration and pre-intake process in BENCH.md §4, and fresh records. Copy only the schema from the generated example. Record every SI voltage in the physical polarity of the circuit. For a hardware directory omit the key until the blind scores have been sealed. Use the following fields in block.json.

| Field | Contract |
|---|---|
| source, qualified | `hardware` and a boolean declaration from the independent custodian |
| V_unit_V, T0_s | Positive reference voltage in volts and model unit in seconds |
| protocol_sha256, key_sha256 | Lowercase SHA-256 of the exact protocol and withheld JSON key bytes |
| raw_archive, calibration, precommit | Three distinct external files in the directory. Each record has `name` and `sha256`. The precommit must include the key, protocol and analysis hashes and a trusted time prior to acquisition. Keep it separate from later trace hashes. |
| trials | 20 unique records with `id`, `name`, `sha256`, `test`, `k`, `bound`, `clipped` and `launch_verified`. Test is `chain` or `transfer`. Bound is total normalized error. |
| Answer key | Map trial IDs to `coupled`, `disconnected`, `hold` or `chain`. The withheld exact file bytes must match the agreed hash. |

Keep block.json, all evidence files, the blind output and their digests under separate custody. The reveal step recomputes the result, checks the frozen key bytes and the complete signed challenge matrix. The tool verifies file consistency and numeric gates only. It cannot attest to device origin, validate the calibration argument or certify timestamps. Independent review of those records remains required. A hardware result can at most be a match pending review. A qualification error exits with status 2. Never promote a partial run.

## Provenance

The mathematical inputs and source roles are listed in §7 and sources.json. The pre-sweep protocol digest is embedded in bench.py. The original v0.4 common-instant prediction and the v0.5 descending-level protocol use distinct comparison times. The exploratory inputs and known target features are disclosed. New claims are confined to this addendum. All implementations share one constructor.
