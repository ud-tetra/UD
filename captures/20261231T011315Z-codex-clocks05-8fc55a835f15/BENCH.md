# A two-voltage test for the return event · v0.5

**CANDIDATE · Physical Promotion = 0.** This is a protocol and a synthetic checkout. It is not a physical result or an independently registered experiment. Record this document's digest before running the circuit stress test. The analytic targets are known. The clock window and preparation were selected during exploratory analysis. Do not classify them as new held-out evidence.

## 1. Questions and decisions

**A.** Can two different readers of a four-node oscillator count different numbers of reversals in a common interval? In the normalized ideal chain the expected sampled counts on ports 1 and 2 are 14 and 12 at the end of the window. This compares two signal clocks. The initialized event model on the same incidence permits at most one count of separation between the two cells.

**B.** Can two voltage traces distinguish three specified circuits without fitting a period? Find the maximum signed voltage difference and its first subsequent return through the starting level. The coupled-sector equivalent and disconnected circuit have the same voltage difference throughout. At its descending return, one circuit has zero voltage on port A and the other has its starting voltage. The hold circuit has a smaller maximum. An alternative circuit realizing the same full response cannot be distinguished by this test. In particular the coupled-sector equivalent itself uses two independent tanks.

These are separate experiments. Neither requires a person, an AI agent, a utility grid or a universal clock. Neither design uses a mains connection. No measured traces from either fixture have been supplied.

## 2. Component targets, units and acquisition

Choose positive reference inductance $L$ in henries, capacitance $C$ in farads and voltage $V_*$ in volts. Define $T_0=\sqrt{LC}$ seconds, $I_*=V_*\sqrt{C/L}$ amperes. The simulation examples use $10$ mH, $1$ µF and $10$ mV, giving $100$ µs and $0.1$ mA. These are engineering choices. For any achieved components use a separate characterization, never a fit to a held-out response. Keep the actual signed sample times and use an independent trigger at release. Save the component list, reference values and uncertainties.

**A · Four-port chain.** Connect one shunt C at each of four nodes. Put one L between successive pairs. Each end has a shunt $L/3$, each middle node a shunt $L/2$. Set capacitor voltages to $kV_*(3,3,1,-1)$ with all currents zero, then isolate all preparation sources. Sense nodes 1 and 2 relative to the reference. Record simultaneous samples at $t_j=jT_0/32$ for $j=0,\ldots,768$. The example spacing is $3.125$ µs over $2.4$ ms. The required total bound per normalized voltage is $1/16$ including the response error, reading noise, timebase and launch error. The two sample clocks start with positive memory. A reading at or below $-1/8$ switches a positive memory to negative, and a reading at or above $1/8$ switches a negative memory to positive. Count switches. Initialize both counts to zero. Retain every sample. Compare to the exact interval calculation in clock.py. Use $k=+1,-1$ as polarity controls. A first reversal in either direction counts once.

**B · Reduced event circuits.** Capacitors from A and B to the same reference are $3C$ and $2C$. Initialize $V_A=kV_*, V_B=0$. The sign of the mathematical second port is reversed. Keep both channels live even in hold. Positive current follows the named direction.

| Blinded condition | Inductors | Initial current in named direction |
|---|---|---|
| Coupled-sector equivalent | reference to A, $L/15$ and reference to B, $L/10$ | $+6kI_*$ and $-6kI_*$ |
| Disconnected mediator | B to A, $L/6$ | $+6kI_*$ |
| Hold | reference to A, $L/6$. B remains at its initial value | $+6kI_*$ |

The transfer circuits realize the restricted voltage task. A full ten-face measurement and a separately instrumented mediator would be needed to test other internal assertions of v0.4. The signed levels $k=\pm1,\pm9,\pm11$ are the six inherited v0.4 challenge values. The trial matrix has three transfer conditions per level plus two chain polarities, giving 20 records per block. Treat this as deterministic validation. Lock replicates and coverage separately if estimating population performance.

Use simultaneous, high-impedance channels, a verified common reference, and an independently measured release marker. Record the initial conditions on separate preparation channels, including currents. The decks describe ideal initial states, not a switch or current-preparation controller. Independently qualify source isolation, actual precharge, switching transients and sensor loading before using hardware. No construction or instrument rating has been certified here. Matched precharge is a real experimental dependency. Superposing separate responses is a different linearity test and cannot verify a simultaneous launch.

For B the first record is at release. The largest gap is at most $T_0/32$, with final time between $1.6T_0$ and $1.8T_0$. A nominal block uses 112 intervals over $7T_0/4$. The normalized total error must be at most $1/32$ on each port across the whole window. Timing uncertainty including clock scale must enter that bound. No alignment to the theoretical return time or rescaling by the largest observed voltage is permitted.

