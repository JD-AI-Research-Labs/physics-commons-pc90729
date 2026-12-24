# Compactifying a two-dimensional circuit state without periodic gates

**Result for [PC-90729](https://github.com/OpenRSI-Foundation/physics-commons/issues/5736), Milestone 1.** On $\mathbb Z^2$ put a finite-dimensional spin space at each site and the same antiunitary $T$ on each space, with $T^2=-I$. No translation-invariant, time-reversal-invariant pure state is the image of a product state by a finite-depth circuit of uniformly bounded gate diameters. In particular this holds for $T=e^{-i\pi S^{(2)}}K$ at every half-odd-integer spin $S$.

**Finite-volume consequence.** On an $L_1$ by odd $L_2$ torus, a pure state invariant under first-direction translation and time reversal cannot be prepared from a product state by an automorphism whose forward and inverse ranges in the **first** direction are both strictly less than $L_1/4$. For a circuit it suffices to bound the sum over layers of the largest gate diameter in that direction. There is no restriction on the width of the gates in the other direction.

These statements concern exact state preparation. The separate [finite-ring argument](stitching.md) and [strip estimate](decoupling.md) address the spectral gap directly, without inferring an exact preparing circuit from a gap.

## Idea and conventions

The cylinder strategy appears in [Watanabe, Po, Vishwanath and Zaletel](https://arxiv.org/pdf/1505.04193). The one-dimensional obstruction for a pure split state is covered by [Ogata, Tachikawa and Tasaki, Theorem 4](https://arxiv.org/pdf/2004.06458). The missing step for the state specified in this milestone is to compactify even when the preparing gates and input vectors depend arbitrarily on the site. We give an exact construction. We then apply it a second time to obtain a contradiction on a finite odd-by-odd torus. This avoids any assumption about stability under changes of boundary conditions.

Use the quasi-local algebra, the norm closure of the finite tensor products of site matrix algebras with identity on the remaining sites. Automorphisms act on observables. Products of maps mean composition, $\alpha\beta(A)=\alpha(\beta(A))$. We write a preparation as $\omega=\varphi\alpha$, meaning $\omega(A)=\varphi(\alpha(A))$. If $\omega$ is pure, so is $\varphi$, and every factor of a pure product is pure. By absorbing one layer of single-site unitaries into $\alpha$, we may start with a fixed homogeneous pure product $\varphi$. None of these gates need respect a symmetry.

Use the maximum metric and circular distance in periodic coordinates. Range $b$ means that the image of each single-site algebra has support within distance $b$ of its site. We bound the inverse range as well. A circuit of layers of disjoint gates has both ranges bounded by the sum of the maximal diameters over layers. A bounded-range automorphism with bounded-range inverse is also called a quantum cellular automaton. We need only the local action of the automorphism. In particular, we will glue these actions even when the gate lists disagree.

Time reversal $\Theta$ is the conjugate-linear automorphism given locally by conjugation by the product of the $T$'s. State invariance means $\omega(\Theta A)=\overline{\omega(A)}$, or equality of the two expectations on every self-adjoint observable.

**Local determination.** If $\omega=\varphi\alpha$ and $\alpha^{-1}$ has range $b$, the restrictions of $\omega$ to all radius-$b$ balls determine the entire state. Indeed for the rank-one input projections $p_x$, $\omega(\alpha^{-1}(p_x))=1$. Any state with the same local data becomes the input product after composition with $\alpha^{-1}$. On every finite set the commuting input projections then all have expectation one, and their product has rank one on that set. The same proof works with a bound in just one coordinate using full transverse slices.

## 1. Exact disentangling on an infinite chain

**Lemma.** Let $\psi$ be a pure state on a chain of finite-dimensional cells. Suppose any two half-lines separated by a buffer of $w$ cells are independent, meaning $\psi(AC)=\psi(A)\psi(C)$ for all observables of the two half-lines. Then the state can be taken to any prescribed pure product by three layers of gates acting on at most two consecutive blocks of $w$ cells. Take $w\ge1$. No translation invariance is required.

**Splitting one block.** Write $X,B,Y$ for the left half-line, a separating block of $w$ cells, and the right half-line. The reduced density matrix on $B$ has support $K_B\subset H_B$. We claim that $K_B$ can be identified with $K_B^L\otimes K_B^R$ so the state factors across
$$
 (X,K_B^L)\ \big|\ (K_B^R,Y).                                      \tag{1}
$$
This is the factorization of a purification of a product. We give the details for infinite half-lines because no a priori Hilbert space tensor product of the two half-lines in the given representation is assumed.

In the irreducible GNS representation of the pure state, split off the finite full matrix algebra of $B$. The representation space is $H_B\otimes H$ and the remaining algebra acts by an irreducible representation $\pi$ on $H$, since its commutant there is scalar. A Schmidt decomposition of the cyclic vector across $B$ and $H$ gives a density matrix of rank $r=\dim K_B$ on $H$ for the state of $X,Y$. Hence the latter state's GNS representation is $\pi$ with multiplicity $r$. Indeed, if $\xi_1,\ldots,\xi_r$ are its orthonormal density eigenvectors with positive weights $p_i$, the vector with entries $\sqrt{p_i}\xi_i$ is cyclic for $\pi\otimes I_r$. Irreducibility and the bicommutant theorem give strong density in $\mathcal B(H)$, which can prescribe the images of these finitely many vectors arbitrarily.

By independence this same GNS representation is the tensor product of the individual GNS representations $\pi_X,\pi_Y$. Its commutant is a full matrix algebra $M_r$. The commutant of $\pi_X$ is finite dimensional because it embeds there by tensoring with the identity. It has scalar center because a central element also belongs to the bicommutant of $\pi_X$, so after tensoring it is central in $M_r$. The same holds for $Y$. Splitting off these finite matrix commutants writes the two individual representations as irreducibles $\sigma_X,\sigma_Y$ with finite multiplicities. Their tensor product is therefore an amplification of $\sigma_X\otimes\sigma_Y$, itself irreducible since its bicommutant contains both full operator factors. Taking a minimal projection in the multiplicity algebra identifies $\pi$ with $\sigma_X\otimes\sigma_Y$.

In this realization the density matrix on $H$ is $\rho_X\otimes\rho_Y$, where the two densities come from tracing out the individual finite multiplicity spaces. Indeed the normal states agree on a weakly dense algebra. If the positive eigenvalues are $a_i,b_j$ with unit eigenvectors $x_i,y_j$, a purification has the form
$$
 \sum_{i,j}\sqrt{a_i b_j}\,u_{ij}\otimes x_i\otimes y_j
$$
for an orthonormal basis $u_{ij}$ of $K_B$. Identifying $u_{ij}$ with $|i\rangle_L\otimes|j\rangle_R$ proves (1).

**All blocks at once.** Tile the line by blocks $B_j$ of length $w$, using the identification just proved for each block. This can be done simultaneously. On any finite collection of blocks the density is supported in the tensor product of their individual supports because the support projections commute and have expectation one. Restricting to these supports gives consistent local densities on the new chain of $K_{B_j}^L\otimes K_{B_j}^R$. The new state is pure, since any nontrivial convex decomposition would give one of $\psi$ by embedding the densities back into the physical blocks. The cut factorizations (1) still hold because restricting other blocks only changes observables on their own side of a cut.

It follows that the new state is a product over pairs $K_{B_j}^R\otimes K_{B_{j+1}}^L$. Indeed each cut (1) separates successive pairs, so one can separate any finite string of pair observables successively. Every pair state is pure. A unitary on that pair sends its vector to a prescribed product of two unit vectors. Use it with identity on the two other factors of the participating blocks, and extend by identity on the orthogonal complement of the two-block support space. The extended gate preserves that space. Apply the gates in two layers according to the parity of $j$. Within the support spaces their actions are on disjoint factors. A third, single-block layer takes each resulting pure block vector to the desired site product. This proves the lemma with no auxiliary sites.

## 2. A product-preserving interpolation

Let the lattice be $\mathbb Z\times Y$ where $Y$ is either $\mathbb Z$ or one point. Use $x$ for the first coordinate and $\tau_a$ for translation by $a$ in it. Suppose $\omega=\varphi\alpha$ with $\alpha$ a finite-depth circuit, and $\omega$ invariant under these translations. Let $r\ge1$ be an integer bounding the sum of maximal gate diameters over the layers of $\alpha$. Fix a positive integer $L$ and set
$$
 \alpha_j=\tau_{jL}\alpha\tau_{-jL},\qquad
 \delta=\alpha_1\alpha_0^{-1}.
$$
Then $\varphi\alpha_j=\omega$ and $\varphi\delta=\varphi$. In particular the relative circuit, of summed diameter at most $2r$, preserves the product.

Cut $\delta$ to the right half-space by retaining in each layer only gates fully supported in $x\ge0$. Denote this circuit by $\delta_+$. Its action on each site with $x<0$ is identity, and on each site with $x\ge2r$ it is that of $\delta$ by the circuit light cone. Thus $\varphi\delta_+$ has the pure input marginal at every site outside
$$
 S=\{0,\ldots,2r-1\}\times Y .
$$
A pure one-site marginal factors from everything else, by support on a rank-one projection in every finite density matrix containing that site. Hence this state is the exterior product times a pure state on $S$.

If $Y=\mathbb Z$, regard $S$ as a chain of rows indexed by $Y$. Two half-lines separated by $4r+1$ rows are independent, because under $\delta_+$ their local observables have disjoint supports in the product input. The assertion extends to the half-line algebras by norm continuity. Section 1 gives a three-layer circuit $\gamma$ on $S$ such that $\varphi\delta_+\gamma=\varphi$, with gate diameters at most $8r+1$. If $Y$ is one point, one unitary on the finite interval $S$ suffices instead.

Consequently
$$
 \beta=\delta_+\gamma\alpha_0,\qquad
 \varphi\beta=\omega.                                               \tag{2}
$$
Both $\beta$ and its inverse have range at most $b=32r$, independently of $L$, since $2r+3(8r+1)+r\le32r$. Far to the left $\beta$ equals $\alpha_0$, and far to the right it equals $\alpha_1$. More explicitly, on a single-site observable these statements hold respectively for $x<-r$ and $x\ge3r$, because $\gamma$ does not meet the support after applying $\alpha_0$ there. The same agreements for the inverse maps hold for $x<-2r$ and $x\ge4r$, by testing $\beta$ on $\alpha_j^{-1}$ of a single-site observable.

## 3. Compactifying one direction

Take any integer $L>16b$. Near the seam at $jL$ use
$$
 \beta_j=\tau_{jL}\beta\tau_{-jL}
 \quad\text{on sites in}\quad I_j=\{|x-jL|\le 3L/4\}.
$$
On overlapping intervals $I_j,I_{j+1}$, the two prescriptions agree on single-site observables because both are $\alpha_{j+1}$ there. Their inverses agree there too. Define a map on site algebras by these prescriptions and another by the inverse prescriptions.

These are mutually inverse automorphisms on the infinite lattice. In detail, the radius-$2b$ neighborhood of any site lies within a single $I_j$ by choosing the nearest seam. Images of any two site algebras commute for distinct sites at distance at most $2b$ by this common chart, and for more distant sites by disjointness. Thus the maps extend multiplicatively on finite tensor products and continuously to the quasi-local algebra. The two compositions fix every single-site observable by using a single chart for the site and its radius-$b$ image. By construction both maps are $L$-periodic as actions on observables.

Descend to $(\mathbb Z/L\mathbb Z)\times Y$ by lifting a site, applying the corresponding local rule and projecting the support back. Periodicity ensures independence of the lift. The same commutation and composition checks work downstairs because two radius-$b$ neighborhoods with centers at distance at most $2b$ lift together inside an interval of span at most $4b<L$. This gives a bounded-range automorphism $\Gamma$ with bounded-range inverse on the quotient.

Let $\omega_L=\varphi_L\Gamma$ for the homogeneous product downstairs. It is pure. Every radius-$b$ ball has exactly the marginal of $\omega$ in the corresponding lifted ball. Indeed the rule on all sites of that ball is $\beta_j$ for a common $j$, the images fit inside the lifted radius-$2b$ ball, and $\varphi\beta_j=\omega$ by (2) and translation invariance. Consequently **all** translation symmetries of $\omega$ and every uniform on-site symmetry of $\omega$, including time reversal, are inherited by $\omega_L$. The transformed state has identical ball marginals, and local determination applies to $\Gamma^{-1}$. In the antiunitary case the transformed state is $A\mapsto\overline{\omega_L(\Theta A)}$.

This construction uses periodicity of the resulting **local rules**. The original, possibly inhomogeneous gate layers have never been assumed periodic.

## 4. Kramers contradiction

Suppose a plane state as in the result exists. Apply §3 with $Y=\mathbb Z$ and sufficiently large odd $L$. The resulting infinite cylinder has a pure state invariant under time reversal and longitudinal translations. Regard it as a chain of rings of $L$ sites. The state has independence of two half-lines separated by $2b+1$ rings because it is the image of a product by $\Gamma$ of range $b$. Section 1 therefore gives an exact finite-depth circuit preparation on this chain. The proof only needs finite range along the chain, and each ring is finite.

Apply §§2–3 to the chain with $Y$ a point and a sufficiently large odd period $M$. The result is a pure time-reversal-invariant state on the finite $L$ by $M$ torus. Time reversal there is implemented by an antiunitary squaring to $(-1)^{LM}I=-I$. Invariance of a pure density matrix would preserve its one-dimensional range, but any antiunitary on a one-dimensional complex space squares to $+I$. This contradiction proves Milestone 1.

The same argument starting directly on a chain shows that no pure state invariant under translations and time reversal with one Kramers representation per cell can have exact independence across a fixed buffer. The per-cell dimension can be arbitrarily large.

## 5. A finite-volume range bound

Group an $L_1$ by odd $L_2$ torus into a ring of $L_1$ cells, each a column of $L_2$ spins. Time reversal on a column squares to $-I$. Suppose the hypothesized preparation has forward and inverse ranges at most an integer $b$ with $4b<L_1$ in the ring direction. Absorb the choice of input vectors into on-site unitaries, as before.

Lift the automorphism and its inverse from the ring to the infinite chain by copying their rules on each cell algebra with period $L_1$. This gives inverse automorphisms. Indeed, commutation for distinct cells with separation at most $2b$ and the inverse identities can all be tested within intervals of span at most $4b$, which inject into the ring. At larger separations the images commute by disjointness. As in §3, the lifted product preparation has exactly the ring marginals on every radius-$b$ interval. By local determination this pure state is invariant under translation by one cell and under time reversal. It is independent across a buffer of $2b+1$ cells. This contradicts the chain conclusion of §4 and proves the finite-volume bound.

In particular, on the even-by-odd tori of the problem, a nondegenerate ground vector has these symmetries as a state and must obey this range bound. This conclusion about the required range uses no gap estimate.
