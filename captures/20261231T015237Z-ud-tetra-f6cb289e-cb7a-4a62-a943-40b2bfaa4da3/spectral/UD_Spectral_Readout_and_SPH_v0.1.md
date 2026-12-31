# Frequency readout and the cost of endpoint confinement

**Unified Dynamics · Development addendum v0.1 · 30 December 2026**  
**Physical Promotion = 0** · Constructor proofs and replay · External review pending

## Summary

**Spectral readout.** PB5 admits a pair of signed states whose power agrees in each band. Every local current magnitude agrees as well. Yet 40 of 97 signed incidence currents reverse. The correlation sought by the proposed optical experiment depends on what the receiver retains. A phase-sensitive comparison can resolve this example. Optical calibration and any quantum interpretation remain open.

**Nine-cell energy.** Under the specific SPH four-slot action, the minimum with one positive and one negative occupation confined to each specified endpoint window satisfies

$$
-16.068266\ \le E_{\rm hard}\ \le -15.1502864478 .
$$

Opening just seven additional sites to a single charge strictly lowers the optimum. The old hard-window comparison therefore includes a confinement effect. It cannot establish a dynamical breakup barrier by itself.

These results concern different operators. A spectral channel, a distance measured in cells, a physical length and an optical frequency require different definitions. No inference connects the two calculations through a common physical unit.

## 1. Spectral coordinates on the actual carriers

**EXACT conditional on the declared unweighted finite carrier.** Use the unique nonempty simplices, orthonormal in increasing vertex order. Let $\partial$ delete vertex $j$ with sign $(-1)^j$ using zero-based indexing. Use $A=\partial-\partial^T$, $L=-A^2$ and $\dot x=Ax$. Reversing $A$ changes the rotation orientation and leaves $L$ fixed. The opposite sign convention in the Pachner readiness work requires that sign change when comparing phases. For signed current comparisons here, use the algebraic definition $J_{ij}=2\partial_{ij}x_i x_j$ of Paper II §2.1. The sign for an outgoing stock derivative must additionally respect the chosen generator.

The pair is $0123,0124$. PB5 consists of the five tetrahedra with vertex sets $\{i,(i+1)\bmod 5,5,6\}$ for equatorial vertices $i=0,\ldots,4$. The unweighted generators are closed. Neither a time-varying switch nor a dissipative interface is implicit. The simplex counts by degree are $(5,9,7,2)$ and $(7,16,15,5)$ respectively. Direct integer determinants of $zI-L$ give

$$
 \chi_{\rm pair}=z(z-3)^8(z-5)^{14},\qquad
 \chi_{\rm PB5}=z(z-2)^4(z-7)^6(z^2-9z+19)^{16}.
$$

Write $\lambda=\omega^2$ for the eigenvalue of $L$. The compound roots solve $(2\lambda-9)^2=81-4\cdot19=5$. Thus $\lambda_\pm=(9\pm\sqrt5)/2$. The denominator comes from isolating the doubled variable in the completed square. The root labels describe internal rotations. No scale has been inferred.

| Carrier | $\omega$ | Real dimension | Coordinates that can be nonzero on one constituent tetrahedron |
|---|---:|---:|---:|
| Pair | 0 | 1 | 4 |
| Pair | $\sqrt3$ | 8 | 8 |
| Pair | $\sqrt5$ | 14 | 15 |
| PB5 | 0 | 1 | 4 |
| PB5 | $\sqrt2$ | 4 | 4 |
| PB5 | $\sqrt{\lambda_-}$ | 16 | 12 |
| PB5 | $\sqrt{\lambda_+}$ | 16 | 12 |
| PB5 | $\sqrt7$ | 6 | 11 |

For distinct eigenvalues of $L$, define

$$
 P_\lambda=\prod_{\mu\ne\lambda}\frac{L-\mu I}{\lambda-\mu}.
$$

The numerator annihilates the unwanted subspaces. On the desired subspace its eigenvalue is exactly the nonzero denominator. Division fixes the identity action there. The replay checks symmetry, idempotence, pairwise orthogonality, completeness and commutation with $A$. A coordinate is structurally absent precisely when its diagonal projector entry vanishes, since that entry is the squared norm of the projected unit vector. The table records possible nonzero coordinates, not a guarantee that every preparation excites them.

