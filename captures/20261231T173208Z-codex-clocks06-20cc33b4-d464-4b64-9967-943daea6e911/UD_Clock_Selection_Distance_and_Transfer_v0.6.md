# What can two observers learn from each other's ticks?

**Unified Dynamics · Clock selection, relational distance and transfer · v0.6 · 31 December 2026**  
Development addendum to Observer Clocks v0.5 [O]. Physical Promotion = 0. Constructor checks only. Independent review open.

## 1. Decisions

Imagine two people listening to the same group of oscillators, each with access to a different microphone. They can count every reversal, isolate a common oscillation or compare which events tend to occur together. Each choice answers a different question. A computer processing either lead faces the same distinction.

| Question | Decision | Scope |
|---|---|---|
| Can the network choose a shared clock? | **EXACT, conditional.** One linear pure mode gives every cell positive weight. It also minimizes expected reversals under uniform starting directions. | Connected, coherently oriented, with boundary. Its excitation, use and tick rule require separate justification. |
| Does greater distance make a cell tick more slowly? | **NO-GO for a universal distance-only law.** For uniform starting directions every cell has the same mean rate. | Distance and path count govern the short-lag dependence between two clocks. Access to a larger set changes the best attainable mean under a specified objective. |
| Does an apparent arrival prove energy crossed? | **NO-GO at balance.** Even driven voltage observations permit independent tanks. **EXACT, conditional** transfer under an internal change. | CANDIDATE bench test. Applied to a deliberately altered circuit with an empty receiver. |
| What was measured? | **NUMERICAL.** Circuit simulation and finite mathematical verification. | No acquired physical data, brain dynamics, universal time unit, spacetime dilation or physical UD identification. |

The references [P], [L], [T] and [O] are defined in §7. We retain the v0.5 conventions. A tick below means a transverse zero of a specified real signal in either direction on an interval open on the left and closed on the right. A silent signal supplies no oscillation. The separate discrete cell-commit count in [O §4] remains a different observable.

## 2. Which clock can the structure single out?

### 2.1 Domain

Take a finite, nonempty, pure tetrahedral simplicial complex, each triangle incident to at most two tetrahedra. Use one slot per nonempty simplex, real orthonormal coordinates, oriented boundary matrices with alternating deletion signs starting at +1 and zero vertex boundary. Assume a connected shared-triangle graph and at least one boundary triangle. Choose coherent top orientations so interior face contributions oppose. The remaining global orientation reversal preserves crossings. Cell proximity here counts **shared triangular faces**. Sharing an edge or a vertex alone supplies no step. There are no edge lengths, physical volumes or requirements of metric regularity.

From [P §§4–5, L Q169–172] use the fixed, closed, unforced unit-weight evolution on the sum of grades 0 through 3. With B the lowering boundary, D its face-by-cell block, t the n top coordinates and s a dimensionless parameter,

$$
x'=Gx,\quad G=B^\top-B,\qquad x(0)=x_0,\qquad S=x^\top x.
$$

There is no imposed flux at the exterior. All boundary faces remain coordinates. Skew symmetry preserves S. The two deletion orders cancel, so $B^2=0$. With A the undirected face adjacency,

$$
 t''=-Mt,\quad M=D^\top D=4I-A,\quad
 u^\top Mu=\sum_{i\sim j}(u_i-u_j)^2+\sum_i(4-\deg i)u_i^2 .
$$

Each adjacent pair occurs once. Four counts the triangular faces per tetrahedron. A shared face contributes the square of one signed difference. Each exterior face contributes one square. Zero cost forces equality along all paths and then zero at the boundary, so M is positive definite. This quadratic cost is a specified operator form. It gives no physical energy scale. Q177–179 account for total cell support using fractional ownership of other grades. Here we read the signed top coordinate, whose square is the Q171 core stock.

### 2.2 A conditional selector and a precise obstruction

**EXACT.** Among fixed real rows $y=u^\top t$, require $u\ge0$, $\|u\|=1$ in coherent orientation, and a single frequency for every input, meaning $y''=-\lambda y$ for all $x_0$. There is exactly one such row v. Every entry is positive. It is the ground eigenvector of M, with eigenvalue $\lambda_*>0$.

