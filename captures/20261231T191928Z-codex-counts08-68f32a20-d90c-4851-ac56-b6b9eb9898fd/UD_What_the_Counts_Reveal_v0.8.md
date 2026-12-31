# What the counts reveal about transfer

**Unified Dynamics · Observer clocks v0.8 · 31 December 2026**  
Research addendum to Observer Clocks v0.6 and One Record v0.7. Includes a reuse audit of the August coefficient ledger. Physical Promotion = 0. Constructor proofs and exact finite calculations, pending independent review.

## 1. What changed

Imagine putting a marker on each of six shared triangles. Count how many additional tetrahedra use each one. Then ask which of those tetrahedra meet at the same outside vertex. Those are different measurements. In the model below the first response records the total. The next nonzero term can distinguish how the attachments are grouped, even when every triangle still has the same count.

**EXACT under the fixed event law.** For a three-cell launch and two-cell receiver, exact attainment of the projection bound $72/75$ at finite parameter requires at least $15\cdot6=90$ contacts. At 90, it occurs if and only if the contacts form fifteen complete groups of six around distinct outside vertices. Moving just one contact to a new vertex defeats attainment at every finite parameter. One amplitude sample separates those two arrangements with an explicit error margin (§5.6). Both arrangements have the same six face counts. The reverse launch has the same threshold and its own bound $48/50$. Proof in §5.

This concerns the temporary address space of [R §4]. It permits many tetrahedra incident on one triangle. A tetrahedral mesh with disjoint interiors in three-dimensional Euclidean space has at most two tetrahedra on a face, one on each side. Two on the same side would share a neighborhood just inside a relative interior point of that triangle. The threshold construction is outside that geometric class. No observer, biological clock or laboratory apparatus has been assumed to run this law.

**DERIVED.** The same boundary size enters an accessible clock on either isolated side and a transfer limit in the enlarged model, through different operators. Which whole one divides by is essential in both calculations. The exact count audit in §2 also finds several earlier fractions with recoverable populations. Section 4 shows how far integer provenance takes a separate, unresolved representation problem.

**Reading guide.** Bracketed keys identify file, revision, section and hash in [sources.json](sources.json). The [source guide](SOURCES.md) gives readable links. [L] is v0.39, [A] is its later signed-flow amendment, [I] is UD-INT-001 v1.1. [O] and [R] are pinned development records. No inference depends on their merge. All calculations are dimensionless. Comparisons are retrospective. Earlier coefficients, spectra and the six-contact example were known. No fit or empirical test was performed.

## 2. An audit of 235 records

### 2.1 Scope and conflicting sources

[audit.csv](audit.csv) contains each original ID, all six source fields, a reuse decision, parent evidence and a calculation or limitation. It distinguishes input, historic construction, count, trace, conditional operation, formal definition, amendment and unresolved source. These are treatments in this audit. The original claim bins stand. A formal definition can be sound while the source of an input remains open.

- All 235 IDs occur in both the 723-row v0.85 file and the 738-row v0.86 portal file. The six original fields agree for 229 IDs. For G05 and G06 the expressions also change. Those two and Q35, Q136, Q137 and Q139 change status and next gate. No shared ID changes its original claim bin. [changes.json](changes.json) retains both sides. Equality of the shared fields between the two later files says nothing about the other rows.
- **OPEN.** The file named v0.86 names v0.85 as its baseline but its stored parent digest differs from the recovered v0.85 bytes. Both carry scientific revision v0.43. Keep those labels and hashes separate. This audit compares by ID and content. A verified chain requires a corrected manifest or the exact claimed parent.
- **AUTO_FREEZE on reuse.** G05 stays retired as a universal scalar. Q35 is an endpoint defect. Q136 needs a history. Q137 is conditional on its chosen coordinate. Q139 separates internal convention from physical scale. Use O14's directional $\eta_{\mathcal A}=A_0/\hbar$, with $\hbar\ne0$, in place of bare G06. No measured action follows [Site86, named IDs]. Q171–173 use [A] even where the snapshot text is unchanged. The Q14 normalization amendment in §4 is local to this addendum.
- [Old §7] supplies origin and dependency notes for 70 earlier IDs. They are historical inputs. The [38 pair comparisons](raw_pairs.json) are selected arithmetic checks, including conditional reconstructions and internal factors of expressions. Some source values are already primitive. A scope review of every row does not prove 235 independent source laws. No missing counts have been filled in by multiplying a simplified value.

### 2.2 The whole and the selection

Four labels give $4!$ orders. The six edges form three opposite-edge pairs. Assign one binary choice per pair. After designating one reference label in the eight-state fiber, the *fiber* count outside it is $\Delta=2^3-1$. Capacity is $N=4!\,2^3$. These are P01–P06, with reference selection stipulated.

| Record | Trace retained | Interpretation limit |
|---|---|---|
| C01 | $(2^3-1)/(4!\,2^3)=7/192$ | Structural normalization. A selection rule would be needed to identify seven states in the product. |
| C02 | $[4!\,2^3-(2^3-1)]/(4!\,2^3)=185/192$ | Complementary arithmetic on the same whole. |
| C03 | $(2^3-1)/[(4!\,2^3)\,4]=7/768$ | Declared per-vertex allocation. P09 also contains 768 through a branch count. |
| C04 | $\ln[(4!\,2^3)/(4!\,2^3-(2^3-1))]$ | A logarithm. A flow requires a generator and a scale. |
| C06 | $(2^3-1)/[(4!\,2^3)(3+3-1)]=7/960$ | Trace-free response dimension used as divisor. |
| C07 | $[6(2^3-1)+1]/(2^3-1)=43/7$ | Historical support expression, with alternative routes below. |
| C08 | $[(2\cdot2^3+1)6-1]/6=101/6$ | Historical burden seed. The one-edge rebate has already been applied. |

