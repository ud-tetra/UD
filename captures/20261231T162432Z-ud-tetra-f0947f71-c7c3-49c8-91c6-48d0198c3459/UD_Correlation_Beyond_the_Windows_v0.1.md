# Correlation beyond the windows

**Unified Dynamics · Research addendum v0.1 · 31 December 2026**
Extends *Correlation persistence* v0.1 [P]. Conditional mathematics. Physical Promotion = 0. Independent review open.

## 1. What survives?

Two separated regions start independently. Remove every barrier to hopping. Under the occupation law of [C], the regions immediately develop a measurable mathematical distinction from a mean-charge control. Charge correlations start in twelve independent directions, even though there are only six independent static contrasts. Every escaped configuration stays in the calculation.

Three questions have different answers.

| Question | Result | Limitation |
|---|---|---|
| Does charge conservation choose the interaction? | **NO-GO** from individual conservation alone. **EXACT** selection if the electric evolution also preserves all transition probabilities at common fixed links. | The extra symmetry needs a native derivation. |
| Can energy leave and keep correlation above a floor? | **DERIVED** for threshold products coupled to an initially quiet, semi-infinite discrete lead. Total energy is conserved. | This candidate extension retains the window walls. Return of some energy is allowed. |
| Can an unrestricted system keep an identity? | **EXACT** initial charge response, recurrent averages and a length-independent bound on optimal opposite-charge matching. | Matching can change partners. Neutral clusters can still be far apart. |

The second theorem and the third use different dynamics. Combining their conclusions into a proof of irreversible four-slot binding would be invalid.

## 2. Common model and conventions

Use the chain $T_i=\{i,i+1,i+2,i+3\}$ for $0\le i<n$, $n=m+6$, $m\ge3$. Its sites $X$ are the nonempty simplices. Each new tetrahedron adds the eight subsets containing the new vertex, giving $N=15+8(n-1)$. Edges are covers by one deletion, with unit conductance and incidence $D_e=e_{\rm facet}-e_{\rm parent}$. Let $L=DD^\top$, $G=L^+$ on neutral vectors. Pinning one potential gives identical neutral pairings. The windows $L_w,R_w$ consist of the first and last three cells and their subsimplices. Each has $b=15+8+8=31$ sites. Use counting inner products, conjugate-linear first argument, and internal parameter $s$.

**Unrestricted carrier.** Two slots of each sign live on $\wedge^2\mathbb C^X\otimes\wedge^2\mathbb C^X$. Each species occupies distinct sites. Opposite signs may coincide. Write $q_c$ for the integer signed occupancy of configuration $c$, $\hat q_i$ for its diagonal site operator, $p_c=|\psi_c|^2$ with $\sum_c p_c=1$. The **hard** comparison compresses all hops to exactly one slot of each sign in each window. There it is possible to write $q_c=a+b'$ with a left and a right dipole, and to order positions by window. The two window factors each have dimension $b^2$.

**Candidate law** [P §2, C §§1–3, M §1, D §§8–9]. Write $J(q)=q^\top Gq/2$. Positive hopping from facet to parent is $-e^{-i\theta_e}$ with conjugate reverse. The negative species uses conjugate hopping. Lift by summing over the four slots with the wedge signs, obtaining $T(\theta)$. Write $K=T+\operatorname{diag} J(q_c)$. With diamond curl $C$ given by differences of deletion paths, $CD^\top=0$. Let $\Pi$ project orthogonally onto $\ker D$. For transverse momentum $p$ (distinct from probabilities $p_c$), take

$$
 W=\kappa\sum_d(1+\cos(C\theta)_d),\qquad
 \mathcal H=\langle K\rangle+W+\|p\|^2/2,\quad
 i\dot\psi=K\psi,\quad\dot\theta=p,\quad
 \dot p=-\Pi\nabla_\theta\langle K\rangle+\kappa C^\top\sin(C\theta).
$$

Here $\langle B\rangle=\psi^\dagger B\psi$. The rules preserve norm, $Dp=0$ and energy, by self-adjointness and cancellation of field work. Angles are periodic. Finite solutions exist globally since energy bounds $p$. The inverse graph solve supplies no propagation speed. The constrained evolution precedent [D] concerns a different carrier. Its use on these finite four slots remains **CANDIDATE**.

