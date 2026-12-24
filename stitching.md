# A finite-ring obstruction from separated marginals

The argument here is independent of the exact circuit statement. It needs no circuit description of the state, and the dimensions can grow arbitrarily with the circumference.

## The claim

Let a ring of even length $L\ge 1024$ have identical finite-dimensional cells. Let the same antiunitary $T$ on each cell square to $-I$. Suppose the pure density matrix $\psi$ is invariant under translation by one cell and under simultaneous time reversal. Write $\rho_U$ for its marginal on $U$. For an interval $S$ let $J_S$ consist of all cells at circular distance at least $\lfloor L/40\rfloor$ from $S$. Use the full trace norm and put
$$
 \alpha=\max_{1\le |S|\le L/7}
 \|\rho_{S J_S}-\rho_S\otimes\rho_{J_S}\|_1 ,
$$
where the maximum is over intervals. Then
$$
 \alpha>10^{-6}.                                                    \tag{S1}
$$
This estimates correlations of two entire regions, with arbitrary joint tests on them.

The idea is to recover four deleted intervals by independent local channels. With purifications of the inputs and environments of the channels retained, there are eight commuting tests for the resulting pure preparation. We apply them to a swap of the physical degrees of freedom of two copies, one conjugated by time reversal. Each test can be transferred to an odd ring using an even ring as a local reference. Together they would force a large overlap on the odd ring, contradicting Kramers' theorem. We never need a time-reversal operation on just part of an entangled state.

## 1. Recovery in one gap

We give the elementary finite-dimensional estimate used below. In a pure state on $BNF$ assume
$$
 \|\rho_{BF}-\rho_B\otimes\rho_F\|_1\le\alpha .
$$
There exists a channel $\mathcal R:N\to BN$ such that
$$
 \|(\mathcal R\otimes{\rm id}_F)(\rho_{NF})-\psi_{BNF}\|_1
 \le 4\sqrt{\alpha}.                                               \tag{S2}
$$

Indeed purify the product by $|u\rangle_{BB'}|v\rangle_{FF'}|0\rangle_E$ with $E$ large enough that $B'F'E$ can contain a copy of $N$. By Uhlmann's theorem and the fidelity–trace-distance inequality, an isometry $V:N\to B'F'E$ takes the original pure state within trace norm $2\sqrt\alpha$ of this product purification. We use root fidelity at least $1-\alpha/2$ and trace norm $2\sqrt{1-|\langle a,b\rangle|^2}$ between unit-vector states. A channel back to $N$ inverts $V$ on its range and outputs a fixed state on the orthogonal complement.

Apply $V$ to the input on $NF$, discard $B'$, prepare $|u\rangle$ on new $BB'$ and use the inverse channel on $B'F'E$. After discarding $B'$, the comparison state on $FF'E$ is $|v\rangle|0\rangle$. Contractivity keeps the first error at most $2\sqrt\alpha$ and the inverse comparison with the original costs the same. This proves (S2). The map acts on $N$ alone, even though its construction used the state on the whole ring.

## 2. A small family of preparations on even rings

Set $h=\lfloor L/8\rfloor$, $r=L-8h$ and $k=\lfloor L/32\rfloor$. Use four kept blocks $A_1,\ldots,A_4$ of length $h$, alternating in cyclic order with four gaps $B_i$ between $A_i$ and $A_{i+1}$. Their initial lengths are $(h,h,h,h+r)$. Also use the layouts obtained by adding one to the first gap and subtracting one from any of gaps 2, 3 or 4. All four layouts have length $L$. Every block and gap has length at most $L/7$ and at least $h-1$. Use as $N_i$ the last $k$ cells of $A_i$ and first $k$ cells of $A_{i+1}$. The $N_i$ are disjoint.

For **each gap length** appearing in these layouts fix a single recovery (S2) on the two neighboring buffers. Such a choice works at every occurrence because the ordered local coordinates are the same up to translation and the distant input is the full complement of the gap and buffers. Every point of that complement is at distance at least $k+1$ from the gap. The trace-norm assumption follows from (S1)'s definition by partial trace.

For any of the four layouts the true marginal on the kept blocks is within $3\alpha$ of the product of their individual marginals. Split them off one by one using the same trace estimate, since each is separated from all the others by at least $h-1$ cells. Starting with that product, perform the four recoveries in parallel. The physical output $\sigma$ satisfies
$$
 \|\sigma-\psi\|_1\le d,\qquad d=3\alpha+16\sqrt\alpha.              \tag{S3}