The uniform product count that selects the seven labels **in every frame** is $4!(2^3-1)/(4!\,2^3)=168/192$. Selecting them only in a specified frame gives the C01 value through a different experiment [I §5A]. Neither supplies a distribution. For C06, the three nontrivial coordinate contrasts carry the standard representation. Symmetric operators have three diagonal and three off-diagonal entries. Removing the trace leaves $2+3$ coordinates and no invariant vector under the full tetrahedral permutation action. An equivariant linear image of a scalar must be invariant, hence zero [Seat §I]. Dividing by five is legitimate bookkeeping. The choice of a nonzero response needs additional structure.

**C07, scoped NO-GO.** [Old C07, Anc, Alt §5, Review] distinguish $E\Delta+1$ from $E^2+E+1$. They agree for $E=6,\Delta=7$. If traversal means a closed edge walk on $K_4$, a six-step cover uses every edge once. Each of four odd-degree vertices needs at least one additional incidence to have even traversal degree. Each repeated edge supplies two. Eight steps suffice via $(0,1,2,3,1,0,2,3,0)$. This rules out a literal six-step closed cover under those hypotheses. It leaves the formal support identities intact.

[J §3] has another possible 43. Its seven-row stationary matrix has $4\cdot7+3\cdot5=43$ nonzero entries. Replace its constant-vector projector by the projector on $(3,3,3,3,4,4,4)$, leaving the two contrast blocks fixed. The spectrum and rank agree while all $7\cdot7=49$ entries become nonzero. The new matrix lacks uniform row sums. This tests exactly which premise supports the count. A common value cannot identify which construction the dynamics selects. C08 likewise has open corrections [Site86 Q295–297, Q324–325].

### 2.3 A recovered population in the 600-cell

**EXACT finite replay [Cells §§I–II, Rings §§II–IV, Return].** For the regular 600-cell only, construct the eight signed coordinate axes, the sixteen sign choices of $(2,2,2,2)/4$ and the even permutations of $(0,\pm2,\pm(1+\sqrt5),\pm(\sqrt5-1))/4$ with independent signs. Coordinates use integer pairs in $\mathbb Q(\sqrt5)$, with the common denominator four. The integer equation for the positive irrational component is $x^2-5=0$ with $2<x<3$. This is an input to this realization.

Join by the largest distinct inner product, compare squared integer parts with signs, and enumerate four-cliques. Each of 1,200 triangles belongs to two tetrahedra. There are 120 vertices, 720 edges and 600 cells. The 24 axis and equal-magnitude quaternions form the Hurwitz subgroup. Conjugate it by the vertices and take left and right coset partitions. The code checks group closure, five distinct conjugates and ten distinct proper colorings. One singleton color and one partner for the first remaining color give $5\cdot3$ unordered pairings per frame. These are the 150 generated cases. Exhaustion of all possible coloring schemes is outside the claim.

In each cell pair the equal coarse labels and pair the remaining vertices. On each shared face check whether the two resulting matchings retain the same pair in that face. A second test counts repeated labels on the face or, for three different labels, compares the two opposite labels. The criteria agree on every face for every case.

| ID | What is counted per case | Uncontracted record |
|---|---|---|
| Q37 | Faces with repeated labels, plus distinct labels with matching opposite labels | $(720+192)/1200=912/1200$ |
| Q38, Q42 | Faces whose two pairings disagree | $288/1200$ and count 288 |
| Q39, Q40 | Surviving transposition rings after the specified repair | $(144+288)/720=432/720$ |
| Q41 | Loss of transposition cost relative to binary transport | $[720-(144+288)]/720=288/720$ |
| Q57 | Rings splitting the two-dimensional fiber | $(144+288)/720$ |
| Q59, Q60 | Original and repaired mean return correlation | $(720\cdot0)/(720\cdot2)$ and $(288\cdot2+432\cdot0)/(720\cdot2)$ |

Every primal edge has a pentagonal link. Across each triangle the binary transport keeps its three vertices, replacing the fourth. Going around five corners exchanges the two link positions, inducing a transposition of pairings. Each repaired mismatch changes the parity once and the repaired transport preserves one pairing. The mismatch histogram over rings is 144 with none, 288 with one, 288 with two. Thus odd parity of the repair yields identity, even yields a transposition. A transposition has zero trace and identity has trace two on the pair plane. This reasoning uses the stated repair, with no claim of spontaneous switching.

A useful independent check is $3\cdot288=0\cdot144+1\cdot288+2\cdot288$. The left counts edge incidences of mismatched faces. The right counts them ring by ring. The two sets of size 288 are different types. One mismatch can touch three rings.

Q38 has the same **value** as the circuit prefactor $[2\cdot3^2]/[3(3+2)^2]=18/75$ because $288\cdot75=1200\cdot18$. One is a population fraction. The other multiplies a squared voltage response. There is no causal identification.

## 3. Which frequencies belong to which observer?

### 3.1 Orientation and full chain

