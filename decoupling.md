# From a finite-torus gap to decoupling of complete strips

The following reduction uses two specific propositions of an external preprint. The [exact circuit obstruction](proof.md) and its [robust version](robust.md) are independent of this input.

**Strip lemma.** Fix the interaction, spin, aspect bound $c$ of [PC-90729](https://github.com/OpenRSI-Foundation/physics-commons/issues/5736) and a number $\Delta_0>0$. Write $L=L_1$, $W=L_2$, with $L,W>2R$ and $W\le cL$. Suppose the full torus gap is at least $\Delta_0$, and let $\rho$ be its unique ground-state density matrix. For a strip $S$ of any consecutive columns, including every site in those columns, let $F$ be any set of sites whose horizontal circular distance to $S$ is at least $a L$ for some fixed $a>0$. Then for every fixed positive integer $k$,
$$
  \tfrac12\Vert\rho_{SF}-\rho_S\otimes\rho_F\Vert_1
      \le C_{a,k} L^{-k}.                                            \tag{D}
$$
This holds for all sufficiently large $L$, uniformly in $W,S,F$. In particular $F$ may be a union of several strips with no separation required **between** them. A lower bound $\lfloor L/40\rfloor$ suffices by taking, for example, $a=1/41$ for large $L$. No symmetry is needed in this lemma.

## External input

We use OpenAI, [*A two-dimensional area law from a global spectral gap*, September 24, 2026](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/paper.pdf), specifically (1.1) and the spectral hypothesis on p. 3, Definition 9.3 on p. 66, Proposition 9.6 on p. 69 and Proposition 10.2 on p. 74. These are preprint results used as external lemmas. We do not infer (D) from the entropy area law alone. The following spells out the hypotheses and the geometric reduction.

AxiomMath's Lean development also states and proves both inputs. See the [definitions of the two bounds](https://github.com/AxiomMath/AreaLaw2D/blob/7768136b2e90d736e5de25a6d857b2ea4fdea7b2/OpenAI/Statements.lean#L279-L380) and their complex-field declarations [AreaLaw.Scanner.prop_9_6](https://github.com/AxiomMath/AreaLaw2D/blob/7768136b2e90d736e5de25a6d857b2ea4fdea7b2/AreaLaw/S09_Scanner.lean#L42-L44) and [amplification_complex](https://github.com/AxiomMath/AreaLaw2D/blob/7768136b2e90d736e5de25a6d857b2ea4fdea7b2/AreaLaw/S10_Amplification.lean#L424-L425). We checked the statements against this application. The formalization concerns the external lemmas. We have not rebuilt it or formalized the present argument.

## Folding the torus into a rectangle

Take $S$ nonempty and proper, since the remaining cases are trivial. Write its column interval as $s,s+1,\ldots,s+m-1$ modulo $L$. Fold the horizontal circle about its center $z=s+(m-1)/2$. More precisely set
$$
 f(x)=d_L(x,z)-\delta,\qquad
 \delta=\begin{cases}0&m\text{ odd},\\1/2&m\text{ even},\end{cases}
 \qquad g(y)=d_W(y,0),
$$
where $d_N$ is ordinary shortest distance on the circle of circumference $N$, allowing half-integer centers. Each map has as image a full integer interval starting at zero, is 1-Lipschitz and has fibers of size at most two. Thus $\pi(x,y)=(f(x),g(y))$ maps the torus onto an induced rectangular square-grid domain $\Lambda$.

The original strip is the full inverse image of the rectangle $X$ of folded columns $0\le u\le \lfloor (m-1)/2\rfloor$. For any site outside the strip,
$$
 d_\Lambda(\pi(x,y),X)= f(x)-\lfloor(m-1)/2\rfloor
          = d_L(x,\{s,\ldots,s+m-1\}).
$$
Indeed, in either direction from the center the final site in the strip is at distance $(m-1)/2$. In particular the fold keeps **all** of $\pi(F)$ far from $X$.

Group all spins of a fiber into one site. Pad to four spins per site, independently pinning each added spin to a fixed unit vector by an on-site orthogonal projection onto its complement. This preserves the ground state up to regrouping and tensoring with pure factors. The new gap is at least $\min(\Delta_0,1)$, and $q=(2S_{\rm spin}+1)^4$ is fixed, where $S_{\rm spin}$ denotes the spin magnitude.

Assign each translated interaction the image of its whole defining box, even if some tensor factors act trivially. This image has graph diameter at most $4R$, since any two points in the box differ by at most $2R$ along each axis and the folded rectangle has Manhattan graph distance. Terms assigned to a common support can be combined. Indeed, each folded site has at most four preimages and each physical site is in at most $(2R+1)^2$ defining boxes. Thus a uniform term-norm bound after combining is $4(2R+1)^2\Vert h_0\Vert+4$. This verifies (1.1) and the spectral hypothesis with fixed parameters and range bound $\max(1,4R)$.

## Checking both collar estimates

Fix $D_0>2\max(1,4R)+10$. Use the whole domain as the set $A=\Lambda$ in the preprint. Its cut-endpoint set $Z$ is empty, with distance to it infinite as specified in §3.2, p. 12. Take $s_0=\lceil(c+2)L\rceil$ and $n=\lceil(C_{\rm tpl}+1)(s_0+1)\rceil$, where $C_{\rm tpl}$ is the fixed sufficiently large constant in Definition 9.3. In the ambient lattice take the template $T=X$. This is one sampled axis-parallel rectangle, using an outward extension of $1/4$ on each side before sampling to include strips of a single row or column. Its continuous sup-norm diameter is less than $s_0$. The sampled diameter is at most $n$, $n\ge C_{\rm tpl}(s_0+1)$, and $\operatorname{dist}_\infty(T,Z)>4D_0s_0$. In particular it satisfies the separation requirement regardless of contact with the box boundary.

Write $\epsilon=10^{-5}$, $\ell=\lfloor n^{1-\epsilon}\rfloor$ (the preprint's collar variable $L$), and $S_0=\Lambda\cap (T+[-\ell,\ell]^2_{\mathbb Z})$. Since $n$ is proportional to the physical length $L$, we have $\ell\le s_0$ eventually. Proposition 9.6 gives for the padded ground state
$$
     I(X:\Lambda\setminus S_0)\le C n^{1-\epsilon}.
$$
Here $I$ denotes quantum mutual information with natural logarithms. We have $|S_0|=O(n^2)$ and $X,S_0,S_0\setminus X$ each have at most $O(n)$ crossing edges, directly from the rectangles. These are precisely the size, cut and information hypotheses of Proposition 10.2. Choose $p=10^6$ and $\alpha=p/(p+1)>1-10^{-6}$ in (10.1). With $M=2k$, (10.16)–(10.17) supply a radius $r\le C_M n^{(1-\epsilon)/\alpha}$. Both $1-\epsilon$ and $(1-\epsilon)/\alpha$ are strictly below $\beta=1-2\cdot10^{-6}<1$, giving
$$
 \ell+2r=o(n^\beta),\qquad I(X:J)\le C_M n^{-M}
       \quad\text{for every }J\subseteq\Lambda\setminus N_{2r}(S_0).
$$
The neighborhood uses graph distance. Since $X$ spans the full folded height, $S_0$ extends only $\ell$ columns beyond it. Thus the enlarged region stays within horizontal distance $\ell+2r=o(L)$ of $X$, uniformly. We can take $J=\pi(F)$. Discard the padding and any other spins in the fibers of $J$ that are not in $F$. Data processing gives $I_\rho(S:F)\le C_M n^{-M}$. Quantum Pinsker's inequality in natural units gives the left side of (D) at most $\sqrt{I_\rho(S:F)/2}$, as claimed.

Only the spectral gap of the full Hamiltonian enters the argument. Folding simply regroups the physical spins and adds independently pinned spins.

**A slightly wider uniform range.** The same conclusion holds if $W\le cL^{1+10^{-6}}$. Take $s_0=\lceil(c+2)L^{1+10^{-6}}\rceil$ and the same multiple of $s_0+1$ for $n$, rounded as before. The template and cut bounds still apply. The enlarged collar still has width $o(L)$ because $(1+10^{-6})\beta<1$, and $n^{-M}=O(L^{-M})$.