**Proof.** Arbitrary initial top states force $Mu=\lambda u$, and the converse follows by substitution. Minimize the quadratic form on the unit sphere. Replacing a minimizer by its entrywise absolute value cannot increase cost. A nonnegative minimizer solves the eigen-equation. At a zero component all its neighbors must vanish, contradicting connectedness and unit norm. Thus every minimizer has no zeros. A sign change across an edge would strictly reduce cost under absolute values. Two independent minimizers would have a nonzero linear combination vanishing at a chosen site, an impossibility. Eigenvectors at other eigenvalues are orthogonal to the positive minimizer and therefore change sign. This proves existence and uniqueness. The same argument applies to a connected principal submatrix, counting cut faces as exterior in the quadratic form.

The intrinsic frequency is $\omega_*=\sqrt{\lambda_*}$. Write $y_*=v^\top t$. Its zeros recur at spacing $\pi/\omega_*$ whenever $y_*(0)^2+y_*'(0)^2/\lambda_*>0$. One oscillation has two reversals. If the graph is known, an ideal continuous local history suffices to isolate the mode. For the set of **distinct** eigenvalues use

$$
 \mathcal P_*=\prod_{\mu\ne\lambda_*}
 \frac{\partial_s^2+\mu}{\mu-\lambda_*},
 \qquad \mathcal P_* t_i=v_i\,y_* .
$$

On any eigencomponent the factors either cancel to one or one numerator vanishes. Simplicity and positivity give the same phase at every cell. This is an exact noiseless identity. Using many derivatives on finite noisy records needs a separate stability and resolution check. A finite window of sampled voltages alone is a different information set.

**NO-GO under the given autonomy.** For every spectral projector $P_\lambda$ the quantity
$\|P_\lambda t'\|^2+\lambda\|P_\lambda t\|^2$ is constant by differentiation. The closed flow cannot grow an absent mode or drain competitors into it. On a face-sharing pair, initial $(1,-1)$ in coherent orientation, all lower coordinates zero, gives a pure $\sqrt5$ signal with a silent positive $\sqrt3$ mode. Both polarities remain valid. Even a single excited oscillator admits zero, peak and directed-return detectors with different first events or counts. Thus an in-phase selection criterion singles out a component. The stated dynamics do not enforce that criterion or a unique detector. The claim excludes neither a new interaction nor a source-derived observation rule.

On the three-cell side of [T §3] the coherent graph is a triangle. The common top vector gives $\lambda_*=4-2=2$. The two-cell side has $\lambda_*=4-1=3$. Direct incidence multiplication in packet_check.py confirms these signed eigenvectors. The number 5 in the transient four-grade coupling in §5 belongs to a different operator. On a closed oriented complex with no exterior faces the positive vector is constant and has eigenvalue zero. Its top projection is static because $Dv=0$ forces $v^\top t'=0$. On disconnected components simplicity can fail. Signed frustration or more than two cells per face invalidates the displayed cost argument.

## 3. What changing the observer's access does

### 3.1 An explicit starting distribution

**CANDIDATE premise.** Choose a uniform direction of $x_0$ in the full chain space at fixed nonzero norm. For sign questions one may equivalently use independent standard normal components, since dividing by their common positive norm leaves all signs unchanged. This distribution is invariant under the orthogonal evolution. The equations admit many other invariant distributions. Nothing here asserts that a physical source samples this one, or that one long trajectory explores it.

**EXACT under that premise.** A nonzero linear readout $y=u^\top t$ has expected count on an interval of length H equal to $H\nu(u)$, with

$$
 \boxed{\nu(u)=\frac1\pi\sqrt{\frac{u^\top Mu}{u^\top u}} .}
$$

**Proof.** Normalize the row and embed it on the top grade. Its transported rows at separation h are unit vectors with inner product
$r_u(h)=u^\top\cos(h\sqrt M)u/(u^\top u)$ by the top equation. A uniform direction makes opposite signs with probability $\arccos(r_u(h))/\pi$ by the two angular wedges in their plane. The expansion at 0 is $r_u(h)=1-h^2u^\top Mu/(2u^\top u)+O(h^4)$. Divide by h after applying the angle formula and let h decrease to zero.