For a finite downward-closed list of tetrahedra take one coordinate per nonempty simplex. Work over real amplitudes with orthonormal increasingly oriented simplex bases. $D$ lowers grade by deleting vertex $i$ with sign $(-1)^i$, starting at index zero. Vertices have zero boundary. $D^2=0$. Use $K=D-D^\top$ in accord with [A, P §§4–6]. For fixed incidence, any initial vector and no drives, $x'=Kx$ conserves $\sum x_i^2$ in the dimensionless parameter $s$. A directed stock current from a lower simplex $f$ to a higher simplex $t$ is $-2D_{ft}x_fx_t$. It enters the higher stock and leaves the lower. Gating a pair multiplies both terms. Indicator differences give cuts. Replacing indicators by the Q177 weights gives Q179 and the sum of these allocations is the original stock.

[O §2, R §2] use the opposite skew generator. Multiplication of degree $k$ by $(-1)^k$ conjugates one to the other. Multiplying that transformation by a further global minus sign fixes top grade three. Transport initial states and signed readouts too. Reversing the sign of the whole generator leaves $-K^2=D^\top D+DD^\top$ unchanged. This is why the frequency comparison survives even though signed currents need an explicit convention. In §5 the face block is called $D$ locally and the event equations are written in the [R] convention.

**EXACT.** For $z$ the characteristic variable of $K$, the table gives the full characteristic polynomial. For a nonzero factor $z^2+j$, angular frequencies use $+\sqrt j$ and the conjugate imaginary eigenvalues are $\pm i\sqrt j$. The integer $j$ is a squared frequency.

| Maximal tetrahedra [P §6.2] | Counts by grade | Characteristic polynomial |
|---|---|---|
| $0123$ | $(4,6,4,1)$ | $z(z^2+4)^7$ |
| A, $0123,0124$ | $(5,9,7,2)$ | $z(z^2+3)^4(z^2+5)^7$ |
| B, $0123,0124,0134$ | $(5,10,9,3)$ | $z(z^2+2)^2(z^2+5)^{11}$ |
| C, $0134,0234,1234$ | $(5,10,9,3)$ | $z(z^2+2)^2(z^2+5)^{11}$ |

[spectra.py](spectra.py) checks the signed characteristic determinants, then computes nullities on each separate grade of $-K^2-jI$. For example the $j=5$ multiplicity on A is $3+6+4+1$ real dimensions, hence seven conjugate pairs. All integer matrices and grade multiplicities are saved in [results.json](results.json). A whole-system positive period requires every active frequency ratio to be rational. In A, B and C the distinct positive radicands have unmatched prime exponents in the squared ratios, so a common period for the full operator is impossible [L Q174–176]. An observer can project out modes. A single oscillation still recurs.

### 3.2 A clock from a boundary count

In a coherently oriented top register with at most two tetrahedra per triangle, each exterior face remains in the incidence matrix $D_3$. Thus $M=D_3^\top D_3=4I-A_{\rm adj}$ and $t''=-Mt$. In the uniform-direction ensemble of [O §3.1], the expected transverse sign-reversal rate of a nonzero real row $u^\top$ is $\nu(u)=\sqrt{u^\top Mu/(u^\top u)}/\pi$. For the indicator row of a region, neighboring interior contributions cancel and each boundary triangle contributes one. Consequently