$$
In detail one can apply the recoveries sequentially because their inputs are disjoint. At each step compare with the true marginal on the blocks restored so far. The new comparison costs at most (S2) by tracing out all gaps still to be restored. All their sites belong to the far system for that step. The previous error cannot increase.

## 3. Tests on the enlarged Hilbert space

Use the same purification of the one-block marginal on every $A_i$, with a private ancilla $P_i$. Realize each recovery by a unitary $U_i$ on $N_i B_i Q_i$ with $B_i Q_i$ initialized in a fixed pure vector. Here $Q_i$ is a private environment that may depend on the length of $B_i$. This follows by extending a Stinespring isometry to a unitary on the enlarged space. Make identical choices for identical ordered gap lengths, also in the next section. All $U_i$ have disjoint support. Write $\Psi$ for the resulting pure vector, with environments and purifiers retained. Its physical density matrix is $\sigma$.

In fixed cell bases write $T=V_T K$, where $K$ denotes conjugation. Make a second preparation using complex-conjugate input vectors and unitaries, followed by $V_T$ on every physical cell. Its output vector $\widetilde\Psi$ has physical state $\widetilde\sigma=\Theta\sigma\Theta^{-1}$, with $\Theta$ the time reversal of the full physical ring. No assumption about the symmetries of the individual operations is made. Write
$$
 \Omega=\Psi\otimes\widetilde\Psi,\qquad
 S_{\rm ph}=\text{swap of the two physical rings, leaving all ancillas fixed}.
$$
For any layout, by partial trace,
$$
 \langle\Omega,S_{\rm ph}\Omega\rangle
   =\operatorname{tr}(\sigma\widetilde\sigma).
$$
For each even reference this is at least $1-2d$ by (S3), invariance of $\psi$ and $\operatorname{tr}(\psi^2)=1$. Thus
$$
 \|(S_{\rm ph}-I)\Omega\|^2\le4d .                                 \tag{S4}
$$

Before the doubled preparation there are eight disjoint input groups, namely both copies of $A_iP_i$ or both copies of $B_iQ_i$. Project each such group onto its prescribed pure input and conjugate these projectors by the entire doubled preparation. Call the resulting projectors $P_g^{\rm out}$. They commute and their product is $|\Omega\rangle\langle\Omega|$. Each accepts $\Omega$ with certainty. By (S4) each has failure probability at most $4d$ on $S_{\rm ph}\Omega$.

## 4. Inserting a cell

Now make the preparation on the ring of length $L+1$, with the first gap increased by one and all other gaps at their initial lengths. This uses exactly the local ingredients already fixed. We use the same symbols for the odd-ring objects. We have no assumed odd-ring state or Hamiltonian.

Each test still fails with probability at most $4d$ on the swapped vector. To see the precise locality, the test for an input gap group spreads only into that gap's unitary support on the two copies. For a kept group it spreads into the kept group and the supports of the two incident gap unitaries. The final one-site unitaries and physical swaps do not enlarge these sets. Pulling the swapped test back through the circuit can therefore touch only those same gap unitaries, since their supports are disjoint, and the final one-site unitaries do not mix groups. Its expectation on the product input is determined by the one or two relevant gap lengths and the unchanged neighboring kept inputs. This remains true for a buffer entangled with the rest of its kept block, since the entire kept input is fixed. For any one test choose a gap among 2, 3, 4 outside its one or two incident gaps and shorten that distant gap by one. This produces one of the even references with exactly the same expectation.

As the projectors commute, the probability of failing their product is bounded by the sum of their failure probabilities. On the odd ring we obtain
$$
 \big(\operatorname{tr}(\sigma\widetilde\sigma)\big)^2
    = |\langle\Omega,S_{\rm ph}\Omega\rangle|^2\ge 1-32d .           \tag{S5}
$$
But $\Theta^2=-I$ on this ring. In an eigenbasis of $\sigma$ with eigenvalues $p_j$, the vectors $\Theta|j\rangle$ are orthogonal to $|j\rangle$. The matrix $a_{ij}=|\langle i|\Theta j\rangle|^2$ is doubly stochastic with zero diagonal. Thus $\sum_{ij}p_i p_j a_{ij}\le\sum_i p_i^2$ by $2p_i p_j\le p_i^2+p_j^2$, and the same sum is at most $1-\sum_i p_i^2$ by dropping the coefficients off the diagonal. Hence $\operatorname{tr}(\sigma\widetilde\sigma)\le1/2$. This contradicts (S5) if $\alpha\le10^{-6}$, since $32(3\cdot10^{-6}+16\cdot10^{-3})<3/4$. The proof of (S1) is complete.