The halves are the quadratic primitives of a linear derivative. Hopping magnitude, unit conductances and $\kappa=1/100$ are inherited action choices, with no claim of native selection of either integer in that ratio. The arguments use only $\kappa\ge0$. No physical units or clocks are assigned. All counts and divisions below refer to this specific calculation under [I].

## 3. Selecting the occupation law

### 3.1 Sharp charges

For a specified neutral integer charge, minimize $\|j\|^2/2$ subject to $Dj=q$. The solution $j=D^\top Gq$ is orthogonal to $\ker D$, giving the unique minimum $J(q)$. Its split into dipoles has cross term $a^\top Gb'$ because the two equal mixed terms cancel the half.

An alternative derivation tests indistinguishability. Assume one-pair cost $J$, plus a universal symmetric bilinear cross term $B$. Require the price to be independent of how the two positives are paired with the two negatives. If both signs occupy $u,v$, one pairing gives two neutral coincidences and the other gives $d,-d$ for $d=e_u-e_v$. Thus $B(d,d)=2J(d)=R_{uv}$. For $f_i=e_i-e_o$ about a fixed site $o$,

$$
 2B(f_i,f_j)=R_{io}+R_{jo}-R_{ij}.
$$

Expansion of the difference square supplies the factor two. This determines $B=G$ on the neutral subspace. Re-pairing uses the full carrier before compression. It does not determine how a superposition is priced.

### 3.2 Individual conservation does not select covariance

Let $\bar q=\sum p_c q_c$. Two extensions are

$$
 F_0=J(\bar q),\qquad F_1=\sum_c p_c J(q_c),\qquad
 F_1-F_0=\tfrac12\operatorname{tr}(G\operatorname{Cov} q)
 =\tfrac14\sum_{c,d}p_c p_d\|q_c-q_d\|_G^2.
$$

The last divisor combines the energy half with counting both orders of the difference. Each law in $\langle T\rangle+F+W+\|p\|^2/2$ has real diagonal electric generator $\operatorname{diag}\partial_cF$, with $\partial_c$ differentiation in probability. An extension off the simplex adds at most a common phase on it. Both preserve norm, gauge covariance, the same charge continuity identity and their respective energies. This follows by differentiating the energy, since the matter derivative pairs the generator with $-i$ times itself. All sharp prices agree. In the hard sector the mean-only potential is a sum of local generators even when the coefficients are state dependent. Its evolution from a product stays factored. This control differs from deleting only the cross term in [P].

Even agreement on every subspace with one fixed spectator of either sign is insufficient. Subtract from $F_1$ just the terms in the ordered difference sum for pairs $c,d$ with disjoint positive sets **and** disjoint negative sets. The result $F_\star$ is symmetric in like slots, invariant under sign exchange, lies between $F_0$ and $F_1$, and equals $F_1$ whenever a common spectator exists. It can differ on the whole wedge.

### 3.3 A sufficient and necessary additional test

**EXACT within this class.** Suppose $F$ is continuous on the simplex and differentiable inside. Freeze common links, remove hopping and evolve only by this electric subflow. Require preservation of $|\langle z,w\rangle|^2$ for every pair of normalized inputs and all times. This condition and the sharp prices select $F_1$ uniquely.

Indeed the probabilities stay fixed and each component rotates by $\exp(-is\partial_c F)$. For two interior probability vectors $p,r$, vary the relative input phases independently. In the overlap square the Fourier coefficient for a phase difference of components $c,d$ is nonzero and acquires the phase from

$$
 (\partial_c F-\partial_d F)(p)-(\partial_c F-\partial_d F)(r).
$$

Preservation for every time forces this difference to vanish. All tangential derivatives are constant, so integration on line segments and continuity give an affine $F$ fixed by its vertex prices. Conversely $F_1$ gives one common diagonal unitary. A common change of gauge preserves this test. The theorem concerns a stripped electric subflow, without two separately evolving field histories.

**Discriminator.** Use two configurations with a left dipole $d$ or $-d$ and a coincident right pair at distinct right sites in the two cases. They have no common like-sign spectator. On their span $F_\star=F_0$. Put $Q=d^\top Gd>0$. Compare normalized rays from integer amplitudes $(1,1)$ and $(1,2)$, chosen as the equal positive weights and smallest unequal positive weights for a test. Their squared norms are $2$ and $5$. The first mean vanishes and the second is $(1-4)d/5$. The two opposite prices in the generator differ in magnitude of separation by $2(4-1)Q/5$. The squared overlaps are