$$
(\pi\nu)^2=\frac{\#\text{ boundary triangles}}{\#\text{ selected tetrahedra}}.
$$

This is an ensemble statement. A constant-on-region mode requires constant internal degree there for the restricted operator. For a whole isolated side of a five-facet partition below, the indicator is an actual eigenvector. If its amplitude is nonzero, its pure reversals are spaced by $\pi/\sqrt{\lambda}$ along this history. A quiet or orthogonal signal provides no clock.

Split the five facets of the 4-simplex into $p$ and $q$ nonempty groups, $p+q=5$. Give each side its coherent boundary orientation. Within one side every pair of facets meets. The restricted matrix is $5I_p-\mathbf1\mathbf1^\top$. Exactly $pq$ faces cross the partition, one per mixed pair. For the partition in [P §6.1] the two common-mode squared frequencies are $6/3$ and $6/2$. The numerator counts the same six triangles in both. Each denominator counts a different set of cells. Neither equals the single-cell row's ensemble square $4/1$. The frequency of the balanced mediator in §5 has a separate origin.

A signed short-lag record also retains more path information than a scalar clock. For distance $d$ and $m$ shortest paths, the first off-diagonal term of $\cos(h\sqrt M)$ is $mh^{2d}/(2d)!$, since the first connecting power uses precisely $d$ negative adjacency entries. Under [O §4] the signed crossing density begins with $-mh^{2d-2}/[2\pi(2d-2)!]$ and the normalized unsigned excess for $d\ge2$ begins with $m^2h^{4d-4}/[2\cdot4^2((2d-2)!)^2]$. At distance two the path and square give $1/128$ and $4/128$ for the latter coefficient. Keep sensor orientation. This audit checks the path multiplicities and algebra, leaving the ensemble assumptions in force.

### 3.3 Roots that a reversal list can hide

On the four-cell path with top cells $0123,1234,2345,3456$, reflection parity $e=\pm1$ maps $(a,b)$ to $(a,b,eb,ea)$. The compressed operator has rows $(4,-1)$ and $(-1,4-e)$. With $T_e=4+(4-e)$ and $D_e=4(4-e)-(-1)^2$, the four frequencies are

$$
\omega_{e,\pm}=+\sqrt{\frac{T_e\pm\sqrt{T_e^2-4D_e}}{2}}.
$$

The integer polynomials are $x^2-7x+11$ and $x^2-9x+19$. Squared-frequency branches are isolated in $(2,3),(4,5)$ for even parity and $(3,4),(5,6)$ for odd parity. The shared discriminant value five has two traces and two determinants. For the [R §2.4] launch the first four Krylov columns have determinant $-16$, and all four coordinate tests have determinant $1$. This checks exact mode visibility, without a noise claim.

[R §2.3] supplies a six-cell prism whose signed top Gram has eigenpairs $(1,\mathbf1)$ and $(4,z)$ for $z=(1,1,-1,-1,0,0)$. The designed signal $\mathbf1\sin s+(1/4)z\sin(2s)$ has the same oriented zeros at each cell as $\sin s$, since $1+(2/4)z_i\cos s$ stays positive. Thus exact eigenvalues do not make a list of ticks a complete amplitude record.

## 4. Retained operators and scope of integer recovery

### 4.1 Child sums and the selected root

**EXACT conditional reconstruction [Star §II, Parent §§I–II].** Start with four equal child cells and real zero-sum outer registers. Use unit costs, centered local burdens and the minimum-norm internal phase lift. These explicit assumptions make this a reproducible realization of the block values. They do not identify every historical fine coordinate.

Let $F$ have columns $e_i-e_j$ for six edges on the four labels. Then $FF^\top=4I-\mathbf1\mathbf1^\top$. Outer flux $x$ with zero sum requires $Fy=-x$. The choice $y=-F^\top x/4$ satisfies it and is orthogonal to every circulation. Each outer face is charged once and each interior face twice. For outer burden $z$ with zero sum, append a central zero and center each four-node child separately. Each outer node is in three children, and the child missing $i$ has sum $-z_i$. Thus the two quadratic coefficients are

$$
a=\frac{4^2+2\cdot4}{4^2}=\frac{24}{16},\qquad
b=\frac{3\cdot4-1}{4}=\frac{11}{4}.
$$

The phase circulation and the burden vertical $(1,1,1,1,-4)$ have zero retained cross terms under these choices. In an orthonormal retained channel take $q'=bm,\ m'=-aq$ with arbitrary initial pair and no external drive. It conserves $a q^2+b m^2$. The common factor $1/2$ in the Hamiltonian cancels against differentiating a square. The angular frequency satisfies the integer pencil $64\omega^2-264=0$ and uses the positive branch. Its source expression is $+\sqrt{(24\cdot11)/(16\cdot4)}$. Q12 uses $(11\cdot16)/(4\cdot24)$ and Q132's $c^2$ uses $+\sqrt{(24\cdot4)/(16\cdot11)}$. The separate quoted Q04–05 inputs give $(3\cdot11)/(2\cdot4)$ for $\omega^2$. Cross products verify equality. A local dimensionless phase return is $2\pi/\omega$. [Retire] blocks assigning this frequency to a different event generator without an intertwining law.

Three more square-root sources illustrate the limits of reuse.

- Q28–29 match a shell second moment $(2+8)I$ to an edge frame $2I$. The positive scale is $\sqrt{(2+8)/2}$ [Shell §C, Edge §III]. Six axes and twelve face diagonals realize the assumed shell. The primitive direction list remains open.
- Q73 inserts the three-cycle character magnitude $1/2$ into $2\sqrt{1+(1/2)^2}$ [L Q61–73]. This is a conditional proxy and has no inferred oscillation.
- Q106 uses the positive square root of $12L^2/[4(6L^3)^2]$, for positive integer side count $L$ and a common nonzero exchange variance [Block]. The cut and the single-cell degree supply different factors. This is a ratio of RMS scales.

### 4.2 Boundary metric and a restricted answer to Q15

Use [Star §I] for $B_c=N/3$ and [Map §I, Gate] for the unresolved coordinate issue. In the following candidate chart the column $u=(x,y,z)$ is mapped to the outer nodes by $R$, with central coordinate zero.

$$
N=\begin{pmatrix}0&0&0\\-1&1&-2\\1&-2&1\end{pmatrix},\quad
R=\begin{pmatrix}1&0&0\\0&-1&0\\0&0&1\\-1&1&-1\end{pmatrix},\quad
G=R^\top R=\begin{pmatrix}2&-1&1\\-1&2&-1\\1&-1&2\end{pmatrix}.
$$

$R$ uses signed independent coordinates on the sum-zero hyperplane. This choice is a declared hypothesis. It was assessed with earlier targets known. With $S=N^\top N/3^2$, the polynomial of $N^\top N-9xG$ is $4(-9x)(1-9x)(3-9x)$. Direct multiplication confirms eigenvectors $(-3,-1,1),(0,1,1),(0,-1,1)$ with $G$-norms squared $12,2,6$. In the ordinary metric the last factor instead contains $11-9x$. The first vector is killed by $N$ and remains blind in every positive-definite metric [Null §§I–II].

**Inverse consistency check only.** Put the three vectors as columns of $V$. [Modes §2] gives their orthogonality and squared lengths. These extra inputs determine a unique Gram matrix in the stated coordinates via $V^\top G V=\operatorname{diag}(12,2,6)$ because $\det V=-6$. Its reconstruction with adjugates has denominator $(-6)^2$. It agrees with $R^\top R$. It does not confirm the chart independently. For example adding $(Gv_0)(Gv_0)^\top$ to the metric, with $v_0$ the blind vector, preserves all three eigenvalues and changes the blind norm [Limit]. The independent primitive gate [Gate, Search] stays open.

Centering $(0,1,3)/9$ over three directions gives $(-4,-1,5)/(3\cdot9)$. Hence Q10 is $[(-4)^2+(-1)^2+5^2]/(3\cdot9)^2=42/729$ and Q16 is $42/(729\cdot5)$. These are total anisotropy and mean over response coordinates, respectively.

**New conditional result.** Assume an isometric integral embedding of this particular retained Gram lattice into the standard four-node, unit-weight, zero-sum integer lattice, carrying the node permutation action. The actual historical embedding is unknown. All such embeddings give the same two squared sector norms. To see this, each column must have squared length two, hence is an ordered difference of two unit vectors. There are $4\cdot3$ choices before imposing the off-diagonal products. Enumerating the triples with products $-1,+1,-1$ gives precisely the signed global copies $\pm P R$ for the $4!$ row permutations $P$. [retained.py](retained.py) checks the sets, including cardinality 48.

For this $R$ the rows of $N$ are zero, node four minus three, and node two minus four, against the image of $R$. Write the corresponding row map as $B$ so $BR=N$. Let $H$ have the four rows $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. $H/2$ gives the orthonormal tetrahedral frame [Map]. Put $Z=BH$. The traceless operator is

$$
T=\frac{3Z^\top Z-\operatorname{tr}(Z^\top Z)I}{3(3\cdot2)^2}
=\frac1{108}\begin{pmatrix}-4&0&-12\\0&-4&-12\\-12&-12&8\end{pmatrix}.
$$

Diagonal contrasts and the symmetric off-diagonal entries are the two- and three-dimensional components [Split §§II–IV]. Their squared Frobenius norms are $[(-4)^2+(-4)^2+8^2]/108^2=96/11664$ and $4\cdot12^2/108^2=576/11664$. The sum has the Q10 value by cross multiplication. A separate character-projector sum over 24 permutations and an enumeration of all 48 ordered difference pairs check these numbers.

**NO-GO without the extra restriction.** The rational reflection $L=I-2uu^\top/(u^\top u)$ for $u=(1,1,1,-3)$ preserves the hyperplane. Replace $R,B$ by $LR,BL^\top$. The Gram matrix and $N$ remain unchanged. The induced action in the retained coordinates changes. In the same physical-node reference frame the two normalized powers now have numerators 5529600 and 8404992 over $[3(3\cdot2\cdot12)^2]^2$, where $12=u^\top u$. The total agrees but the split differs. This changes the proposed identification with labeled nodes. A coordinate change transporting all objects together cannot change invariant powers. Integer storage is a reporting rule. It supplies no evidence that this lattice realizes the historical nodes. Keep general Q15 **OPEN** pending the original fine-to-parent map, weights and labeled coupling or equivalent independent evidence.

### 4.3 A factor of two that changes admissibility

**Versioned clarification Q14-D and Q14-H.** [L Q14, Direct §VII] write $Q_A=\operatorname{diag}(-2,1,1)/3$ and $\kappa=W_A-W_B$ for $W_B=W_C$. [Half §§1, 3–5] uses half the perturbation in the Hessian. In $K_q=aI+h\kappa Q_A$, $a=3/2$ and $h$ is positive. The longitudinal eigenvalue is $a-2h\kappa/3$. Both transverse eigenvalues equal $a+h\kappa/3$. Positivity of both gives the following separate tests.

| Source law | Strict positivity interval | At $\kappa=3$, first eigenvalue |
|---|---|---|
| Direct $h=1$ | $-(3\cdot3)/2<\kappa<(3\cdot3)/(2\cdot2)$ | $-3/6$ |
| Phase 6 $h=1/2$ | $-(3\cdot3\cdot2)/2<\kappa<(3\cdot3\cdot2)/(2\cdot2)$ | $6/12$ |

Each boundary has a zero eigenvalue. $\kappa=3$ is an algebraic separating input. No nonzero contrast is inferred for the equal-weight star. Equivalence would require an explicit rescaling of the source itself. Reuse of the unqualified direct interval in the half-Hessian branch is frozen.

### 4.4 Separate event and jump registers

On the ten edges of five vertices let $N_E$ be unsigned vertex-edge incidence. The adjacency is $N_E^\top N_E-2I$ with degree six. Its Laplacian is $8I-N_E^\top N_E$. The identity $N_EN_E^\top=3I+\mathbf1\mathbf1^\top$ gives Laplacian eigenvalues $0,5,8$ with multiplicities $1,4,5$, respectively. They are relaxation eigenvalues in this use. No automatic square root is appropriate.

For $P$ the orthogonal projection onto $\ker N_E$, count complementary triangle incidences on B and C of §3.1 in lexicographic edge order. The diagonal lists are $(0,1,1,1,1,1,1,2,2,2)$ and $(2,2,1,1,1,1,1,1,1,0)$. Both sums equal $3\cdot4$. Project on both sides with $P$. Each restricted spectrum is $(2,3,3,5,5)/3$. The matrices differ. Averaging the two lists over $5!$ permutations yields $288/(2\cdot120)$ per edge. Thus an orbit average and a fixed-event response retain different information [Line, Fix, Event, Gain].

Under the uniform-edge null of [Jump, Rate], directed transitions number $10\cdot6$. Their projected increment outer products sum to $2\cdot8 P$. The covariance per jump is $(16/60)P$, $q_E=16/(60\cdot8)$, and the decay is $8/6$ per chosen unit-rate parameter. Each projected edge has length squared $5/10$. Over all ten initial edges the covariance is $P/10$. Neither quantity fixes a reversible phase frequency. Q133 and Q134 retain their conditional status under the retired frequency premise [Kahler, Retire]. In particular a coefficient $5\omega/6$ under that premise is not a derivation of G05.

## 5. A sharp finite transfer result

### 5.1 Two meanings of the same ceiling

The circuit of [O §§5.1–5.3] has two voltage variables $P,Q$ with storage weights 3 and 2. The initially unexcited branch currents are $j,m$. For fixed positive gains $\alpha,\beta$ the equations are

$$
3P'=-j-3m,\quad 2Q'=j-2m,\quad
j'=6\alpha^2(P-Q),\quad m'=\beta^2(3P+2Q).
$$

They conserve $3P^2+2Q^2+j^2/(6\alpha^2)+m^2/\beta^2$. The difference $P-Q$ and weighted sum $3P+2Q$ have angular frequencies $\alpha\sqrt5$ and $\beta\sqrt5$. Their coordinate determinant is $2+3$. Launch the first capacitor alone at unit voltage. Then $Q=3[\cos(\beta\sqrt5 s)-\cos(\alpha\sqrt5 s)]/(3+2)$. Reverse the launch and the response multiplier becomes $2/(3+2)$. At balance the cosines agree. The designed intervention $\alpha=1,\beta=1/2$ reaches opposite extrema at $s=2\pi/\sqrt5$. Original signed branch works, in units of the donor's initial energy, are then $(96-24)/75$ and $(64-16)/50$ for the two launch directions. Direct integration in [transfer.py](transfer.py) also checks the opposite gain change. This is an ideal circuit calculation.

Now leave every gain at unity, change the carrier, and use the support equations of [R §4.2]. In this second experiment the receiver is a projection. A full transfer of the initial norm is not implied by reaching its bound.

### 5.2 Fixed enlarged register

**Domain.** The five core tetrahedra are the ordered facets of 01234. Split their signed entries in $w=-\partial[01234]$ into a $p$-entry chain $U$ and a $q$-entry chain $-V$, with $p+q=5$ and both nonempty. For the original example $U=(0,0,-1,1,-1)$ and $V=(1,-1,0,0,0)$ in lexicographic order. Allow any finite number of additional distinct tetrahedra, each with at least one vertex outside the five. Include a single event column $w$, extended by zeros. It is an address coordinate as in [T, R], with no physical four-volume assumption. Use all triangles exactly once, open faces retained, no switching, sources or other mediators. This permits nonmanifold incidence.

**Evolution.** Write $D$ for the combined triangle-by-tetrahedron boundary, $Z$ for face amplitudes, $t$ for tetrahedral amplitudes and $c$ for the event scalar. The Euclidean unit-weight law

$$
Z'=-Dt,\quad t'=D^\top Z-wc,\quad c'=w^\top t,\qquad (Z,t,c)(0)=(0,U,0)
$$

has real entries and conserves $\|Z\|^2+\|t\|^2+c^2=p$. This is a donor-only experiment. The matched initial state of [T] differs. The top equation is $t''=-Ht$ with $H=D^\top D+ww^\top$ and zero initial derivative. Define
$g=V^\top t$, $b_V=g/q$ and $\eta=q b_V^2/p$. The latter is a fraction of the initial squared norm seen along $V$, distinct from total stock at the receiving coordinates.

**Decomposition.** Put $Y=DU=DV$ by $Dw=0$. Each mixed pair of core facets contributes one triangle and all like-side incidences cancel. Thus $B=\|Y\|^2=pq$. Core deletion signs give $D_0^\top D_0=5I-ww^\top$ on the five core slots. Let $E$ be $D_{\rm ext}^\top Y$ padded with core zeros. Each exterior tetrahedron can touch at most one triangle of $Y$, so $r=\|E\|^2$ counts contacts. A contact is one additional tetrahedron meeting one of these triangles. There may be other exterior tetrahedra.

$$
X=(qU+pV)/5,\quad U=X+pw/5,\quad V=X-qw/5,\quad
Hw=5w,\quad HX=5X+E,\quad DX=Y .
$$

Indeed $D^\top Y=qU+pV+E$. Orthogonality gives $\|X\|^2=(q^2p+p^2q)/5^2$. With $F_X=X^\top\cos(s\sqrt H)X/\|X\|^2$ and $c_5=\cos(\sqrt5s)$, the spectral theorem makes $F_X$ a convex combination of cosines. Consequently

$$
 b_V=\frac{p}{p+q}(F_X-c_5),\qquad
 \eta\le\frac{q\,p^2[1-(-1)]^2}{p(p+q)^2}.
$$

For $(p,q)=(3,2)$ this is $72/75$, and for $(2,3)$ it is $48/50$. This equality of bounds shares a projection algebra with the circuit. It establishes no equivalence of the two generators or physical observables.

### 5.3 What the fourth and sixth derivatives measure

**EXACT.** At zero, $g=g''=0$ and all odd derivatives vanish. Since $HU=5U+E$ and $HV=5V+E$,

$$
g^{(4)}(0)=(HV)^\top HU=r,\qquad
g^{(6)}(0)=-(HV)^\top H(HU)=-[2\cdot5r+\|DE\|^2].
$$

Here $E$ is orthogonal to $w$, and $E^\top HE=\|DE\|^2$. The first two coefficients of $b_V$ therefore have respective denominators $q\,4!$ and $q\,6!$. At $r=0$ the launched vector itself is a 5-eigenvector and $g$ stays zero.

For $f$ in the boundary let $n_f$ count its exterior contacts. Every such contact is $f$ joined to one new vertex $a$. Call the chosen triangles at that vertex $S_a$. The component of $DE$ on a base triangle is $n_fY_f$. The side triangles at $a$ have coefficients of magnitude one along edges with one incident chosen base face. They cancel where both faces are chosen because $\partial Y=0$. Each base edge present is incident to exactly two boundary faces, since a triple of facets with two colors has either zero or two mixed pairs. Distinct apices have distinct side triangles. Let $C$ count these uncancelled side incidences. Then

$$
\begin{aligned}
\|DE\|^2&=\sum_f n_f^2+C,\\
\mathcal D&=B[-g^{(6)}(0)-2\cdot5g^{(4)}(0)]-[g^{(4)}(0)]^2\\
&=\sum_{f<f'}(n_f-n_{f'})^2+BC\ \ge0 .
\end{aligned}
$$