## 3. Frozen features and qualification

Report $a=V_A/(kV_*)$, $b=-V_B/(kV_*)$ and $d=a+b$. Record the largest sampled $d$, using the first maximum in a tie. From that index take the first subsequent sample with $d\le1$. Do not interpolate. If no such return exists in a qualified window, the prediction fails. At measurement precision use the following closed acceptance regions. The maximum bounds follow from the worst permitted spacing and errors. The three return bounds are derived in the manuscript.

| Hypothesis | Maximum band | Port A at the selected sample |
|---|---|---|
| Coupled-sector equivalent | $[\sqrt6-5/32,\sqrt6+1/16]$ | $[-7/32,7/32]$ |
| Disconnected mediator | same | $[1-7/32,1+7/32]$ |
| Hold | $[\sqrt3-5/32,\sqrt3+1/16]$ | $[1-9/32,1+9/32]$ |

The integer two separates the two peak bands. It is an instrument discriminator. These are necessary features. Also check every point against the corresponding nominal trace in the declared voltage envelope. In A the two outputs are both divided by $kV_*$ without reversing the second port. In both tests require initial voltages to be covered by the envelopes. A feature match with a waveform failure is a failed prediction. A model with the same two voltage curves remains observationally equivalent.

Before acquisition, independently measure the circuit matrices, component tolerances and losses, clock skew, channel gains and offsets, sensor covariance, reference scale, release error and initial-state errors across the full range. Lock bounds from independent calibration runs. Do not estimate them from the target residual. An interval bound on a normalized voltage must include the contribution of **all** errors. To certify such a bound, put nominal dynamics in energy coordinates, so the nominal propagator has unit norm. If the actual propagator is contractive in the same coordinates, an initial mismatch $e_0$, integrated drive $e_d$, nominal launch norm $R$, generator error $e_G$, elapsed parameter at most $S$, and timestamp uncertainty $\delta_s$ give a state error at most

$$e_0+e_d+R[e_G(S+\delta_s)+\|G\|\delta_s].$$

This follows by variation of constants and the integral of the nominal derivative. Apply the voltage row norm and add readout, scale and quantization errors. For noncontractive uncertainty, supply a separately validated gain bound with the affected perturbation terms enlarged. For the chain, nominal grid errors must also be included. If the calibrated bound is too large, retain the traces as exploratory. A sufficient bound that fails qualification is not evidence against ideal dynamics. The script accepts external certificates as declarations. It cannot establish the truth of a calibration certificate.

## 4. Blinding and intake

Before any held-out acquisition, a separate custodian must freeze the run IDs, randomized order, signed levels, configurations, number of blocks, code hashes, calibration method, uncertainty budget and exclusions. Keep the answer key off the analysis machine until scores are locked. Log raw pre-trigger data, switching history, unaltered waveform archive, calibration evidence, timebase and a pre-intake hash. A qualifying failure stays in the report. Missing, clipped, out-of-order, truncated, duplicate or uncalibrated records never count as passes. Do not discard trials selectively. For each block compare all 20 locked predictions with the unblinded key. Any qualified error fails the block. Missing qualifications prevent confirmation. Successful blocks establish only the declared response scope. A different independent test is required for a spontaneous trigger.

Use score.py with a directory containing block.json and traces. One file per trial has exactly the headings `time_s,v1_V,v2_V` and numeric rows in SI units, with time zero defined by the independent release marker. The example directory produced by bench.py is synthetic. The normalized per-port envelope in block.json is a calibrated worst-case bound, not a standard deviation. A hardware block requires the declared raw archive and calibration record digests, a precommitted answer key digest and a precommitted protocol digest. The software checks file digests and evidence presence. Human review must verify custody, provenance and precommit times. The code neither approves physical promotion nor reports an unreviewed calibration as evidence. See README.md for the two-stage invocation.

## 5. Synthetic checkout design

Use the actual circuit coefficients via Kirchhoff equations independently of the analytic score. Check both polarities and all specified amplitudes. Compare matrix exponentiation with a first-order adaptive solver. Vary positive series resistance so $T_0 R_j/L_j$ is common across inductor branches and equals each of $0,1/200,1/50,1/10,1/5$. Also test opposing 0.1% and 1% deterministic component deviations, envelope-limited sensor perturbations, wrong labels, excess uncertainty, missing or damaged evidence, and a trace whose endpoint is plausible but intermediate values fail. Model-centered sweeps determine sensitivity, never a hardware tolerance claim. Preserve negative results. Use exact arithmetic for the clock proof, and $10^{-9}$ as an implementation agreement threshold only. No synthetic block is empirical.