$$
 F_1:\quad 9/10,\qquad
 F_\star,\ F_0:\quad [5+4\cos(6Qs/5)]/10 .
$$

The denominator multiplies the squared norms. The coherent numerator expands $|1+2e^{i\varphi}|^2$, yielding $1+4$ and twice the amplitude product. These are diagnostic preparations. Preservation of each input's norm alone does not establish the additional test. Its native origin is **OPEN**.

## 4. A fully accounted route to lasting correlation

**Separate hard-window branch, CANDIDATE coupling.** Keep the hard matter compression of [P]. Write $V=a^\top Gb'$ as a diagonal multiplier, $K_0=K-V$. Use $E_*$ for the minimum total energy over normalized window products, all phases and transverse momenta. The following inputs are essential [R §§5–6, P §6].

- Every product at $E_*$ has $p=0$ and is a simple ground state $\psi_*=Y\otimes Z$ of $K_0$ at its links, with eigenvalue $e$. Its local mean charges vanish.
- $\phi=V\psi_*$ is nonzero and orthogonal in both factors to the starting product. The occupied dipoles span the neutral spaces. The rectangular cross table has rank six.
- Whenever the instantaneous base energy is at most $E_*-\delta$, the reduced linear entropy $\mathcal L=1-\operatorname{tr}\rho_{L_w}^2$ satisfies $\mathcal L\ge(\delta/60)^2$. The spectral width bound is twice the four-slot degree bound $4\cdot6$, plus 12 from two diameter-six dipoles and the squared triangle inequality. The closest product has overlap squared $p_{\max}$, giving $\delta\le60\sqrt{1-p_{\max}}$ and $\operatorname{tr}\rho^2\le p_{\max}$.

### 4.1 The face observable

Take $S$ to be the seven nonempty subsets of the common triangle $345$, $I=X\setminus S$. Define the effective face Laplacian and a diagonal observable by

$$
 \Lambda=L_{SS}-L_{SI}L_{II}^{-1}L_{IS},\qquad
 u_c=(Gq_c)_S,\qquad A(c)=u_c^\top\Lambda u_c/2.
$$

Eliminating the interior variables in $L u=q$ gives
$q^\top Gq=q_I^\top L_{II}^{-1}q_I+u_S^\top\Lambda u_S$, with $u=Gq$. Here $L_{II}$ is positive definite by connectivity to the face. Deleting $S$ separates the two interiors. Hence the interior term has no mixed contribution even when a left charge sits on $S$. Thus $A=A_L+A_R+V$, the first two terms acting separately. Offsets drop out since $\Lambda\mathbf1=0$.

The seven readings have six independent differences. The effective form is positive on their quotient by constants, by minimum Dirichlet energy. Exact rational elimination after grounding one site gives six positive weighted squares. Six is minimal for reconstructing the whole bilinear interaction by squares of linear contrasts, since every square contributes cross rank at most one [R §3.1]. This count does not require six separate reservoirs.

There is an obstruction to a simpler implementation. The eight sites containing the opposite vertex of a neighboring tetrahedron form a connected interior cube touching all seven face sites. The interior inverse is strictly positive on that component by the maximum principle. Thus all $\binom72=21$ off-diagonal pairs have strictly negative effective coupling. A sum of squares of the nine individual cover drops has zero coefficients on the missing pairs. Equality even just of the cross form on occupied traces would imply equality on the contrast quotient, since both trace maps have rank six. One may combine signed drops along a spanning tree **before** taking squares. The expectation of this quadratic observable requires occupation-resolved information. Squaring the mean voltage loses it. The rule uses a full-graph Green solve and an effective face matrix, so a local microscopic implementation remains open.

### 4.2 Reversible exchange with an initially quiet external chain

Attach a separate semi-infinite sequence $x\in\ell^2(\mathbb N;\mathbb R)$ with $x(0)=0$. Let $B_{r+1,r}=1$, $B_{r,r+1}=-1$, all other entries zero. This is a skew nearest-neighbor path with one open end. It can be written as alternating signed strains and velocities. The unit weights are a model choice, independent of the tetrahedral incidence. Keep the field equations of §2 with the bare $K$, and set

$$
 i\dot\psi=(K+x_1 A)\psi,\qquad j=i\langle[K,A]\rangle,\qquad
 \dot x=Bx+j e_1,\qquad R=\|x\|^2/2 .