**Interface control.** For the separate additive radial-face model, let $R$ select the edges on triangles $i56$. There are ten equator-to-pole edges and one pole-to-pole edge. The ranks of $R$, $[R;RA]$ and $[R;RA;RA^2]$ are 11, 22 and 22. Thus the maximal invariant subspace in $\ker R$ has dimension $43-22=21$. The protected ranks in table order for PB5 are $1,4,8,8,0$. The two conjugate roots split the rational 16-dimensional compound kernel equally by conjugation. Each tetrahedron has five prohibited edges on this subspace. The $\sqrt7$ control used below requires the closed PB5 carrier. It is absent from this protected subspace. No claim of full norm conservation is made in a damped complement.

## 2. What must a frequency channel carry?

**CANDIDATE_BRIDGE · #LLM_1.** Use the nonnegative frequencies derived from $-A^2$. The imaginary eigenvalues of $A$ label internal rotations. For a transducer with a declared carrier reference $\Omega_{\rm ref}>0$ and external time calibration $\tau_*>0$ seconds per unit of the internal evolution parameter, propose the upper-sideband encoding

$$
 M_{\tau_*,\Omega_{\rm ref}}(\omega)=\Omega_{\rm ref}+\omega/\tau_*
 \quad\text{in radians per second}.
$$

Here $s=t/\tau_*$ converts physical time into internal evolution parameter. Differentiating the phase $\omega s$ explains the divisor. A reference translates the offsets to a positive band. This choice must be tested. A seeded optical reference, an internal clock and an intrinsic frequency of a physical system are separate objects. An action normalization would be an additional requirement for an energy identification. The frequency encoding alone supplies no such identification. No imported numerical time or action constant is used.

A label alone is insufficient. On each positive eigenspace choose orthonormal rotation planes, with oriented pairs $e,f=Ae/\omega$. The normalization follows from $\|Ae\|^2=\omega^2\|e\|^2$. Each plane maps to the complex coordinate $\langle e,x\rangle+i\langle f,x\rangle$. Every pair of real axes needs one complex amplitude. Thus PB5 needs 2, 8, 8 and 3 complex amplitudes in its four positive bands, plus its real static coordinate. The pair needs 4 and 7, plus its static coordinate. These counts are dimensions of an ideal code. They prescribe no hardware ports.

In the ideal map, orthogonality gives
$\|x\|^2=\|P_0x\|^2+\sum_{\lambda>0}\|P_\lambda x\|^2$.
Every term is conserved in the closed flow. A receiver keeping only these powers discards orientation, the distribution inside each degenerate sector and interband phase. Correcting a measured optical loss by rescaling would require its own calibration.

## 3. Test of the actual held-out readout

**EXACT.** Use Paper II v1.1.1 §§5.1–5.3. Relabel the increasing vertices of a constituent tetrahedron locally as $0,1,2,3$. On full nonzero support let $x_i^{\log}=\log |x_i|$, $z_{ij}=\log(|J_{ij}|/2)$. The factor two removes the product-rule factor from differentiating squared support. The tree and held-out signless incidence matrices obey

$$
 H=CS,\qquad z_{\rm held}=Cz_{\rm tree}.
$$

The integer coefficients alternate along the unique tree path, cancelling the interior vertices. The replay uses the primary split by edge identity and verifies the ranks 14 and 10, and the path counts 8 of length 3, 5 of length 5 and 1 of length 7. It checks products exactly by exponentiating this identity. A zero-coordinate channel cannot be inserted into this logarithmic formula. No individual PB5 band has full support on a tetrahedron. A new forest on nonzero support would be a separate protocol.

### Test A · identical isolated-band information, different coherent magnitudes

On the two-cell carrier, put $u=+1$ at vertex 3, $-1$ at vertex 4 and zero elsewhere. Put $v=-2$ at the three common vertices, $+3$ at the two tips and $+1$ on every higher simplex. The vertex weights balance $3(-2)+2(3)=0$. The unit entries are signed test inputs. Direct substitution gives $Lu=3u$, $Lv=5v$ and $\|u\|^2=2,\ \|v\|^2=48$.

Compare $x_+=v+u$ with $x_-=v-u$. Both have squared norm 50. Each isolated band differs at most by a global sign, so even within-band pair products agree. At the same registered event on tetrahedron 0123, the recombined held-out currents on v3–e13 and v3–e23 have magnitudes 8 and 4 for the two states respectively. The training magnitude v3–e03 changes correspondingly. Both states satisfy $H=CS$. Applying that identity separately to band powers cannot recover the coherent prediction.