The boundary triangles are connected by common edges. Their mixed-pair labels form a $p$ by $q$ grid, and sharing one index gives an adjacent pair. Therefore zero cut at an apex means either no triangle or every triangle is chosen. **The defect vanishes exactly for a union of complete cones**, one complete set of $B$ triangles per contacting outside vertex. Other tetrahedra with zero contact are unrestricted. Even exact fourth and sixth derivatives need not reveal the individual face counts or the entire exterior. They do determine whether the contacts have this particular structure. No robustness claim for a noisy estimate follows.

### 5.4 The threshold theorem

**EXACT under §5.2.** Finite attainment requires $r\ge(20-5)B$. At $r=15B$ attainment is equivalent to $\mathcal D=0$. When it occurs, the first attaining parameter is $\pi/\sqrt5$.

**Proof.** Attainment requires every cosine carrying positive weight in $F_X$ to be at the same extremum, opposite to $c_5$. Thus $s=k\pi/\sqrt5$, $k$ a positive integer. Each supported squared frequency satisfies $\lambda=5 n_\lambda^2/k^2$ for an integer $n_\lambda\ge0$ of opposite parity to $k$. The characteristic polynomial of $H$ is monic integral. A rational root is integral, since in lowest terms its denominator must divide the leading coefficient. This primitive-pair test is used only for divisibility. The original pair remains $(5 n_\lambda^2,k^2)$. From $k^2\mid 5n_\lambda^2$ each prime exponent of $k$ is at most its exponent in $n_\lambda$, as the factor 5 contributes at most one. Thus $k\mid n_\lambda$. Even $k$ is impossible and every positive supported $\lambda$ is of the form $5(2j)^2$ for $j\ge1$. In particular the least allowed positive value is 20.