$$

The symbol $j$ here denotes scalar power coupling through an observable derivative, distinct from the static current vector in §3.1. Because $A$ is diagonal and link independent, $\frac{d}{ds}\langle A\rangle=j$. It adds no charge-current term. Direct differentiation gives $\dot{\mathcal H}=-x_1 j$, $\dot R=x_1 j$. Therefore $\mathcal H+R$ is constant. The vector field is locally Lipschitz with bounded linear tail, and the lower bound on $K$ keeps $p,x$ bounded, yielding global solutions. There is no monotonicity assumption. The external chain can return energy.

At a threshold product all controls initially vanish, $\dot\theta=0$, $j(0)=0$ because $[V,A]=0$ and $K_0\psi_*=e\psi_*$. Differentiation gives

$$
 j'(0)=-2\operatorname{Re}\langle\phi,(K_0-e)A\psi_*\rangle
       =-2\langle\phi,(K_0-e)\phi\rangle<0.
$$

The two terms arise from the bra and ket derivatives. The local terms of $A$ lie in the product tangent space after action on $\psi_*$. This space is invariant under the sum of the two uncrossed local operators. Double orthogonality removes them. Strictness follows from simplicity of the ground state. In particular $x(s)=j'(0)s^2e_1/2+O(s^3)$ and $R(s)=j'(0)^2s^4/8+O(s^5)$, with the squared integral half and the energy half accounting for eight.

### 4.3 Why the tail cannot return arbitrarily close to rest

**Theorem.** For any $s_0>0$ and fixed finite carrier, $\inf_{s\ge s_0}R(s)>0$ from each threshold product. There is a common positive lower bound for all product launches sufficiently close in energy to $E_*$, with the same quiet tail. The result is existential in $s_0$ and the carrier size.

**Proof.** Conjugating the path by successive powers of $i$ gives an imaginary multiple of ordinary half-line adjacency. The orthonormal sine transform diagonalizes it since the sum of the two neighboring sines is $2\cos k$ times the original and the zeroth sine vanishes. The first coordinate has weight $\sqrt{2/\pi}\sin k$ by sine orthogonality. Duhamel's formula and the energy half give

$$
 R(t)=\pi^{-1}\int_0^\pi\sin^2 k\,|U_t(2\cos k)|^2\,dk,\qquad
 U_t(z)=\int_0^t j(s)e^{izs}\,ds .
$$

Here $t$ is another value of the internal parameter. The sign of the spectral argument is immaterial for real $j$. The frequency weight after changing variables is strictly positive on the central interval $[-1,1]$ of the band $[-2,2]$. For any finite $t>0$, zero energy would force the entire function $U_t$ to vanish on an interval and hence identically. But $Y^2 U_t(iY)\to j'(0)\ne0$ as $Y\to+\infty$, from $j(0)=0$ and the first-order Taylor expansion under exponential damping.

If $R(t_k)\to0$ with $t_k\to\infty$, then $U_{t_k}\to0$ in squared-integrable norm on that central interval. To avoid any decay hypothesis on $j$, set

$$
 F_t(z)=\int_0^t j(s)e^{izs}/(1+s^2)\,ds.
$$

This weight is a proof device. Since $|j|\le2\|K\|\|A\|$ uniformly, $F_t$ converges uniformly on the closed upper half-plane to a continuous $F$, analytic inside. On the real interval $F_t''-F_t=-U_t$, so

$$
 F_t(x)=F_t(0)\cosh x+F'_t(0)\sinh x-\int_0^x\sinh(x-r)U_t(r)\,dr.
$$

Along the sequence the last term tends uniformly to zero by Cauchy–Schwarz. Evaluating at one fixes a limit for $F'_t(0)$. Thus the boundary values agree with an entire function $a\cosh z+b\sinh z$. Subtract it. The difference has zero boundary values, so Schwarz reflection and the identity theorem give equality throughout the upper half-plane. This implies $F-F''=0$ there. Differentiating inside instead gives $\int_0^\infty j(s)e^{izs}ds$, whose value at $iY$ multiplied by $Y^2$ again tends to $j'(0)\ne0$. This contradiction excludes a vanishing-energy sequence. Bounded times are covered by continuity.