For the expectation step, dyadic sign changes increase under subdivision almost surely. Exact grid hits have probability zero. Analytic signals have finitely many zeros on any compact interval unless identically zero, a null set here. Multiple zeros also have probability zero. On the fixed sphere there is a deterministic curvature bound on the second derivative. A tangency forces a grid value within a constant times the mesh squared of zero. The one-coordinate density is bounded near zero and there are only order inverse-mesh grid points. The union bound tends to zero. Thus monotone convergence gives the stated count, without an assumption of independent ticks.

Every individual cell has $M_{ii}=4$, hence $\nu_i=2/\pi$ in reversals per unit s. This is the same marginal mean even at the ends of the chain. A ratio of expected counts is distinct from the expectation of a ratio. In particular it does not fix relative rates on a chosen trajectory.

### 3.2 The least rapid readout on an accessible region

Let J be any connected set of cells whose instantaneous amplitudes can be combined. The slowest expected reversal rate over nonzero linear rows supported on J is

$$
 \nu_{\min}(J)=\sqrt{\lambda_{\min}(M_{JJ})}/\pi .
$$

The Rayleigh quotient above proves it, with a unique positive normalized minimizer on J. For every strictly larger connected set, zero extension is a feasible competitor. Equality would make that extension a minimizer with a zero on the larger set, contrary to positivity. **The optimum strictly decreases with each genuine expansion of the accessible region.** Once all cells are accessible this second operational criterion selects exactly v of §2.2. A minimizing row on a proper subset usually contains several frequencies of the full system. Its minimum refers to a mean count. The system continues to evolve on the full graph.

On a chain, J of length m gives a tridiagonal matrix with diagonal 4 and off-diagonal −1. Setting ghost entries 0 at indices 0 and m+1 yields the positive sine vector $\sin(j\pi/(m+1))$, $1\le j\le m$. The addition formula then gives

$$
 \nu_{\min}(m)=\sqrt{4-2\cos(\pi/(m+1))}/\pi .
$$

| Accessible cells | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---:|---:|---:|---:|---:|---:|
| Minimum mean per unit s, rounded | 0.63662 | 0.55133 | 0.49127 | 0.46353 | 0.45397 | 0.45118 |

The limit is $\sqrt2/\pi$. A distant cell can improve this optimum by enlarging what is readable. Moving a reader while keeping a single-cell rule and the stated ensemble leaves the mean unchanged.

### 3.3 Counterexample at the same distance

On the four-cell path a pure positive-mode preparation gives equal rates at adjacent readers 1 and 2. For the very same pair [O §3] obtains a different ratio from $t(0)=(3,3,1,-1)$, all lower coordinates zero. The new check reconstructs the 39-slot generator and projector. For completeness put $p=(1+\sqrt5)/2$. The four squared frequencies are $4-p,5-p,3+p,4+p$. Up to a common positive factor the cosine amplitudes at the two ports are $(P,pP,pR,-R)$ and $(pP,P,-R,pR)$, with $P=2+4p,\ R=2p-4$.

A main cosine of amplitude a > 0 and frequency ω has one zero per half-cycle if the sum of $|b/a|\max(1,\nu/\omega)$ over all other cosine terms of amplitude b and frequency ν is less than one. The norm of the residual value and scaled derivative pair, divided by a, is then below one. Signs at consecutive extrema alternate and every intervening zero has the main term's crossing direction. This gives existence and uniqueness. Enclosing p between 161/100 and 13/8 gives upper bounds 265/322 and 160/161 on the two sums for modes 2 and 1 respectively, as checked in clock_check.py. Hence the rate ratio is $\sqrt{(5-p)/(4-p)}=\sqrt{(29+\sqrt5)/22}$. Both this and the unit ratio occur at distance one. Even the full graph alone cannot determine the rate ratio without a rule and a preparation.

## 4. Distance appears in the relation between ticks

**EXACT under §3.1.** Take distinct cells i and j. Put $d=d(i,j)$ for the minimum number of shared-triangle steps and m for the number of shortest routes. At a lag h the unit-variance Gaussian representation gives

$$
 r(h)=\operatorname{Cov}(t_i(0),t_j(h))=[\cos(h\sqrt M)]_{ji}
 =m\,\frac{h^{2d}}{(2d)!}+O(h^{2d+2}).
$$