To count how many contacts this requires, move to the face operator $L=DD^\top$. Because $DH=LD$ and $Y=DX$, the spectral support of $Y$ under $L$ is contained in that of $X$ under $H$. Its zero component vanishes since $Y$ is in the image of $D$. Hence

$$
20B\le Y^\top LY=\|D^\top Y\|^2=q^2p+p^2q+r=5B+r.
$$

At equality every active face eigenvalue equals 20. Now $LY=5Y+DE$, so $DE=15Y$. This forces $\mathcal D=0$. Conversely fifteen complete cones give $DE=15Y$, hence $LY=20Y$ and $H^2 X=20HX$. The only possible frequencies of $X$ are zero and $\sqrt{20}$. At $s=\pi/\sqrt5$ both cosine factors are $+1$ and $c_5=-1$. No earlier positive $s$ puts $c_5$ at an extremum. This proves both directions. The argument strengthens the $r\le6$ obstruction of [R §4.4] without replacing its hypotheses.

**Equal-count control.** For $(3,2)$ use the six triangles $013,014,023,024,123,124$. Join every triangle to each apex 5 through 19. Move only the final 124 contact from apex 19 to apex 20. Both configurations retain 15 contacts on every base. The interrupted cone has three cut edges and the single triangle at the new apex has three more. The table shows exact derivatives of $g$, before the $q=2$ normalization.

