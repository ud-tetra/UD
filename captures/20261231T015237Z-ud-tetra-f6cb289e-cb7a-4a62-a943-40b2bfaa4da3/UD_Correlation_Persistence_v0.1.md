# Can correlations persist without a minimization rule?

**Unified Dynamics · Correlation persistence v0.1 · 30 December 2026**  
Mathematical development addendum to *Relations across disjoint windows* v0.1.  
**Physical Promotion = 0.** Constructor proof and exact finite checks. Independent review pending.

## 1. Result

Start two separated regions independently. Give every allowed ordered position in each region the same amplitude. Under the four-slot model specified below, correlation appears immediately. The interaction is present in the candidate action from the start. The onset bound survives arbitrary initial field phases and momenta. No update searches for a lower-energy state.

- **EXACT CONDITIONAL.** The first change away from a product has six independent components across the two windows. For the explicit symmetric preparation, the correlation has a positive long-time average and a positive average on every fixed-duration sliding interval, bounded below uniformly in its start time.
- **NO-GO for permanent capture from that preparation.** The same evolution returns arbitrarily close to a product. A persistent average is compatible with arbitrarily weak instantaneous correlation.
- **DERIVED for moving links.** At the minimum product energy, every trajectory generates or retains correlation. For every chosen positive observation duration the average has a positive lower bound throughout a neighborhood of that energy, including trajectories with moving fields. The proof is existential there.
- **OPEN.** Selecting the initial conditions or the interaction from tetrahedral dynamics alone, unrestricted composite binding, physical response and irreversible assembly.

Here a *product* means an amplitude that factors between two regions. Each region already contains two charge slots. The diagnostic is an algebraic test of factorization. No measurement of quantum entanglement is claimed.

## 2. Carrier and candidate dynamics

Use $n=m+6$ consecutive tetrahedra with labels $\{i,i+1,i+2,i+3\}$, $0\le i<n$, $m\ge3$. The sites are their distinct nonempty simplices. Full unit-conductance links join each simplex to every immediate nonempty facet. Restrict matter to the first and last three cells and all their subsimplices. Each window has $b=15+8+8=31$ sites since each new tetrahedron contributes the subsets containing its fresh vertex. A window holds one positive and one negative slot. Normalized joint complex amplitudes form a unit sphere in $\mathbb C^{b^2}\otimes\mathbb C^{b^2}$ with the counting inner product, conjugate-linear in its first argument. In the hard sector, fixing left then right order gives the like-charge antisymmetric representation without extra multiplicities [R §§3–5, M §1].

**Boundary condition.** Suppress hops out of these windows at every time. The field graph and Green operator remain full. This projected trajectory is a new comparison. The unrestricted four-slot dynamics can leak across these walls [S §5].