Indeed the even derivative of order $2k$ at zero is $[(A-4I)^k]_{ji}$. A diagonal stay cannot shorten a route. For $k<d$ every term vanishes and at k = d each shortest walk contributes exactly one. Thus an ideal sign-pair probability already sees distance, since the probability of equal signs is $1/2+\arcsin(r(h))/\pi$. This statement concerns correlation at a lag. The analytic response supplies no finite waiting interval or physical speed.

### 4.1 Count reversals, ignoring their direction

Write $F_i(s,\epsilon)$ for opposite signs at s and $s+\epsilon$. Define the pair intensity and its dimensionless comparison with independent records,

$$
 J_{ij}(h)=\lim_{\epsilon\downarrow0}
 \frac{\Pr(F_i(0,\epsilon),F_j(h,\epsilon))}{\epsilon^2},
 \qquad R_{ij}(h)=J_{ij}(h)/(2/\pi)^2 .
$$

This joint statistic is a short-bin limit, not the probability of simultaneous exact zeros. Equivalently, given a reversal in the first small bin, the limiting rate in the second is $(2/\pi)R_{ij}(h)$. For h sufficiently near zero, set

$$
 b=4-\frac{(r')^2}{1-r^2},\qquad
 \rho=\frac{-r''-r(r')^2/(1-r^2)}{b},\qquad
 F(z)=\sqrt{1-z^2}+z\arcsin z .
$$

Then

$$
 \boxed{R_{ij}(h)=\frac{b}{4\sqrt{1-r^2}}F(\rho)} .
$$

**Proof.** Write X and Y for the two starting values and U,V for the forward difference quotients. For fixed U,V, the two starting values must lie between 0 and $-\epsilon U$, and 0 and $-\epsilon V$ respectively. At h = 0 and in the derivative limit the covariance is block diagonal. The values have identity covariance, the slopes have diagonal 4 and off-diagonal $-A_{ij}$. The least eigenvalue is positive. This persists locally by continuity, so the Gaussian densities are bounded by a constant times a common decreasing Gaussian in U,V. Scaling the two integration intervals to unit length yields an integrable bound proportional to $|UV|$ times this Gaussian. Dominated convergence gives the density of the starting pair at zero times the absolute slope product averaged conditional on those two zeros.

The starting covariance has diagonal 1 and off-diagonal r, with density $1/(2\pi\sqrt{1-r^2})$ at zero. The slope-to-value covariance has rows $(0,-r')$ and $(r',0)$ by stationarity. The slope covariance has diagonal 4 and off-diagonal $-r''$. Subtracting the linear regression on the values gives the conditional covariance with diagonal b and off-diagonal $b\rho$. For independent standard normals written in polar coordinates, a correlated pair of variance b is $\sqrt b$ times radial length times $(\cos t,\cos(t-\gamma))$, where $\cos\gamma=\rho$. Mean squared radius is two. Splitting the angular integral at the zeros of the cosines gives
$\int_0^{2\pi}|\cos t\cos(t-\gamma)|dt=2[\sin\gamma+(\pi/2-\gamma)\cos\gamma]$.
Thus the conditional absolute product is $2bF(\rho)/\pi$. Multiplication and normalization prove the formula. The proof uses a crossing-density argument and supplies its local nonsingularity and limit directly.

### 4.2 Consequences and limitations

For adjacent cells $r''(0)=1$, so $\rho(0)=-1/4$ and

$$
 R_{ij}(0)=\frac{\sqrt{15}+\arcsin(1/4)}4 \simeq 1.0314159003 .
$$

The multiplier comes from correlated slopes. It is an increase of about 3.14 percent **relative to the independent-bin baseline**, with the same individual mean rate. It is neither a new native constant nor a claim of 3.14 percentage points of exact simultaneity.

For d at least two, $F(z)=1+z^2/2+O(z^4)$ and the first nonzero correction is

$$
 \boxed{R_{ij}(h)=1+
 \frac{m^2 h^{4d-4}}{32[(2d-2)!]^2}+O(h^{4d-2}) .}
$$

Here $r''$ starts at $m h^{2d-2}/(2d-2)!$. Its square enters with $1/(2\cdot4^2)$, giving 1/32, while $b-4=O(h^{4d-2})$. Thus d = 2 with one route gives $h^4/128$, and d = 2 with two routes gives $4h^4/128=h^4/32$. At d = 3 with one route the first excess is $h^8/18432$. Geometries at the same distance can be distinguished by joint counts in principle. At finite resolution this becomes difficult very quickly.

**Signed alternative.** Let $D_i=[\operatorname{sgn}t_i(s+\epsilon)-\operatorname{sgn}t_i(s)]/2$ in the appropriate bin. Its values distinguish upward and downward flips. The two-sign expectation is $2\arcsin r/\pi$. Taking the centered finite difference in the lag gives

$$
 \lim_{\epsilon\to0}\frac{\mathbb E[D_iD_j]}{\epsilon^2}
 =-\frac{1}{2\pi}\frac{d^2}{dh^2}\arcsin r(h)
 =-\frac{m h^{2d-2}}{2\pi(2d-2)!}+O(h^{2d}).
$$

Keeping direction lowers the onset power. A polarity reversal of only one sensor changes this sign. A calibrated common orientation is necessary. This quantity can be large relative to the unsigned excess even when no individual rate changes. It offers a candidate observable for a finite-data test. The formulas assume known orientation, full-state isotropy, no measurement noise and the specified sign convention. They establish no general monotonicity at later lags and no inference of energy delivered.

## 5. A causal contrast with an initially empty receiver

### 5.1 What the balanced system hides

Use the transient 10-face, 5-cell, 1-mediator sector of [T §§3–7, O §5]. This sector includes a grade 4 coordinate. It differs from the fixed grade 0–3 system of §2. Order the facets of 01234 lexicographically. To avoid interchanging the endpoint labels of [T] and [O], denote the three-cell chain by U and the two-cell chain by V,

$$
 U=(0,0,-1,1,-1)^\top,\quad V=(1,-1,0,0,0)^\top,\quad
 w=U-V,\quad Y=DU=DV .
$$

D here has ten rows and five columns. Thus $w=-\partial[01234]$, $Dw=0$, $D^\top D=5I-ww^\top$, $D^\top Y=2U+3V$. These follow by deletion signs or direct multiplication. The squared lengths of U,V,Y are 3,2,6. Write Z for the face state, t for the top state and c for the mediator. With **externally set** positive gains α and β define

$$
 Z'=-\alpha Dt,\qquad t'=\alpha D^\top Z-\beta w c,\qquad c'=\beta w^\top t .
$$

This skew family preserves the Euclidean norm squared. Only $\alpha=\beta=1$ is the balanced generator of [O]. All changed gains are interventions. Here $t''=-5\alpha^2t+(\alpha^2-\beta^2)ww^\top t$. In the invariant subspace $t=pU-qV,\ Z=-jY/(6\alpha),\ c=m/\beta$ the equations are

$$
 3p'=-j-3m,\quad 2q'=j-2m,\quad
 j'=6\alpha^2(p-q),\quad m'=\beta^2(3p+2q).
$$

The symbol m in §5 denotes a branch current, unrelated to the route count in §4. At balance the identification with [O] is $(p,q,j,m)=(a,-b,-6f,\mu)$ after dividing out the signed level. Stored support on this subspace is

$$
 S=3p^2+2q^2+\frac{j^2}{6\alpha^2}+\frac{m^2}{\beta^2}.
$$

**Stronger terminal NO-GO.** At unit gains put $i_A=j+3m$ and $i_B=-j+2m$, both flowing out of their capacitors. Their two-by-two change of variables has determinant $2+3=5$. Even with arbitrary injected currents $u_A,u_B$ at the two capacitors the equations become

$$
 3p'=u_A-i_A,\quad i_A'=15p,\qquad
 2q'=u_B-i_B,\quad i_B'=10q .
$$

The current energy terms equal $i_A^2/15+i_B^2/10$. This is the two-independent-tank model, including the driven input columns. Matched initial states and identical prescribed port currents produce identical terminal histories. Any identical well-posed feedback load observing only those ports also sees the same histories. Terminal forcing alone cannot identify hidden paths here. Changing an independently instrumented branch is a different operation. In particular the test below induces transfer by breaking cancellation. It cannot prove that the original balanced model was already transferring a donor-only signal.

### 5.2 A structural ceiling and a way to reach it

Use $p(0)=P,q(0)=Q,j(0)=m(0)=0$. Prepare one capacitor and leave the other empty, choosing $(P,Q)=(1,0)$ or $(0,1)$ after normalization by a nonzero signed voltage. This differs from the matched packet with a nonzero face field in [O]. There is no launch or topology-change claim. With $\theta=\sqrt5s$, subtract the voltage equations and also take their 3 to 2 weighted sum. They decouple into

$$
 d=p-q=(P-Q)\cos(\alpha\theta),\qquad
 h=3p+2q=(3P+2Q)\cos(\beta\theta).
$$

Thus $p=(2d+h)/5,\ q=(h-3d)/5$. Also $j=6\alpha(P-Q)\sin(\alpha\theta)/\sqrt5$ and $m=\beta(3P+2Q)\sin(\beta\theta)/\sqrt5$. The denominator five comes from inverting the two full-rank coordinates. Let $c_d,c_m$ be the two cosines. For A launch the receiver voltage q is $3(c_m-c_d)/5$. For B launch p is $2(c_m-c_d)/5$. The receiver's capacitor energy divided by the initial donor energy is, in either direction,

$$
 \boxed{\eta=\frac6{25}(c_m-c_d)^2\ \le\ \frac{24}{25}} .
$$

For A launch the raw factor is $(2\cdot 3^2)/(3\cdot 5^2)=18/75=6/25$. For B it is $(3\cdot 2^2)/(2\cdot 5^2)=12/50=6/25$. Weight ratios come from the capacitor energies. The largest squared cosine difference is four. Equality requires opposite extrema, hence zero inductor currents and exactly 1/25 of the initial energy left on the donor. It occurs at a finite cut exactly when the positive frequency ratio is rational with reduced integers of opposite parity. Indeed, both phases must be integer multiples of π, one even and one odd. Conversely reduced integers of opposite parity realize that pair of phases at their common half-period unit. This is a timing criterion, with no requirement of discrete energy quanta.

Use the least such positive integer pair, 2 and 1. Keep one branch at its source frequency and halve the other. This **designed** half factor is a test setting, not a native step. In the circuit, quadruple its existing inductance before preparation. At the preselected cut $\theta=2\pi$ the following values are exact.

| Setting | $(\alpha,\beta)$ | $(p,q)$ from A | $(p,q)$ from B | Receiver share |
|---|---|---|---|---:|
| Balanced | $(1,1)$ | $(1,0)$ | $(0,1)$ | 0 |
| Slow sum | $(1,1/2)$ | $(-1,-6)/5$ | $(-4,1)/5$ | 24/25 |
| Slow difference | $(1/2,1)$ | $(1,6)/5$ | $(4,-1)/5$ | 24/25 |
| Slow both | $(1/2,1/2)$ | $(-1,0)$ | $(0,-1)$ | 0 |

A receiver voltage exceeding the initial donor voltage is consistent with the smaller capacitance at B. Both signs reverse if the physical launch sign reverses. A passive separate tank with zero initial energy, no external work and no coupling stays quiet for any local detuning. Hidden initial energy, a common input, a shared return or a mixer breaks this null. Even this family can be represented in independent d,h coordinates with port mixing. The statement concerns energy between physical capacitor stores across a specified cut. It cannot establish a unique microscopic implementation.

### 5.3 Signed work and units

Use [E] and the passive two-transformer realization in BENCH.md §1. Let $s=t_{\rm lab}/\sqrt{LC}$, voltages be $kV_*(p,q)$, currents $kV_*\sqrt{C/L}(j,m)$, $k=\pm1$. In the ideal circuit stored energy is $CV_*^2S/2$ joules. In particular physical energy equals a declared circuit scale times the dimensionless quadratic form in this apparatus. No UD scale was inferred.

For A launch the work into B in units $CV_*^2$ is $\int q(j-2m)\,ds$. The B launch dual is $\int p(-j-3m)\,ds$. These follow from differentiating $2q^2/2$ and $3p^2/2$ respectively. In units of the initial donor energy the first branch contributes, for both launch sides,

$$
 W_d=\frac{12\alpha}{25}\int_0^{2\pi}
  [\cos(\beta\theta)-\cos(\alpha\theta)]\sin(\alpha\theta)\,d\theta .
$$

For the two single-path changes the same-frequency integral vanishes and the mixed integral is $2\alpha/(\alpha^2-\beta^2)$ by the sum and difference sines. Thus

$$
 W_d=\frac{24\alpha^2}{25(\alpha^2-\beta^2)},\qquad
 W_m=-\frac{24\beta^2}{25(\alpha^2-\beta^2)} .
$$

For the slow sum these are $96/75=32/25$ and $-24/75=-8/25$. They exchange on slowing the difference. The positive path supplies more than one initial donor energy in accumulated work because the other path returns some. The net is 24/25. For the two equal settings both works vanish for a donor-only launch by zero receiver voltage. Test these opposing current contributions as well as the terminal sign. A voltage-only match cannot certify energy origin.

## 6. Verification and adverse cases

**EXACT finite checks.** clock_check.py constructs all $2^{15}-1=32\,767$ nonempty subsets of the 15 possible tetrahedra on six available labels. Unused labels are allowed. This counts labeled subsets, without reducing isomorphic copies or testing geometric embeddability. Rejections in order are 26,979 overfull faces, 615 disconnected graphs, 612 orientation conflicts and 31 closed cases. The 4,530 admitted carriers contain 52,650 unordered pairs. A further 26 paths of 7–32 cells and 28 rings of 5–32 cells add 5,421 and 5,446 pairs. These are separate panels. Over **63,517 pair cases** breadth-first path counts agree with the first nonzero signed integer power from the reoriented incidence Gram matrix. This finite check covers the Taylor coefficient in §4. It does not substitute for the analytic probability argument.

**NUMERICAL.** On 14,954 connected balls around 1,052 centers in paths and rings, every actual expansion strictly lowered the least eigenvalue. Path eigenvalues agreed with the formula within $4\times10^{-15}$ in the recorded run. A first-order flow calculation gives covariance and its first two derivatives within $9\times10^{-15}$ of the spectral expressions on the recorded sample. joint.py checks four pairs at two lags. It integrates the joint Gaussian density directly over the two finite sign-change regions. At bin width 1/512, all eight intensities differ from the local limit by less than $2\times10^{-7}$. Independently evaluating the short-lag excess with 80 decimal digits at h = 1/1000 gives ratios to the leading term between 0.999997 and 1.000001 on the three nonadjacent examples. Numerical digits are convergence diagnostics. These tiny effects require a separate power calculation before use on data.

**EXACT circuit checks.** packet_check.py reconstructs D from deletion order. It verifies the four-state invariant embedding and energy metric in the 16-state skew generator, the driven independent-tank transformation, the closed solution and the two signed integrals in eight gain and donor cases. The 1/2 frequency setting, gains, signs, time cut and physical scales are experimental choices. Changing a branch under zero initial current precedes the run.

**NUMERICAL circuit checks.** ngspice 44.2 simulated four configurations, two directions and two polarities on each of two circuit families. All 32 nominal fine-grid records passed the rules of BENCH.md. In the isolated-tank controls two settings per record remain indistinguishable, as required for the quiet branch. Both step ceilings passed the engineering checks on the nominal records. Maximum normalized pointwise errors fell from about 0.000520 at T/512 to 0.0000331 at T/2048. The stricter 0.0001 solver criterion applies only at the finer ceiling. Seven deliberately bad inputs were rejected. No independent hardware or blinded scientific run took place.

| Two-path deviation, 8 cases each | Receiver level at cut passed | Whole record passed |
|---|---:|---:|
| Common normalized series loss 1/200 | 8 | 8 |
| Loss 1/50 | 6 | 6 |
| Loss 1/10 | 4 | 0 |
| Opposing 1% capacitance changes | 8 | 6 |
| Opposing 5% capacitance changes | 5 | 0 |
| Total | 31 | 20 |

Eleven cases pass the final reading and fail the full rule. For instance with 5% opposing capacitor offsets, B launch and the slowed difference path, the nominally scored receiver fraction is about 0.89179. The terminal voltage still passes, while the largest normalized channel discrepancy exceeds 0.107. Values in this panel use nominal capacitance factors for comparison. They are not metrological estimates of actual energy. The scripted comparator is informed by the exact targets. These data do not estimate field reliability.

### 6.1 Consequences for UD

**AUTO_LOCK, development scope.** The sign-coherent eigenvector criterion, angular mean, restricted optimum, small-lag statistics, driven port equivalence and conditional energy ceiling are proved under their stated hypotheses. The finite incidence checks are exact for enumerated instances. Solver runs remain numerical.

**AUTO_FREEZE.** An automatic universal detector inferred from conservative evolution, a general speed law assigned by distance alone, and identification of intercell delivery from balanced terminal histories are unsupported or contradicted under these hypotheses. The detuned experiment cannot retroactively establish baseline transfer. Reopening requires explicit new source terms, a different typed observation law, or separately verified intervention and acquisition evidence as appropriate.

**OPEN_GATED.** The physical source of the directional ensemble, a native event admission rule, stable finite-resolution readout, calibration, passive path isolation, hardware records and independent review remain open. The signed statistic in §4.2 is the next useful diagnostic for finite-resolution tests. An exact formula under known dynamics does not invert an arbitrary hidden graph.

## 7. Version and sources

- **P** · [Paper I v1.1.1](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-07T191951Z-codex-ud-bootstrap-5170f8b8/browse/dist/papers/UD_PAPER_I_REVIEW_DRAFT_v1.1.1.md) §§4.1–4.2, 5, 6.1–6.2 and 7.4. See also [native clock audit v0.1](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-12T134736Z-codex-native-clock-audit-cfb6e43b/CLOCK_AUDIT.md) sections on the K4 flow identity and endpoint alias. The conditional selector leaves the older trigger obstruction intact.
- **L** · [UD Coefficient Provenance Ledger v0.39](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-17T173305Z-codex-record-only-spectrum-fc6e3b97/governance/UD_COEFFICIENT_PROVENANCE_LEDGER_v0.39.md), Q165, Q169–179. [CRL-2 subdivision v1.0 proposal](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/captures/2026-10-17T173305Z-codex-record-only-spectrum-fc6e3b97/governance/UD_GOVERNANCE_CRL2_SUBDIVISION_v1.0.md), §§1–5. Both were byte-matched to the supplied project copies. This is development with no registry entry. The apparatus is at most CRL-2a.
- **T** · [Pachner C4 transition packet v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/files/boundaryPachnerC4/UD_PACHNER_2_3_C4_TRANSITION_PACKET_v0.1.md), §§3–7. The orientation change and new launch are explicit. Verified against portal source version 192.
- **O** · [Observer Clocks v0.5](https://github.com/ud-tetra/UD/blob/e82dfe639e788226ba79ed972183293f3ad14ada/captures/20261231T011315Z-codex-clocks05-8fc55a835f15/UD_Observer_Clocks_and_Return_Test_v0.5.md), §§2–5 and [protocol](https://github.com/ud-tetra/UD/blob/e82dfe639e788226ba79ed972183293f3ad14ada/captures/20261231T011315Z-codex-clocks05-8fc55a835f15/BENCH.md) §§1–3. This development branch is pinned to [PR 627](https://github.com/ud-tetra/UD/pull/627), outside the main snapshot. Derivations needed here are supplied afresh. No amendment to that experiment.
- **E** · C.-Z. Lee, [Capacitors and inductors](https://web.stanford.edu/class/archive/engr/engr40m.1178/slides/reactives.pdf), Stanford ENGR 40M, 2017, p. 1, component laws. MIT [Circuits, Dependent sources and two-port networks](https://circuits.mit.edu/_static/F24/handouts/lec05a/lec05a.pdf#page=2), Fall 2024, p. 2, ideal transformer power and sign conventions. Applied only to the specified ideal board.
- **Governance** · [UD-MISSION-002 v0.2](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD-MISSION-002-v0.2-computational-modeling-first.md) technical guardrails and evidence contract, [UD-SCOPE-001](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD-SCOPE-001-observable-domain-falsifiability.md) scope and falsifiability, and [UD-INT-001 v1.0](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md) §§1–4. The v2.2 Master Manuscript §2 supplies historical motivation for the tetrahedral representation. The older physical interpretations are outside this proof. Individual numerical settings and display precision in the programs have no native status.

**Preservation.** This version adds a mathematical selector with explicit premises, a clock comparison and a separate intervention. No earlier proof, matching packet, physical claim or registry level is overwritten. See claims.csv and sources.json for dependencies and the test boundary.