| Exterior | $g^{(4)}(0)$ | $g^{(6)}(0)$ | $\mathcal D$ | Finite attainment |
|---|---:|---:|---:|---|
| Empty | 0 | 0 | 0 | No response |
| One complete group | 6 | −66 | 0 | No, arbitrarily close |
| Six separate apices | 6 | −84 | 108 | No |
| Fifteen complete groups | 90 | −2250 | 0 | Yes |
| Same face counts, one moved | 90 | −2256 | 36 | No |

Independently, [transfer.py](transfer.py) differentiates the first-order signed equations and counts side cuts. Of $2^{2\cdot6}=4096$ subsets on two possible apices, exactly four have zero defect. These are the empty set, either one complete group, and both. [spectra.py](spectra.py) also tests all $2^5-2$ nontrivial labeled partitions. The one-versus-four case uses four boundary faces and has threshold $15\cdot4=60$. These are finite checks of the proof, not independent review.

### 5.5 The complete-cone family

For $m$ complete cones, $DE=mY$, so $H^2X=(5+m)HX$. Because $X^\top HX=5\|X\|^2$, the two spectral weights are fixed:

$$
F_X(s)=\frac{m+5\cos(\sqrt{5+m}\,s)}{5+m}.
$$

For $m>0$ the constant component forces $c_5=-1$ at equality. Section 5.4 now gives an exact classification.