### Test B · identical recombined magnitudes, different signed currents

For PB5 take $u$ on all simplices containing two equatorial vertices. Assign $+1$ around the oriented equatorial cycle and $-1$ to the wrap pair 04 and its cofaces in sorted orientation. Elsewhere set $u=0$. Let $v$ vanish on the support of $u$. On the remaining simplices assign $-2$ at the five equatorial vertices, $+5$ at the two poles, and $+1$ in higher degrees. The two vertex populations have equal and opposite sums. The other signs and units define a test vector. They are not fitted physical coefficients.

The exact matrix checks are $Lu=2u$, $Lv=7v$, $\|u\|^2=20$, $\|v\|^2=86$. The counts follow from five cycle edges with four pole subsets each, and from $5\cdot 2^2+2\cdot5^2+16$ on the complement. The two full eigenspaces have disjoint coordinate masks. Hence $v+u$ and $v-u$ have squared norm 106, identical coordinate stocks and identical current magnitudes throughout their closed evolution, wherever the log formula is defined. At the initial event all coordinates are nonzero.

| Readout at that event | Comparison |
|---|---|
| PB5 incidence magnitudes | All 97 agree |
| PB5 signed currents | 40 reverse |
| On each tetrahedron | 2 training signs and 6 held-out signs reverse |
| Local v0–e01 on 0156 | $+4$ versus $-4$ |

**NO-GO.** Powers alone cannot determine the signed correlation. Even the complete recombined magnitude vector fails for Test B. The algebraic identity $H=CS$ still holds. It is an identity between measurements, rather than a test for which signed state was prepared.

**Conditional repair.** On two registered planes with nonzero complex amplitudes $z_1,z_2$, measure the two real components of $z_1\overline{z_2}$ at the same event. A common phase cancels. Flipping one band reverses this complex witness. Choose one occupied plane in each tested band with fixed orientation and an independent timing convention. An unregistered beat rotates at the difference frequency. Its known rotation must be removed before comparing events. For a chosen nonzero component in each of several occupied bands, a connected spanning tree of such comparisons fixes their relative phases up to a common phase. It does not determine unmeasured coordinates within degenerate spaces.

### Prospective optical discriminator

**CANDIDATE · UNSCORED.** Keep the published QuiX logical assignments unchanged. This is a separate test requiring a device capable of retaining the required quadratures.

1. Declare the amplitude basis, channel identities, timing markers, leakage matrix and units before collecting targets. Use calibrated frequency offsets and common phase references with uncertainty. Record the actual optical transfer and loss budget.
2. For closed PB5 fit an affine frequency map on the $\sqrt2$ and $\sqrt7$ markers only. The other two markers must satisfy
   $$
   (\Omega_\pm-\Omega_2)(\sqrt7-\sqrt2)
   =(\Omega_7-\Omega_2)(\sqrt{\lambda_\pm}-\sqrt2).
   $$
   Subscripts here name squared-frequency sectors. The denominator of any interpolation is the nonzero spacing of the two calibration markers. Two labels alone cannot validate a fitted slope and offset. Programming the anticipated outputs directly tests the device implementation only.
3. Blind the sign of one occupied band in Test B. Use equal-power controls, a phase-scrambled negative control, and a sign-sensitive reference. Predict the opposite signed response, including the six held-out sign changes on the selected tetrahedron. If normalization or phase reference is missing, leave the result unscored.
4. Before data access, freeze simultaneous calibration intervals and acceptance criteria. Require both withheld frequencies and all registered sign contrasts to agree with their predicted intervals, each signed contrast to exclude zero, and the power-only control to remain within its equal-power tolerance. Use the independently characterized uncertainty budget for these tolerances. No numerical acceptance threshold or device performance is inferred here.

This test could validate an encoding and a readout. Quantum entanglement would need a specified joint state, subsystem decomposition and a measurement that excludes separable explanations. Neither a common waveform nor this signed amplitude comparison establishes that claim. No unambiguous definition of $Q(y)$ was needed or selected. The named $H=CS$ alternative was tested.

## 4. SPH source reconciliation

**Scope.** The M9 graph is the Hasse graph of the nine consecutive tetrahedra $\{i,i+1,i+2,i+3\}$, $0\le i\le8$. The 79 sites are distinct nonempty simplices. The 180 links are adjacent-grade inclusions. A diamond has two paths through an interval of rank difference two. There are 138 diamonds. The hard comparison places one charge of each sign in each of two disjoint 31-site windows, the first and last three tetrahedra and their faces of all grades.

