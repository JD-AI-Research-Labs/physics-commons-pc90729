# A finite obstruction stable under approximation

Let $L$ be even. On a ring of $L$ identical finite-dimensional columns let time reversal be the tensor product of the same antiunitary $T$ on each column, with $T^2=-I$. In particular the column can be any odd number of half-odd-integer spins. Let $\psi$ be a pure state invariant under time reversal and translation by one column. Use trace distance $d(\rho,\sigma)=\frac12\Vert\rho-\sigma\Vert_1$, equal for pure vectors to $\sqrt{1-|\langle\rho|\sigma\rangle|^2}$ when the same letters denote their unit vectors.

Consider any unitary circuit preparing a state $\omega_0$ from a pure product over columns. In a layer, gates have disjoint physical supports. The diameter of a gate here is measured **only along the ring**, using circular distance between columns. Put $r$ equal to the sum of the maximal diameters over layers, increased to one if necessary. Then
$$
     512r\le L\quad\Longrightarrow\quad
     d(\omega_0,\psi)\ge\frac1{\sqrt{1800}} > \frac1{50}.      \tag{R}
$$
Neither the lower bound nor the permitted ratio $r/L$ depends on column dimension. We use no auxiliary degrees of freedom which are discarded at the output. This is a separate estimate from the sharper exact-preparation bound of [§5](proof.md).

## One interface on the old ring

Use the observable conventions of [the exact proof](proof.md). Write $\omega_0=\varphi\alpha_0$ with $\varphi$ a homogeneous pure product over columns, absorbing any variation of the input vectors in gates of zero column diameter. Let $\delta=d(\omega_0,\psi)$, let $\tau$ shift observables by one column to the right, and put
$$
      \alpha_1=\tau\alpha_0\tau^{-1},\qquad
      \xi=\alpha_1\alpha_0^{-1}.
$$
Translation invariance of $\psi$ gives $d(\varphi\alpha_1,\psi)=\delta$, so $d(\varphi\xi,\varphi)\le2\delta$.

Assume $512r\le L$. Set $D=L/2$ and cut the circuit $\xi$ to the interval $[0,D)$ of integer column labels by dropping every gate not wholly contained there. Call the cut circuit $\xi_c$ and let $\eta=\varphi\xi_c$. Its marginal on $[2r,D-2r)$ agrees with that of $\varphi\xi$ by the circuit light cone. In particular the joint projection onto the input vectors throughout this interval has probability at least $1-4\delta^2$, by the pure-state formula for $d$. Off $[0,D)$ the input vectors still have probability one. Thus this same lower bound holds for the product projection on the complement of the two strips
$$
        S_0=[0,2r),\qquad S_1=[D-2r,D).
$$

The marginal on $S_0\cup S_1$ therefore has largest eigenvalue at least $1-4\delta^2$ by the Schmidt decomposition of the pure state $\eta$. The two strip marginals are exactly independent, since their distance exceeds $4r$ and the cut circuit has range at most $2r$. Consequently **each** strip marginal has largest eigenvalue at least $1-4\delta^2$. Apply one gate per strip to carry a corresponding eigenvector to the strip input vector. Denote the two gates together in observable notation by $\gamma$. The product projections on the two strips and on their complement commute. Adding their three failure probabilities gives
$$
 d(\varphi\xi_c\gamma,\varphi)\le\sqrt{12}\,\delta,\qquad
 \beta=\xi_c\gamma\alpha_0,\qquad d(\varphi\beta,\psi)\le5\delta.
$$

Both ranges of $\beta$ are at most $b=5r$. For signed column coordinates $-D\le x<D$, it agrees with $\alpha_0$ on site algebras for $-D+3r\le x<-3r$, and with $\alpha_1$ for $3r\le x<D-3r$. Indeed on the left the cut circuit and strip gates are absent after the $\alpha_0$ step, and on the right $\gamma$ is absent and $\xi_c$ acts as $\xi$. The inverse rules agree on the same regions with an extra margin $r$, by applying the forward rules to $\alpha_j^{-1}$ of a single-column observable.

## Adding one column

Use two coordinate intervals for the new ring of length $L+1$. The endpoints below belong to the intervals.
* For $|x|\le\lfloor L/4\rfloor$ use the local rules of $\beta$ at $x\bmod L$.
* For $\lceil L/8\rceil\le x\le L+1-\lceil L/8\rceil$ use those of $\alpha_1$ at $x\bmod L$.

Use the same prescriptions for the inverse rules. In either interval copy the output within radius $b$ using the coordinates of that interval. Both coordinate intervals enlarged by $b$ at each end still inject into the old ring. On the right overlap both prescriptions are those of $\alpha_1$. On the left overlap a negative $x$ in the first interval is represented by $x+L+1$ in the second, thus by $x+1$ on the old ring. The identity
$$
     \alpha_1(\tau A)=\tau\alpha_0(A)
$$
makes the two prescriptions identical after copying back, since $\beta$ agrees there with $\alpha_0$. The inverse rules agree for the same reason.

Every interval of span at most $L/10$ fits in one of the two coordinate intervals, since the overlaps have width at least $\lfloor L/4\rfloor-\lceil L/8\rceil>L/10$. The rules define an automorphism $B$ of the new ring with inverse given by the inverse rules. Indeed, commutation of images of distinct column algebras at separation at most $2b$ and the two inverse identities can all be tested in a common coordinate interval, using at most $4b<L/10$ span. More distant images commute by disjointness. The column algebras generate the full matrix algebra, so these checks suffice.

With the same product input $\varphi'$ on the new ring, the pure state $\omega'=\varphi' B$ has on every interval of span at most $L/10$ exactly the marginal of one of the two old pure states $\chi=\varphi\beta$ or $\chi=\varphi\alpha_1$. This follows by copying the full interval and the supports of all images in one coordinate system. Each such $\chi$ has $d(\chi,\psi)\le5\delta$. Copying commutes with on-site time reversal, so the corresponding reversed states also match on that interval.

## Testing the reversed state

Partition the new ring into 18 consecutive blocks $C$ of sizes differing by at most one. Each size is at most $\lceil(L+1)/18\rceil\le L/16$. For the rank-one input projections $p_x$ set
$$
       P_C=B^{-1}\Big(\prod_{x\in C}p_x\Big).
$$
These commuting projections have expectation one in $\omega'$ and each fits in an interval of span at most $L/16+2b<L/10$. Hence the corresponding old pure state $\chi$ lies in the range of the copied projection. Its time reverse has distance at most $10\delta$ from $\chi$ because $\psi$ is invariant. Squaring the pure-vector overlap shows that the reversed state has probability at least $1-100\delta^2$ in that projection. The same holds for the time reverse of $\omega'$ in $P_C$.

By the union bound the time reverse of $\omega'$ has probability at least $1-1800\delta^2$ in $\prod_C P_C$, the rank-one projector onto $\omega'$. But reversal squares to $-I$ on the odd ring. Every vector is orthogonal to its reverse, so this probability is zero. This proves (R).