- If $5+m=5(2j)^2$ for positive integer $j$, the bound is reached at $\pi/\sqrt5$.
- If $5+m=5(2j+1)^2$, the two oscillations have a common period and incompatible parity. The continuous function on one period has a maximum strictly below the bound.
- Otherwise $\sqrt{(5+m)/5}$ is irrational by the prime-exponent argument. At odd multiples of $\pi/\sqrt5$ the first oscillator is fixed at $-1$. The other phase approaches multiples of $2\pi$ arbitrarily closely. Indeed the fractional parts of an irrational rotation are dense. To see this, among $n+1$ multiples two lie in one of $n$ equal bins. Their positive index difference gives a nonzero forward step within $1/n$ of zero on the circle in either direction. Successive copies cover the circle to that tolerance, also from a fixed initial offset. Apply this to the ratio with the half-step offset. The supremum equals the bound but is never attained.

For general attachments above the threshold, contact count alone gives no such sufficiency. Nothing here predicts that adding contacts is preferred, stable under growth, or physically accessible.

### 5.6 One exact sample can separate the two named arrangements

**DERIVED, protocol design.** Keep the two explicit 90-contact configurations of §5.4, the launch $U$, unit gains, the signed unnormalized readout $g=V^\top t$, a known initial origin and a synchronized sample at $s=1$. Assume the only observation error is additive and has magnitude at most $1/2^{10}$. Among these two hypotheses alone, a reading above $803/2^9$ selects the fifteen intact cones. A reading below it selects the specified moved contact. Equality, a signal outside both permitted intervals, unbounded timing or launch error, or a third possible geometry requires abstention. The threshold is a designed dyadic separator chosen after calculating both responses. It is neither a fitted physical law nor a blind validation.

**Certificate.** Each tetrahedron has four faces, and the maximum number of incidents on a face in these two lists is $2+15=17$. Cauchy–Schwarz on each row gives $\|D\|_2^2\le4\cdot17$. The event direction lies in the kernel of $D$, so $\|H\|_2\le\max(4\cdot17,5)$. For $j=0,\ldots,18$ form the integer moments $M_j=V^\top H^jU$. Keep the common denominator $W=38!$ by using the Taylor polynomial through degree 37 including its vanishing odd terms. Write

$$
A=\sum_{j=0}^{18}(-1)^j M_j\,\frac{38!}{(2j)!},\qquad
E_* = 3(4\cdot17)^{19}.
$$

Taylor's theorem on each scalar cosine and the spectral theorem give $|Wg(1)-A|\le E_*$ since $\|U\|\|V\|=\sqrt{3\cdot2}<3$. [sample.py](sample.py) computes both sets of moments. For the intact case a second calculation gives $M_j=6(20^{j-1}-5^{j-1})$ for $j\ge1$. With $A_i,A_m$ the intact and moved sums respectively, the verified inequalities are

$$
\frac{A_m+E_*}{W}+\frac{1}{2^{10}}
<\frac{803}{2^9}<
\frac{A_i-E_*}{W}-\frac{1}{2^{10}}.
$$

The complete admissible intervals use the corresponding lower and upper bounds expanded by the specified additive radius. At the next larger dyadic radius $1/2^9$ the exact response separation is strictly less than twice that radius, so even a perfect choice of threshold cannot guarantee classification under that worst-case error. Both claims are integer comparisons. The record in [results.json](results.json) includes the moments, both sums and the error numerator. This does not certify physical clock synchronization, timing tolerances or instrument accuracy.

**Joint error budget.** There is also a sufficient tolerance for a single small timing offset $\tau$, launch multiplier $1+\epsilon$ on $U$ only, and additive error $e$. By linearity the reading is $(1+\epsilon)g(1+\tau)+e$. Conservation gives $|g|\le\sqrt{pq}=\sqrt6<3$. Also $g'=Y^\top Z+qc$, so $|g'|\le\sqrt{p(B+q^2)}=\sqrt{30}<6$. The deviation from $g(1)$ is bounded by $3|\epsilon|+6|\tau|+|e|$. For example, $|\epsilon|,|\tau|\le1/2^{14}$ and $|e|\le1/2^{12}$ cost at most $(3+6+4)/2^{14}$, strictly inside $1/2^{10}$. These are sufficient dimensionless design tolerances. The gains of the evolution operator remain fixed.

## 6. Reopening tests

The exact detector uses amplitude and two specified histories. A list of zero crossings alone supplies no such sample. The next test is separation against other arrangements with the same base counts.

For Q15 the missing evidence is the independent labeled fine-basis map. For the snapshot discrepancy it is the named parent bytes or a custodian correction. For any physical reading it is a separately calibrated, predeclared observation map and a held-out comparison. No physical gap is promoted by this addendum.