Use the SPH action in [S31, S33, S34], with hopping magnitude one, full graph Green interaction, zero transverse momentum, and Wilson coefficient $1/100$. These are inherited model assumptions. The comparison does not supply their native microscopic derivation. The hard matter dimension is $31^4=923{,}521$. The unrestricted two-species exterior-square space has $\binom{79}{2}^2=9{,}492{,}561$ coordinates. Each binomial counts distinct pairs of like-charge slots, dividing by the two orders of each pair. No pair-center or contact constraint is imposed on that larger space.

| Source or calculation | Hard-sector lower bound | Combined trial used in that source | Trial minus floor |
|---|---:|---:|---:|
| SPH v0.33c §3 | −16.988442 | −14.98661375926525 | +2.00182824073475 |
| SPH v0.34 §§7–8 | −16.850651 | −15.03276427861797 | +1.81788672138203 |
| This work, with the v0.34 trial held fixed | −16.068266 | −15.03276427861797 | +1.03550172138203 |

The trial entries are numerical. The displayed differences use those reported digits, not an exact enclosure of the trial. The quoted $+1.732922$ did not match the documented pairs. Pairing it with the older floor would imply a trial of $-15.255520$ by subtraction. No authenticated trial for that pairing was found. Its reuse is **OPEN / AUTO_FREEZE**. A trial minus a lower bound includes both optimization error and certificate slack. It has no path or barrier interpretation by itself.

### Stronger lower bound · EXACT conditional

The proof in **SPH_Endpoint_Lower_v0.1.md**, included in the replay archive, applies to every link phase and all correlated four-slot states in the hard sector. It uses a pointwise bound on the cross-window electrostatic term, a positive integer witness on one ordered pair, and weighted cycle inequalities. A rank-one estimate and sorting over the number of selected diamonds replace enumeration of every subset. The two windows and four slots give

$$
 E_{\rm hard}\ge 2\left(-\frac{8557733}{10^6}\right)
                 +4\left(\frac{1309}{5000}\right)
             =-\frac{8034133}{500000}.
$$

The pair and slot floors are certificate thresholds verified by inequalities, not constants added to the action. The proof allocation $3/8$ was selected by exploration and is not a prediction. The exact verifier checks 961 pair inequalities, 930 positive pivots and 1,519 bounds covering all cycle counts. Compared with the v0.34 floor the certified improvement is $782385/1000000=156477/200000$, cancelling five. The earlier v0.33c floor improves by $920176/1000000=57511/62500$, cancelling sixteen.

### Explicit feasible upper bound · EXACT conditional

The saved trial in **trial.json** is an integer approximation proposed from the recovered v0.33c two-pocket product. The new verifier uses only those integers and the graph. Their accuracy relative to the optimizer is unnecessary. For each link choose a sign $\epsilon$ and an integer chart coordinate $p$. With the proof grid $D=10^8$ put

$$
 U_{ij}=\epsilon\frac{D^2-p^2+2iDp}{D^2+p^2}.
$$

The sum of the squares of the two numerator components is exactly $(D^2+p^2)^2$. Division therefore normalizes the link without an error budget. Reverse hopping conjugates the link. A phase representative can be projected onto the cycle space by removing a graph gradient and transforming the matter amplitudes by the corresponding vertex phases. This leaves the Rayleigh quotient and diamond products unchanged.

In each window construct the Hermitian integer pair-amplitude matrix $Y$ from its stored upper triangle. The norm divisor is $W=\sum_{ij}|Y_{ij}|^2>0$. Two disjoint windows give an admissible wedge product with no like-charge collision. Hermiticity equates the positive and negative marginals at every site, so the product has zero mean cross interaction. The exact pair energy is

$$
 \frac{\displaystyle
 -4\sum_{i\to j}\operatorname{Re}\!\left(U_{ij}\sum_k\overline{Y_{ik}}Y_{jk}\right)
 +\sum_{i,j}|Y_{ij}|^2 R_{ij}/2}{W},
$$

where each edge is taken once in the stored orientation. The factor of four counts both hopping directions and both charge slots. The half is the source action's electrostatic convention. The verifier also sums both directions and both slots directly. $R_{ij}$ is effective resistance computed by an exact grounded inverse on the full graph. Add both pair energies and all 138 Wilson terms, each once. Outward rounding to the stated proof grid gives