For the oriented cover from a simplex $a$ to a facet $b'$ set $D_e=e_{b'}-e_a$. Each diamond row of $C$ subtracts the two deletion paths between the same endpoints, so $CD^\top=0$. Set $G=(DD^\top)^+$ on neutral sources, equivalently fix one potential and solve there. The energy unit and time parameter $s$ are internal. A positive hop has matrix element $h_{ab'}=-e^{-i\theta_e}$ with conjugate reverse. A negative slot uses conjugate hopping. For left and right ordered positions $\alpha=(i,j)$ and $\beta=(k,l)$ put $a_\alpha=e_i-e_j$ and $b_\beta=e_k-e_l$. The full diagonal occupation energy is

$$
 \tfrac12(a_\alpha+b_\beta)^\top G(a_\alpha+b_\beta).
$$

Separate its two self terms and the cross term $V_{\alpha\beta}=a_\alpha^\top G b_\beta$. The two identical mixed terms remove the quadratic half. The comparison $K_0(\theta)$ contains all four hoppings and both self terms. Put $K=K_0+V$ with $V$ acting by entrywise multiplication. The crossed table has rank six by [R §3]. The operator norm of the multiplier is $v=\max |V_{\alpha\beta}|$. These are different quantities.

**Active extension, CANDIDATE.** Use the transverse convention of [D §8] with this finite compressed $K$. Write $P$ for the orthogonal projection onto $\ker D$, $p$ a real transverse momentum, $\theta$ a vector of angles modulo a full turn, and $\Phi=C\theta$. Let

$$
 W=\kappa\sum_d(1+\cos\Phi_d),\qquad
 \mathcal H=\langle\psi,K\psi\rangle+W+\|p\|^2/2,
$$

$$
 i\dot\psi=K\psi,\quad\dot\theta=p,\quad
 \dot p=-P\nabla_\theta\langle\psi,K\psi\rangle+
        \kappa C^\top\sin\Phi,\qquad Dp(0)=0 .
$$

Unit hopping, unit conductance, the two quadratic halves and $\kappa=1/100$ are inherited conventions [C, M, D]. The derivative of the kinetic quadratic is $p$. The occupation operator already includes the longitudinal energy. Adding a second classical longitudinal term would count it twice. The finite candidate combines a published static compression and a separate evolution convention. It does not claim either source previously proved the result here. Native selection of these action coefficients remains **OPEN / AUTO_FREEZE** under [I].

Self-adjointness preserves norm. The transverse constraint persists by $DC^\top=0$. Differentiating the energy cancels work against the momentum derivative since $Pp=p$. The link torus and unit sphere are compact. Energy bounds $p$ on every bounded energy interval. The real analytic vector field therefore has global solutions, analytic in time. The separate **clamped** comparison fixes $\theta$ and removes the field equation. Zero initial momentum alone need not clamp a field.

## 3. An explicit launch without optimization

**Exact conditional construction.** On a downward cover deleting the vertex at zero-based position $j$, choose $e^{-i\theta_e}=(-1)^j$. Set $p(0)=0$. The two orders of deletion have opposite sign, so each diamond product is $-1$ and its sine is zero. These signs give one reproducible choice. The theory has not uniquely selected it.

Within each window assign every ordered pair the amplitude $1/b$. Its squared norm is $b^2/b^2=1$. The numerator starts from identical unit amplitudes, the divisor is the length of that vector, and there is no fraction of a transferred packet. Start with the product $\psi_0=Y\otimes Z$ of those two arrays.

**Why the field really stays still here.** Simultaneously exchange the two signs within each window by a linear permutation $S$. It sends $K(\theta)$ to $K(-\theta)$, since total charge reverses and charge energy is quadratic. At the chosen real links it commutes with $K$, while every phase derivative of $K$ is odd under this exchange. The launch is exchange-even. Its fixed-link solution remains even, so all matter forces vanish throughout. The diamond forces also vanish. By uniqueness this fixed-link solution with zero momentum is an exact solution of the active system. No clamp or minimization is applied during its evolution. This particular solution does not exercise field backreaction.

**A moving example.** Instead take $p(0)=C^\top e_d$ for the diamond from $012$ to $0$ through $01$ and $02$, keeping the same links and product amplitudes. The two paths have opposite weights, so $Dp=0$. All four used links have momentum magnitude one, and the selected flux has initial derivative $(CC^\top)_{dd}=4$. The kinetic increment $4/2=2$ comes from the inherited quadratic energy. This is an integer test input. It is a genuine flux change, independent of any gauge representative. The finite observation bound below applies to this trajectory. Its indefinite time average is not asserted unless the energy criterion in §6 is met.

**Control.** Remove only $V$. For any prescribed link history, including one produced by an active solution, the uncrossed matter equation has a propagator factored into a left and a right unitary. Thus a product remains a product. An interaction built solely from local mean potentials would also require its own justification for generating any nonproduct component. The joint occupation term is a substantive input [C §§1–2].

## 4. Where correlation first appears

For a normalized state with coefficient matrix $X$ across the windows, define $\rho_L=XX^\dagger$ and

$$
 \mathcal L=1-\operatorname{tr}(\rho_L^2).
$$

If the squared singular values are $p_i$, their sum is one and $\mathcal L=2\sum_{i<j}p_i p_j$. Thus $0\le\mathcal L\le1$ and zero is equivalent to a product. This is linear entropy of the reduced amplitude. It has no thermodynamic unit.

Let $F$ be the matrix of all two-by-two minors of $X$. Its squared Frobenius norm is $\sum_{i<j}p_i p_j$, by singular value decomposition on the exterior square. Equivalently it is the squared norm after projecting two copies onto the antisymmetric subspaces on both sides. Each basis difference is divided by $\sqrt2$ because it contains two orthogonal unit entries. The two projected copies give the determinant exactly. Consequently $\mathcal L=2\|F\|^2$.

In product bases with $X_{00}(0)=1$ and all other entries zero, only minors containing row and column zero can have a first derivative. The nonlocal derivative block is

$$
 -i\phi,\qquad \phi=(I-YY^\dagger)\otimes(I-ZZ^\dagger)\,V\psi_0 .
$$

Here $Y,Z$ are vectorized window states. All local generators move along the product manifold and disappear from this block. For any product with full support, the remaining matrix is $V$ after centering its rows and columns by the respective occupation weights and multiplying by the two amplitudes. Each centered dipole family spans the neutral space, since subtracting the same mean preserves differences and the family includes zero and every site difference. Thus its rank is exactly six [R §3]. In particular a seven-by-seven minor of $X(s)$ has nonzero term of order six by choosing the initial unit coordinate plus a nonsingular six-by-six derivative block. Analyticity gives rank at least seven except at isolated times. This conclusion includes active links with arbitrary initial phases and transverse momentum.

For the uniform launch the mean dipoles vanish, $\phi=V\psi_0$, and

$$
 \sigma^2=\frac{\sum_{\alpha,\beta} V_{\alpha\beta}^2}{b^4}>0,\qquad
 \mathcal L(s)=2\sigma^2 s^2+O(s^4).
$$

The denominator counts the $b^4$ equal weights. The leading two counts both orders of two different singular directions. The remainder improves from cubic to fourth order here because $K$ and the initial vector are real, so reversing time conjugates the solution. More generally the leading quadratic holds with $\|\phi\|^2$ and a cubic remainder. A nonzero leading term is not a bound at a chosen finite time. The next calculation supplies one.

### 4.1 A certified positive observation interval

For any active field history and the uniform preparation, let $U_0$ solve $i\dot U_0=K_0(\theta(s))U_0$ from the identity along that very history. The two local evolutions factor, so $z=U_0^\dagger\psi$ has unchanged entropy. Its generator $V_I=U_0^\dagger VU_0$ has norm $v$ and $\dot V_I=iU_0^\dagger[K_0(\theta(s)),V]U_0$. There is no derivative of the field in this first commutator, so the derivative bound $54v$ holds even for the moving example. Indeed each window has maximum degree six and graph diameter six. The four hopping terms lie in $[-24,24]$. Each self energy is between zero and half its resistance bound of six. Thus $K_0$ lies in $[-24,30]$. Centering this interval before bounding the commutator gives its width, 54. For the normalized interaction-picture vector $z$ one gets $\|z'\|\le v$ and $\|z''\|\le54v+v^2$. Twice differentiating its two-copy projection gives

$$
 \|F''\|\le 2(54v+v^2)+2v^2=B,\qquad B=108v+4v^2 .
$$

Here $F$ denotes the minors in the local interaction picture. The two copies give two second derivatives and two crossed first derivatives. Integrating twice yields $\|F(s)\|\ge\sigma s-Bs^2/2$ for $s\ge0$. Thus

$$
 0<s\le \sigma/B\quad\Longrightarrow\quad
 \mathcal L(s)\ge\sigma^2s^2/2>0 .
$$

The halves follow from integrating the linear remainder and from squaring the retained half of the first derivative. The replay chooses the largest $s=2^{-j}\le1$ passing $B^2s^2\le\sigma^2$, including a failed test of the next larger value. For all four cases $j=11$. This is a proof control from successive bisection, **not a native clock**.

| Tetrahedra | Sites | Initial coefficient $2\sigma^2$ | Certified lower bound at $s=1/2048$, rounded down for display |
|---:|---:|---:|---:|
| 9 | 79 | $2.07421375\times10^{-5}$ | $1.2363\times10^{-12}$ |
| 12 | 103 | $1.38273179\times10^{-7}$ | $8.2417\times10^{-15}$ |
| 15 | 127 | $8.54874150\times10^{-10}$ | $5.0954\times10^{-17}$ |
| 18 | 151 | $4.77531470\times10^{-12}$ | $2.8463\times10^{-19}$ |

These bounds certify positivity, not detectability. The exact raw and reduced ratios are in [dynamics.json](dynamics.json). The previous trial in [R §4.1] has different weights. Its variance cannot be substituted for the uniform launch.

## 5. Persistence and recurrence on the same orbit

**EXACT CONDITIONAL.** For the explicit zero-momentum symmetric launch the generator is fixed and its spectrum is finite. Group equal energy sums in $F(s)=\sum_{\omega} b_\omega e^{-i\omega s}$. At least one coefficient is nonzero because $\|F'(0)\|=\sigma>0$. The average of each nonconstant exponential tends to zero by direct integration. Therefore

$$
 \lim_{T\to\infty}\frac1T\int_0^T\mathcal L(s)\,ds
 =2\sum_\omega\|b_\omega\|^2>0.
$$

For a bound, let $r$ count distinct occupied energy sums and $R$ be the width of the occupied energy spectrum. Since $F(0)=0$, subtract the midpoint of the sum range from each frequency in the derivative. Each remaining frequency has magnitude at most $R$. Cauchy–Schwarz gives a mean of at least $2\sigma^2/(rR^2)$. There are at most $N(N+1)/2$ unordered sums with repetition for $N=b^4$ slots in the joint basis, counting each pair once. Also $R\le60$ from the hopping range and the four-slot diagonal bound $0\le(a+b)^\top G(a+b)/2\le12$ by the two resistance bounds. No actual spectrum fitting is required.

**Every fixed observation duration.** For any $T>0$, all translates of $F$ have coefficient vectors in the compact set obtained by multiplying the nonzero $b_\omega$ by individual unit phases. The integral of the squared norm over $[0,T]$ varies continuously on that set. A zero minimum would give a vanishing exponential sum on the whole interval. Its successive derivatives at an interior point form an invertible Vandermonde system for distinct frequencies, forcing every coefficient to vanish. Thus the average has a strictly positive lower bound uniform in the starting time for each fixed $T$. No duration-independent lower bound follows.

**NO-GO for a permanent positive floor on this launch.** Sample the finite vector of spectral phases at equal positive steps. By compactness take a convergent subsequence with increasing gaps. The phase differences approach identity at arbitrarily late times. Hence $\psi(s)$ returns arbitrarily near the original product and $\liminf_{s\to\infty}\mathcal L(s)=0$. There is no convergence to a permanently correlated attractor from this launch. The same recurrence argument applies to every fixed finite Hermitian generator.

## 6. An energy criterion for genuinely moving links

Let $E_*$ denote the lowest total energy over window products, all phases and transverse momenta. This is a comparison threshold, not a term in the equations of motion. The endpoint theorem [R §§5–6] implies that this value equals the unrestricted minimum of the **uncrossed** Hamiltonian, including $W$ and the same kinetic term. Its crossed minimum is strictly lower. The link torus is compact and momentum minimizes at zero.

**Equality check.** At fixed phases the uncrossed matter minimum is a simple product $Y_0\otimes Z_0$ with positive definite Hermitian pair matrices and connected nonzero-entry graphs [R §§5.1–6]. To see why *every* product at threshold has this form up to phase, reorder the amplitudes as positive versus negative slots. Let $X=Y\otimes Z$ be a product minimizer. The two positive roots $\sqrt{XX^\dagger}$ and $\sqrt{X^\dagger X}$ are products with zero mean dipole on each side. Their average energy cannot exceed that of $X$ by the trace-square identity [R §5.1]. Both must attain the uncrossed minimum, so they coincide with the unique normalized positive ground product. Taking partial traces of their squares gives $YY^\dagger=Y^\dagger Y=Y_0^2$ and the corresponding identities for $Z$. These equalities give identical positive and negative site marginals, hence zero mean dipoles for $X$ as well. Its cross expectation vanishes. It is therefore itself an uncrossed ground vector, unique up to phase. This argument avoids choosing an arbitrary minimizer when testing product returns.

**Threshold theorem.** On the shell $\mathcal H=E_*$,

$$
 -\langle V\rangle=\langle K_0\rangle+W+\|p\|^2/2-E_*\ge0 .
$$

Equality requires the uncrossed ground product and zero momentum. Conversely every product on this shell has equality by the preceding argument. At such a product the occupied dipoles span both neutral spaces by connectivity [R §5.2]. Their means vanish. Thus the normal velocity has rank six and no trajectory can remain a product for any interval. The product instants are isolated, and the cross expectation is strictly negative at every other instant.

Fix any $T>0$. Integrate $\mathcal L$ along a trajectory over $[0,T]$ and divide by the duration. The resulting continuous function of initial data is positive everywhere on the compact threshold shell, so it has a positive minimum. The same argument applies to the average of $-\langle V\rangle$. By compactness of bounded energy bands and continuous dependence, both averages stay uniformly positive for all energies in some open interval about $E_*$. Otherwise a sequence tending to the shell with at least one average approaching zero or less would contradict the shell minimum. Autonomy and conservation let the interval start at any time. This argument allows moving links. For example, give a threshold product a sufficiently small nonzero transverse momentum along an oriented diamond. Its energy changes by the squared momentum divided by two, and its links immediately move. The width of the guaranteed band and its positive average floors have not been computed. No identification of the uniform launch with this shell is needed.

**Below threshold.** If $\mathcal H=E_*-\delta$ for $\delta>0$, every product expectation with the same field exceeds the current energy by at least $\delta$. The closest normalized product has overlap squared $p_{\max}$, the largest squared singular value. The difference of its pure-state projector and the actual pure-state projector has nonzero eigenvalues $\pm\sqrt{1-p_{\max}}$, as follows from the two-dimensional span. Bounding each of the two resulting diagonal expectations by the spectral endpoints gives $\delta\le60\sqrt{1-p_{\max}}$. Since $\sum_i p_i^2\le p_{\max}$,

$$
 \mathcal L\ge 1-p_{\max}\ge(\delta/60)^2
$$

at every instant. The divisor 60 is the uniform spectral width bound of §5. **No initially factorized state can enter this sublevel under the stated conservative flow.** This stronger form of protection requires different initial data or a changed energy budget.

## 7. Do the six contrasts have to be the six edges?

**An exact encoding with explicit assumptions.** On a marked face $abc$ of a tetrahedron with apex $d$, each of seven potential values can be shifted by the same constant. Subtract the face value. Six integer coordinates remain. For six unsigned edge data $u_{ij}$, set each triangular reference to zero, record $x_{ij}=u_{ij}$ on the edges, and record $x_i=\sum_{j\ne i}u_{ij}$ at each vertex. From any face recover its three missing apex edges by subtracting the two known incident edges from the corresponding vertex total. The four face charts all have determinant of absolute value one. Under exact edge readout, nonnegative integer linear vertex sums using only incident edges, covariance under every relabeling and an integer inverse on the whole lattice, this code is forced. The stabilizer of a vertex permutes its three incident edges, giving one common multiplier $k$. The determinant magnitude is $k^3$ from the three missing edges. Invertibility over integers forces $k=1$. The selection assumptions are extra.

**Two obstructions.** Exchange vertices $a,b$ while fixing the remaining labels. The trace on face potentials modulo constants is two, from the fixed sites $c,ab,abc$ less the constant direction. Unsigned edges also have trace two. Oriented edges have trace zero, since $cd$ stays positive while $ab$ reverses. Similar representations have equal traces. No invertible linear identification with oriented edge chains respects this symmetry.

The static code also fails as a universal propagation law. Fix face $abc$ in a bare tetrahedron and impose unit graph harmonicity on the other eight sites. The unknowns containing $d$ form the cube of subsets of $\{a,b,c\}$. Its grounded matrix is $M=4I-A_{\rm cube}-e_\emptyset e_\emptyset^\top$. Only the singleton $d$ lacks a deletion to the empty simplex. Product sign vectors diagonalize $4I-A_{\rm cube}$ with eigenvalues $1,3,5,7$ of multiplicities $1,3,3,1$. Their squared weights at the empty subset are each $1/8$ by equal magnitude across eight sites. The rank-one determinant formula gives

$$
 \det M=(1\cdot3^3\cdot5^3\cdot7)
 \left[1-\frac{1+3/3+3/5+1/7}{8}\right]
 =23625(1-96/280)=15525.
$$

The inverse eigenvalues come from the diagonal inverse. The raw fraction $96/280$ cancels eight to $12/35$. Its complement $23/35$ cancels 35 against 23625. For exit $bcd$ the common sites $b,c,bc$ are carried unchanged. With these fixed to zero group moving unknowns into $O=d\cup T$ and $B'=ad\cup T$, for $T\subseteq\{b,c\}$. The block equations are $XO-B'=0$, $YB'-O=A'$, where $A'=a\cup T$ denotes the four input potentials. Hence $A'=(YX-I)O$ and $\det(YX-I)=\det M$ by block elimination. The full transfer, and its quotient by the unchanged constant, have absolute determinant $1/15525$. Its numerator comes from the identity couplings between matched nodes and the divisor from the grounded solve. It cannot be a lossless relabeling in a common metric. This determinant is not a physical dissipation measurement.

The replay checks all 24 relabelings and all three exits. The difference between harmonic output and re-encoding the original edges has rank four at each exit and rank six when stacked. Only zero data pass simultaneously on all exits. A reversible address code does not imply a reversible transfer law.

## 8. Verification, decision and sources

The replay solves grounded integer systems with an exact residual check, uses a different ground from [R], and checks both a direct dipole sum and a centered Green calculation. With $\mathbf1$ the all-ones column, put $P_b=bI-\mathbf1\mathbf1^\top$. For a uniform ordered dipole the second moment is $2P_b/b^2$ by expanding its outer product over all $b^2$ positions. Since $P_b^2=bP_b$,

$$
 \sigma^2=4\|P_bG_{LR}P_b\|_F^2/b^6.
$$

These two counts explain both the numerator multiplier and the power of $b$. The inverse solve contributes its own common denominator squared. Integer raw pairs, reduction factors and displays are retained in the receipt. No indivisible material is apportioned. The three- and six-shift transfer checks and the older optimized trial remain in [R]. The finite checks do not simulate an infinite time history, compute the nonlinear energy band, or replace independent review.

**Reopen conditions.** To extend the moving-field result beyond the short-time certificate, certify an explicit interval about $E_*$ or a positive long-time average for a specified moving launch with known energy. To claim assembly, allow exchange across the hard walls, specify a geometric separation observable, and compare against matched free-pair controls. To claim physical correspondence, independently define the carrier measurement, calibration, units, uncertainty and a held-out discriminator. None is inferred here.

- **R** · [Relations across disjoint windows v0.1](relations/UD_Relations_Across_Disjoint_Windows_v0.1.md), §§3–6. Exact static rank, attenuation and product minimum. **S** · [Spectral readout and SPH v0.1](spectral/UD_Spectral_Readout_and_SPH_v0.1.md), §§3–5. PB5 signs and hard confinement.
- **C** · [SPH v0.25 §§1–3](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_COULOMB_CORRELATION_v0.25.md). Candidate occupation lift, classical mean-charge limitation, and species split.
- **M** · [SPH v0.31 §1](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_MATCHED_PERIODIC_v0.31.md) and [v0.34 §§5, 7–8](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md). Static hard endpoints and separate two-slot evolution.
- **D** · [SPH Constrained Dynamics v0.5 §§2, 8–9](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/ud-research-20261230/dynamics/SPH_Constrained_Dynamics_v0.5.md). One-pair infinite graph and field convention, site snapshot 190. No transfer of a one-pair stability result.
- **I** · [UD-INT-001 v1.0 §§1–4](https://github.com/ud-tetra/UD/blob/f1d8bbe2383976518e3f091ea9db9351fa23c1bb/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md). Exact arithmetic under inherited action assumptions. [UD-MISSION-002 v0.2](https://github.com/ud-tetra/UD/blob/f1d8bbe2383976518e3f091ea9db9351fa23c1bb/docs/governance/UD-MISSION-002-v0.2-computational-modeling-first.md), evidence contract and technical guardrails.

See [claims.csv](claims.csv) for dispositions and [README.md](README.md) for reproducibility. No new physical constants, physical time mapping or experimental result.
