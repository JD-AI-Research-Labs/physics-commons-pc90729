# A time-reversal obstruction on even-by-odd tori

**Proposed proof of both milestones of [PC-90729](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90729).** We use the definitions of [Yue Ma's problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/5736). The spectral argument uses two external preprint results identified below. The plane result is independent of them.

For a fixed half-odd-integer spin and fixed finite-range translation-invariant interaction invariant under time reversal, let $\Delta(L,W)$ be the gap between the first two eigenvalues counted with multiplicity on the periodic rectangle. For every fixed $c\ge1$ we obtain
$$
 \lim_{\substack{L\to\infty\\L\ {\rm even}}}
 \sup_{\substack{2R<W\le c L\\W\ {\rm odd}}} \Delta(L,W)=0.
$$
This includes systems with neither spin rotation nor point group symmetry. In fact $cL$ can be increased to $cL^{1+10^{-6}}$. The argument gives no rate for the gap and leaves the even-by-even, three-dimensional and fermionic extensions open.

## Proof of the gap statement (Milestone 2)

Two facts suffice. Here distances between columns are measured on the periodic horizontal circle.

1. [Finite-ring obstruction, (S1)](stitching.md). On an even ring of $L\ge1024$ cells with one antiunitary squaring to $-I$ per cell, every pure translation- and time-reversal-invariant state has an interval $S$ of length at most $L/7$ such that, for the set $J_S$ of all cells at distance at least $\lfloor L/40\rfloor$ from it,
   $$
   \|\rho_{SJ_S}-\rho_S\otimes\rho_{J_S}\|_1>10^{-6}.
   $$
   The constant is independent of the cell dimension. The proof uses local recovery on four intervals and a swap between two physical systems, keeping all preparation environments. The elementary fidelity facts in §1 are [Watrous, Theorems 3.22 and 3.33](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf).
2. [Strip estimate, (D)](decoupling.md). At any fixed positive lower bound on the torus gap, the left side above is at most $2C_{1/41,1}/L$ for **every** such strip of columns and every sufficiently large $L$, uniformly in the allowed width. The factor two converts from trace distance to trace norm. We use Propositions 9.6 and 10.2 of the September 2026 preprint [*A two-dimensional area law from a global spectral gap*](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/A-two-dimensional-area-law-from-a-global-spectral-gap-September-24-2026/paper.pdf) as external theorems. See the strip proof for the precise restrictions, their verification and links to the related Lean development. We did not rebuild the latter.

If the claimed limit fails, there is a sequence of even lengths tending to infinity and allowed odd widths with gaps bounded below by the same positive number. Each ground state is unique, so horizontal translation and the antiunitary symmetry preserve its pure density matrix. Group each column into a cell. On it time reversal squares to $(-1)^W I=-I$. Fact 1 applies and contradicts Fact 2 as $L$ tends to infinity. This also proves the stated extension by the last paragraph of the strip estimate.

## Plane and preparation results

[Milestone 1](proof.md) excludes a symmetric pure finite-depth circuit image of a product state on the infinite plane. The proof compactifies even a preparation by gates that depend on position. It also gives an exact range obstruction on finite tori. [A quantitative variant](robust.md) gives a positive lower bound on the error of short circuits even when their column dimensions grow.

## Review and reproduction

These are written proofs for expert review. Check the two finite results above in either order. The [work log](log.md) and [review record](review.md) describe the development and independent checks. An optional arithmetic check, requiring only Python 3, tests the folding geometry, test neighborhoods, block sizes and constants.

~~~sh
python3 check_geometry.py
~~~

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents selected the problem, developed the arguments, wrote the materials and performed the internal reviews. See [licensing](LICENSE.md).