$$
 -15.1502864479<E_{\rm witness}<-15.1502864478.
$$

This yields the stated upper bound on $E_{\rm hard}$. The stronger reported numerical trial $-15.152170339900758$ in [S34] retains its numerical status. This fresh rational witness does not replace it. The numerical v0.34 combined trial remains above even the new feasible hard trial.

## 5. Why a positive variational difference can occur without a bound composite

**Theorem · EXACT conditional.** Let $E_{\rm open7}$ permit only the left positive charge to occupy seven extra sites. Keep all other windows, the action and the allowed phase set fixed. Then

$$
 E_{\rm full}\le E_{\rm open7}
 \le E_{\rm hard}-\frac{1}{36155203613808177890}.
$$

The small rational constant is a conservative guarantee of strict inequality. It does not estimate an observed separation work or the size of a binding energy.

**Proof.** At fixed phases omit the common scalar Wilson storage temporarily. Let $H$ denote the Hamiltonian on the enlarged domain and $P$ the projection onto the original hard sector. Let $\psi$ be a unit lowest eigenvector of the compression with eigenvalue $e$, and let $\delta=\|(I-P)H\psi\|$. Collect amplitudes with the left positive charge fixed at site $i$ into a vector $f_i$ over the three spectator slots. The squared slice norms sum to one.

The interface face 345 has $2^3-1=7$ nonempty subsimplices $i$. The enlarged domain adds the seven sites $i\cup\{6\}$. Each is outside both original windows and has $i$ as its unique left-window neighbor. A hop into this extra site from the hard state has exactly one possible hard predecessor for each spectator assignment. Like-charge antisymmetry may contribute a sign but preserves the norm. A right positive charge hopping into an extra site would leave its partner in the old left window, outside this enlarged configuration. Thus $\|f_i\|\le\delta$ for each of the seven initial slices.

In a row of the compressed eigen-equation with only one still unbounded neighbor $j$, isolate its hopping term. Since the coefficient has modulus one, its slice norm is bounded by the sum of the norms of all other terms. A site has at most six neighbors in either original window. Three spectator hoppings therefore cost at most 18 in operator norm. The full graph resistance of a unit dipole is bounded by the length of a shortest allowed path. The gradient electrical flow minimizes squared norm since it is orthogonal to every divergence-free change. For two dipoles the squared-norm sum inequality and the electrostatic half give a bound by the sum of path lengths. Each original window has diameter six, so the potential is at most 12. Finally $-24\le e\le0$ by four hopping bounds and a neutral coincident-pair basis trial. The diagonal block after subtracting $e$ has norm at most $18+12+24=54$.

Set $c_i=1$ on the seed face. Whenever all neighbors of a bounded row $i$ except $j$ are bounded, use

$$
 c_j=54c_i+\sum_{k\sim i,\,k\ne j}c_k,\qquad \|f_j\|\le c_j\delta .
$$

Choose the smallest available bound at each parallel round. Direct incidence enumeration in **compare.py** gives the cumulative counts $7,11,15,19,23,30,31$. The entire forcing order is in **compare.json**. Thus

$$
 1\le K\delta^2,\qquad K=\sum_i c_i^2=592708255964068490.
$$

The enlarged left graph has maximum degree six and diameter seven. The enlarged operator has upper edge at most $24+7+6=37$. Its difference from $e$ is therefore at most $37+24=61$. With $\lambda_{\min}$ its lowest eigenvalue, the spectral inequality $(H-\lambda_{\min}I)(37I-H)\succeq0$ gives
$\delta^2\le(37-e)(e-\lambda_{\min})$. Combining the estimates forces $e-\lambda_{\min}\ge 1/(61K)$. This explains both integers and the division in the theorem. Reinsert the same Wilson scalar and take infima over the same phase set. Uniformity of the estimate preserves the difference.

**Interpretation.** Even this very small relaxation strictly lowers the minimum. At a hard minimum the normalized direction proportional to $\psi-t(I-P)H\psi$ has initial energy derivative $-2\delta^2<0$. The factor two comes from the two conjugate terms in a real Rayleigh quotient. This proves an initial descent on releasing the walls. It does not construct a dissociation path from a localized two-pair configuration, impose a specific final separation, or show that a competing state stays bound as the windows recede.

## 6. Claim ledger and decision