For uniformity, suppose there were product launches tending in energy to $E_*$ and times $t_k\ge s_0$ with reservoir energy tending to zero. Extract a convergent subsequence of the finite initial data by compactness. Its limit is a threshold product. The currents converge on compact time intervals by continuous dependence. Their common bound makes the weighted tails uniformly small. The same proof applies to these varying currents, or continuity applies if the times stay bounded. This proves the stated uniformity.

**Consequence.** Let the uniform lower bound be $r>0$. Restrict the initial product energy excess to less than $r/2$ within the proved neighborhood, leaving at least the other half as a deficit. Then for every $s\ge s_0$,

$$
 \mathcal H(s)\le E_*-r/2,\qquad \mathcal L(s)\ge(r/120)^2.
$$

This establishes permanent protection against refactorization under the declared boundary condition. The quiet infinite lead is essential to this proof. Reversing with incoming excitations, truncating the lead, or performing a reversible change of cells does not inherit the argument. A finite lossless lead has discrete frequencies, so the interval step fails. A bare change of triangulation specifies neither this exchange nor an exported energy. No native sink, numerical basin width, attractor, or protection for the unrestricted carrier is asserted.

## 5. Removing both walls

Return to §2 with unrestricted hopping, $F_1$, and **no lead**. Give the positive species the wedge of the two normalized window indicators and use the same wedge for the negatives. In left-before-right order this is the uniform product of [P §3] with amplitude $1/b^2$ on each of $b^4$ configurations. For a deletion at zero-based position $j$ choose $e^{-i\theta_e}=(-1)^j$ and start with $p=0$. Two orders of deletion give opposite signs. Simultaneous exchange of the two species leaves this launch and $K$ invariant at the real links and negates every matter phase force. Diamond sines vanish. Uniqueness makes the fixed-link solution an active solution, and each mean charge vanishes throughout. The real initial data give even charge expectations in time.

**Two controls.** Keep every site and hopping edge. In the matched comparison remove only $V$ on the sector with one of each sign in each window, retaining both self terms and leaving every exterior diagonal unchanged. This changes an energy entry without projecting any trajectory. In the other comparison use $F_0$. The latter is free hopping on this exchange-even orbit since $\bar q=0$. Both obey the same exchange argument.

### 5.1 Escape is real

Let $P_H$ select the original occupation sector. A left exit adds a new label to a nonempty subset of $345$. For smallest label $3,4,5$ there are respectively $4,2,1$ subsets and $1,2,3$ allowed additions beyond the window. Thus there are $4+4+3=11$ exits. Reflection gives another eleven on the right. Each escaped site has just one internal predecessor, obtained by deleting the new vertex. The sign species and the depleted window distinguish the alternatives. The other three slots each have $b$ choices. Squaring the first-order escaped amplitude yields

$$
 1-\|P_H\psi(s)\|^2
 =\frac{2\cdot2\cdot11\cdot b^3}{b^4}s^2+O(s^4)
 =\frac{44}{31}s^2+O(s^4).
$$

The factors count signs, windows, exits and spectator positions. This coefficient is identical in both controls. It is a curvature coefficient in internal time, with no interpretation as a probability by itself.

### 5.2 Charge readout with every outcome retained

For sites in the original windows measure the connected array
$Z_{ij}=\langle\hat q_i\hat q_j\rangle-\langle\hat q_i\rangle\langle\hat q_j\rangle$.
Every local occupation operator acts on the whole wedge. Write $P_b=bI-\mathbf1\mathbf1^\top$ and $F=P_bG_{L_w R_w}P_b$. In either window the initial second moment of a dipole equals $S_b=2P_b/b^2$, by expanding over all ordered positions. For internal edge columns $d_f=e_u-e_v$ (facet minus parent), form $D_w$ and the **signed** degree Laplacian $H_w=D_w\operatorname{diag}((-1)^{j_f})D_w^\top$. It differs from the unsigned conductance operator in the Green solve.

**EXACT.** At launch $Z=Z'=0$ and

$$
 Z''(0)=-\frac{8}{b^4}(H_L F+F H_R),\qquad
 \operatorname{rank} Z''(0)=12 .
$$

Both controls have $Z''(0)=0$. This is a charge-only discriminator. It does not assert that exchange can never correlate the controls later.