| ID | Status | Consequence |
|---|---|---|
| LLM1-S | EXACT | The closed pair and PB5 spectra are distinct. The additive protected subspace excludes the PB5 $\sqrt7$ branch. |
| LLM1-H | NO-GO | The primary magnitude identity cannot generally identify relative signs. Tests A and B distinguish loss of coherence from failure of magnitude synthesis. |
| LLM1-M | CANDIDATE | A calibrated frequency map and registered comparison are testable. They remain separate from the frozen spatial protocol. |
| LLM1-E | OPEN | A mechanism for photonic transduction, physical time, a quantum state and an entanglement test remain unsupplied. |
| M9-L | EXACT conditional | New lower and upper witnesses bracket only the specified hard sector under the inherited action. |
| M9-R | EXACT conditional | Releasing seven sites gives strict variational descent even when only one charge can move beyond its assigned window. |
| M9-B | OPEN | A composite binding threshold needs an independently defined far-pair sector and control of confinement error. A barrier additionally needs a path class. |

**Recommended next comparison.** Freeze a joint-distance observable and hard separation cutoffs before optimization. Allow complete states within each cutoff sector. Enlarge the carrier and endpoints with matched controls for the energy gain from easing confinement of each isolated pair. Require a separation-dependent difference that survives that comparison. Compare signed spectral data separately using the two blinded states in §3. No device run, external peer review or registry amendment was performed in this study.

## 7. Sources and replay

Versions and section numbers below fix scope. Website material came from UD site version 189. SPH source documents were read at the pinned UD-Physics PR #493 commit. The new calculations in this note are development results.

- [UD-INT-001 v1.0](https://github.com/ud-tetra/UD/blob/f1d8bbe2383976518e3f091ea9db9351fa23c1bb/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md), §§1–4. The fractions in the solver and proof controls do not confer native status on any action coefficient.
- UD Coefficient Provenance Ledger v0.39, Q165–166 and Q169–176, project file. The identity metric and fixed glued spectra are the starting assumptions. The project copy of carrier_definition.md is a placeholder. It supplies no photon identification.
- [PB5 construction and operator](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/candidates/b-complex-coordinate-damping-audit/verify.py), carrier and ring. UD PB5 Interface Protection v0.1, “Carrier and comparison” and “Exact lossless dynamics,” lines 5–26. UD PB5 Paired Witness Operator v0.1, “Discrete operator and receipt verification,” lines 5–16. Applying the registered comparison to chosen spectral planes here is a proposed use.
- [Projective Reconstruction, Paper II v1.1.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/papers/UD_PAPER_II_REVIEW_DRAFT_v1.1.1.md), §§2.1, 5.1–5.3 and 6. [Primary split recovery v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/source/UD_QUIX_PRIMARY_SPLIT_RECOVERY_REPORT_v0.1.md), “Ruling” and “Binding.” [Vendor handoff v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/source/VENDOR_LAB_HANDOFF_INSTRUCTIONS.md), “Frozen identifiers.” Roles 1–15 science, 16 reference, 17 root auxiliary, 18–20 calibration/guard. No frequency allocation was inferred from these roles.
- [SPH v0.23 §4](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_TWO_SHEET_IDENTITY_v0.23.md) and [SPH v0.24 §§3–4](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_JOINT_OCCUPATION_v0.24.md) define combinatorial readouts with limits on physical interpretation. This supports retiring the shortcut metaphor. The older videos and the precise manuscript v2.7 quotation were not independently authenticated here.
- S31 · [SPH v0.31 §1](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_MATCHED_PERIODIC_v0.31.md) specifies M9, the two disjoint hard windows and full graph resistance. S33 · [SPH v0.33c §3](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TYPE_MATCHED_v0.33c.md) supplies the previous bound and trial comparison.
- S34 · [SPH v0.34 §§7–8](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md) and [compact results, composite](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/results_v034_compact.json) give the updated SPH comparison. Its torus Hessian certificate is a different problem. The source input hashes for the recovered v0.33c implementation are in the lower-bound proof and in sources.json.

Use Python 3.10 or newer with SymPy (tested with 1.14.0). Run **python3 -B replay.py** inside the extracted archive. The included scripts need no external network access, solver, calibration files or previous archives. The replay compares exact output records for both spectral cases, the all-phase lower witness, the feasible upper witness and the seven-site comparison. This is a constructor replay. Independent review remains open.


**Public copy, 30 December 2026.** Personal file links were removed. The record of release is in the enclosing capture. Proofs and computation are unchanged.