**Derivation.** For a right edge define $B_f=i(|v\rangle\langle u|-|u\rangle\langle v|)$ lifted with opposite sign for the negative species. On the uniform right preparation $Z_0$, $B_fZ_0=-i(\hat q_u-\hat q_v)Z_0$. Its mean vanishes. In differentiating the connected charge-current array, $-iV\psi(0)$ is the only contribution overlapping the doubly orthogonal test vector. Self terms and internal hops are tangent to a product, and exits go to orthogonal occupation sectors. Differentiating both bra and ket gives

$$
 \left.\frac{d}{ds}\operatorname{cov}(\hat q_{L_w},B_R)\right|_0
 =2 S_bG_{L_w R_w}S_b D_R=\frac8{b^4}F D_R .
$$

This accounts for all factors of two. The opposite-side formula is its transposed counterpart. Charge continuity for internal hops is $\dot{\hat q}=-D_w\operatorname{diag}((-1)^{j_f})B_w$ in the Heisenberg convention. For exiting edges, differentiating against a distant charge only pairs an exit with its own predecessor, leaving the distant mean zero. No single edge touches both windows. Equivalently, in the probability acceleration the exit-only terms are identical to free hopping. In the free state each species is a two-orbital Slater determinant with projector $T_s$. The two-site determinant expansion gives $Z_{ij}=-2|(T_s)_{ij}|^2$ for distinct sites. Since $(T_0)_{ij}=(T'_0)_{ij}=0$ across the gap, that contribution is of fourth order or higher. This yields the displayed second derivative. In the matched control the doubly orthogonal electric term is absent at launch. For given real initial signs the same derivative holds with any initial transverse momentum, since the extra commutator with $\dot K$ is a single-hop term with vanishing initial cross expectation. The recurrence and even-time bounds below use $p=0$.

**Why the rank doubles at every finite length.** By [R §3.1], $F$ has rank six. Each column is a centered potential harmonic at the 24 sites away from the seven-site interface of the left window. Rows satisfy the corresponding right condition. For a single window let $M$ be the 24 interior rows of its unsigned Laplacian. These are independent by invertibility of the grounded interior block. Together with the constant row they define a six-dimensional kernel $W$. For either side, $W$ and $H_wW$ intersect trivially and $H_w$ is injective on $W$. A small integer certificate proves both. Order the window sites by cardinality then lexicographically on labels $0,\ldots,5$. Stack $M$, the all-ones row and the first six rows of $M H_w$. The determinants in the two interface orientations are

| Excluded triangular interface and all its subsimplices | Integer determinant |
|---|---:|
| $345$ | 468976866496 |
| $012$ | 2255076659904 |

If $w$ and $H_ww$ both belonged to $W$, this nonsingular stack would kill $w$. Let $U_L,U_R$ be bases of these kernels. Then $F=U_L A_0 U_R^\top$ for invertible $A_0$, and

$$
 H_L F+F H_R=[H_LU_L,\ U_L]\operatorname{diag}(A_0,A_0)[U_R,\ H_RU_R]^\top .
$$

Both outer factors have twelve independent columns. Thus the two differentiated ends give two independent six-dimensional contributions. This is a rank of the acceleration matrix, with no extra static channels. A nonsingular minor of order twelve has a nonzero leading term at order 24 in $s$. Analyticity gives rank at least twelve except at isolated times.

### 5.3 What persists in this orbit

At fixed real links the finite spectrum makes $Z(s)$ a finite trigonometric sum. Its squared Frobenius norm has positive infinite-time mean and a positive average over every fixed duration uniformly in the start time. Indeed the translated phases have compact closure on a torus. If an interval average could approach zero, a limit translate would vanish on an interval and hence everywhere by analyticity. Grouping equal frequencies, each nonzero coefficient retains its magnitude under translation, a contradiction. Compact phase recurrence also returns the state arbitrarily close to launch. Thus the instantaneous correlation has infimum zero at arbitrarily late times. This proof is for each fixed finite chain. Neither the average nor the recovery time is uniform in length.

**Certified finite separation.** Pick the largest absolute entry $a$ of the predicted second derivative, first in row and column order for ties. Each charge product has norm at most one. The finite spectral width is at most $B=48+2(N-1)$ for both interaction arms. Each slot hops to at most six neighbors, and either dipole costs at most half the resistance of a path of length $N-1$. The squared triangle inequality for two dipoles gives the stated potential bound. The free width is at most 48. Centering a generator bounds each commutator by its width times the operator norm, so the fourth derivative of a charge expectation is bounded by the fourth power of that width.

For comparison with the free arm use the largest dyadic $s\le1$ satisfying $4(B^4+48^4)s^2\le4!a$. Evenness and Taylor's theorem leave a gap of at least $a s^2/4$, half the leading difference. For the matched arm the same proof uses $2B^4$ in place of $B^4+48^4$. These are conservative internal evaluation points, chosen from a proof inequality. The peak coordinate is selected from the calculated matrix. This is not a held-out measurement.

| Cells | Peak site pair | Signed second derivative | Certified time against free arm | Bound value, rounded |
|---:|---|---:|---:|---:|
| 9 | $(5),(6,7)$ | $+5.99183\,10^{-4}$ | $2^{-20}$ | $1.36238\,10^{-16}$ |
| 12 | $(2,5),(9)$ | $-4.81043\,10^{-5}$ | $2^{-22}$ | $6.83603\,10^{-19}$ |
| 15 | $(2,5),(12)$ | $-4.00940\,10^{-6}$ | $2^{-25}$ | $8.90266\,10^{-22}$ |
| 18 | $(2,5),(15)$ | $-3.00538\,10^{-7}$ | $2^{-27}$ | $4.17080\,10^{-24}$ |

Values are rounded to six significant figures for reading only. Use the exact raw numerators, divisors, cancellation factors and reduced values in [checks.json](checks.json) for inequalities.

## 6. What can stay together without walls?

Use the integer coordinate $r(x)=\max x$ for a simplex. It records the latest vertex label, without a physical length scale. Define $M(c)$ as the minimum sum of absolute label differences over the two opposite-charge matchings at configuration $c$. Write $Q_k=\sum_{r(x)\le k}q_c(x)$. Any pairing needs at least $|Q_k|$ crossings at cut $k$. Matching sorted positives to sorted negatives attains this simultaneously, so $M(c)=\sum_k |Q_k|$.

**EXACT for all states of the unrestricted occupation model.** Put $j=D^\top Gq_c$, and let $\ell_e$ be the absolute change of label across a link. Summing $Dj=q_c$ in a prefix gives its signed net current. Weighted Cauchy–Schwarz yields

$$
 Q_k^2\le\left(\sum_{e\ {\rm crossing}\ k}\ell_e\right)
           \left(\sum_{e\ {\rm crossing}\ k} j_e^2/\ell_e\right).
$$

Only positive lengths cross. At each new maximum the lower nonempty subsets of the preceding three labels give at most $4,2,1$ edges of lengths $1,2,3$. For a fixed cut each length can appear from at most that many distinct ending levels as its length. Hence the first factor is bounded by $4\cdot1^2+2\cdot2^2+1\cdot3^2=21$. Each edge is used on exactly $\ell_e$ cuts, canceling its divisor. Integrality gives $|Q_k|\le Q_k^2$. Therefore

$$
 M(c)\le21\|j\|^2=42 J(q_c),\qquad
 \mathbb E M\le42(\mathcal H+24),\qquad
 \Pr\{M\ge d\}\le\frac{42(\mathcal H+24)}{d}\quad(d>0).
$$

The factor two reverses the quadratic half. The shift is the four hopping degree bounds, since $W$ and the transverse kinetic energy are nonnegative. The final division uses $M\ge d$ on that event. The bound is uniform in time and length for bounded launch energies. The signed launch has $W=p=0$ and $J\le12$ on its support, so $\mathcal H\le36$ for every size. The numerical bound is loose and can be vacuous on the finite examples.

**Limit of this conclusion.** Place one positive and one negative together at either end. Their total charge is zero for every separation, and a sharp basis configuration has zero hopping expectation. With the real signed links and zero momentum its instantaneous base energy is zero, independent of length. A uniform bound on energy alone cannot bound the span of both neutral centers at that energy. This example is an initial configuration, with no claim it is stationary or at the spectral bottom. The matching theorem allows partner exchange and leaves a low-energy composite binding test open.

## 7. Independent formulations and scope of verification

**Exact finite calculations.** The reduced calculation uses unsigned integer Laplacians and grounded inverse residuals. The face identity was checked on all $30^2$ dipole basis entries on each of four chains. The 30 independent site differences per window are the 31 sites less one constant. The two local determinant checks give the all-length rank certificate using [R §3.1]. Direct wedge programs use a different ground, propagate to every allowed one-hop destination and compute the probability acceleration. No discretization in time enters.

Let $x=b^2\psi(0)$ in sorted wedge order. Its nonzero entries are $\pm1$. With diagonal potential $V_d$, the exact probability acceleration times $b^4$ for real data is

$$
 2[(Kx)^2-x(K^2x)]
 =2[(Tx)^2-x(T^2x)+(Tx)(V_dx)-xT(V_dx)]
$$

entry by entry. The squares of the diagonal cancel. The direct five-cell comparison uses single-tetrahedron windows of size 15 and rational arithmetic. It is a separate geometry. The nine-cell program uses the full $3081^2=9{,}492{,}561$ space with $3081=\binom{79}{2}$. It agrees on all $31^2=961$ entries, both initial controls and escape.

**Why the modular replay proves rational equality.** Let $d$ be the common denominator of the grounded inverse. Multiplication by $d$ clears the displayed expression since the leading two cancels the electric half. $|x_c|\le1$, $\|T\|_\infty\le t=4\cdot6$ and $|V_d|\le v=2(N-1)$. Each charge product has magnitude at most one. Therefore the absolute scaled direct sum for any entry is bounded by $2\binom N2^2 d(2t^2+2tv)$. Add the largest absolute scaled target entry to bound the difference. The tests use successive distinct primes below $2^{24}$ for signed 64-bit arithmetic, skipping singular pins. Every residue agrees and their product exceeds this integer bound, so a nonzero difference is impossible. The escape check has a smaller bound since its first-order exterior amplitudes use only hopping. Modular reductions precede large sums of squares. Prime size, test lengths, the truncated path moment depth and dyadic refinements are computational controls. No modulus enters a law.

The lead check uses finite returning walks from its end. Paths of length $2r$ returning to the end stay within $r$ steps. Reflection of the first forbidden downward step subtracts $\binom{2r}{r-1}$ from $\binom{2r}{r}$, and the $r$ reverse traversals give $(-1)^r$. The finite test checks the signs and normalization of the operator only. The no-return result in §4.3 is analytic.

**Decision.** Preserve these as scoped internal results. Freeze native selection of the occupation law and external lead, unrestricted irreversible assembly and all physical extrapolations. A direct next test is to compare the unrestricted four-slot low-energy sector with separation into two neutral pairs in the same geometry, using an explicit span or dissociation threshold. A charge match alone cannot decide that test. Independent review is open. This addendum changes no prior record or optical protocol.

### Sources and dependencies

- **P** · [Correlation persistence v0.1, §§2–6](https://github.com/ud-tetra/UD/blob/cbb023e0fcad908f714fc82e2371b9b040d16488/captures/20261231T015237Z-ud-tetra-f6cb289e-cb7a-4a62-a943-40b2bfaa4da3/UD_Correlation_Persistence_v0.1.md). Active candidate, signed preparation and threshold proof.
- **R** · [Relations across disjoint windows v0.1, §§3.1, 5–6](https://github.com/ud-tetra/UD/blob/cbb023e0fcad908f714fc82e2371b9b040d16488/captures/20261231T015237Z-ud-tetra-f6cb289e-cb7a-4a62-a943-40b2bfaa4da3/relations/UD_Relations_Across_Disjoint_Windows_v0.1.md). All-length contrast rank, simplicity and product threshold.
- **C** · [SPH Coulomb correlation v0.25, §§1–3](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_COULOMB_CORRELATION_v0.25.md). Mean versus joint occupation.
- **M** · [SPH matched periodic v0.31, §1](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_MATCHED_PERIODIC_v0.31.md) and [SPH full torus v0.34, §§5, 7–8](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md). Earlier endpoint comparisons and separate finite-torus scope. No independent torus receipt is claimed.
- **D** · [SPH Constrained Dynamics v0.5, §§2, 8–9](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/ud-research-20261230/dynamics/SPH_Constrained_Dynamics_v0.5.md). Field convention. [Complex-coordinate damping audit, §§1–2](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/candidates/b-complex-coordinate-damping-audit/README.md) is a distinct finite dissipation model. The lead and its coupling are introduced here.
- **I** · [UD-INT-001 v1.0, §§1–4](https://github.com/ud-tetra/UD/blob/cbb023e0fcad908f714fc82e2371b9b040d16488/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md). Inherited parameters stay conditional. See [claim ledger](claims.csv), [replay](README.md) and [full-size certificate](full9.json).
