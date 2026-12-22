# Complete Self-Contained Proof of `YM-B13`: Explicit Rank-Independent $\mathrm{U}(N)$ Area Law with Rank-Dependent Perimeter Factor

## 1. Problem Statement and Main Results

Let $d \geq 2$ and $L \geq 1$ be integers, and let $\Lambda := [-L, L]^d \cap \mathbb{Z}^d$ be the discrete $d$-dimensional cube with free boundary conditions. Denote by $E_\Lambda^+$ (resp. $E_\Lambda$) the set of positively oriented (resp. oriented) nearest-neighbor edges of $\Lambda$, and by $\mathcal{P}_\Lambda^+$ (resp. $\mathcal{P}_\Lambda$) the set of positively oriented (resp. oriented) unit plaquettes of $\Lambda$. For a gauge configuration $U : E_\Lambda^+ \to \mathrm{U}(N)$ (extended by $U_{e^{-1}} := U_e^{-1}$), write $U_p := U_{e_1} U_{e_2} U_{e_3} U_{e_4}$ for an oriented plaquette $p = e_1 e_2 e_3 e_4$. For $\beta \geq 0$ and $N \geq 1$, the $\mathrm{U}(N)$ Wilson lattice Yang–Mills probability measure on $\mathrm{U}(N)^{E_\Lambda^+}$ is

$$
d\mu_{\Lambda, \beta, N}(U) := \frac{1}{Z_{\Lambda, \beta, N}} \prod_{p \in \mathcal{P}_\Lambda^+} \exp\!\big(2\beta \operatorname{Re}\operatorname{Tr}(U_p)\big)\, dU,
$$

where $dU := \prod_{e \in E_\Lambda^+} dU_e$ is the product of independent normalized Haar measures on $\mathrm{U}(N)$ and $Z_{\Lambda, \beta, N}$ normalizes $\mu_{\Lambda, \beta, N}$ to a probability measure. For a closed loop $\ell = e_1 \cdots e_m$ of perimeter $|\ell| := m$, set $U_\ell := U_{e_1} \cdots U_{e_m}$ and define the normalized Wilson trace $W_\ell(U) := \operatorname{tr}(U_\ell) := \frac{1}{N} \operatorname{Tr}(U_\ell)$. For a string (finite tuple of loops) $s = (\ell_1, \dots, \ell_n)$, set $|s| := \sum_{i=1}^n |\ell_i|$ and $W_s(U) := \prod_{i=1}^n W_{\ell_i}(U)$, with $W_{\varnothing_x}(U) := 1$ for any null loop $\varnothing_x$. Denote expectation under $\mu_{\Lambda, \beta, N}$ by $\langle \cdot \rangle_{\Lambda, \beta, N}$.

Throughout, a *rectangular loop* $\ell$ in $\Lambda$ is a simple closed loop bounding a two-dimensional axis-aligned rectangle of integer side lengths $R, T \geq 1$ inside $\Lambda$, so $|\ell| = 2(R + T)$ and $\operatorname{area}(\ell) = RT$.

> **Theorem 1 (Universal Explicit `YM-B13`, All $d \geq 2$, All $N \geq 1$, All $L \geq 1$).**
> For every integer $d \geq 2$, set
> $$
> \beta_0(d) := \frac{1}{8000\, d^3}.
> $$
> Then for every $L \geq 1$, every $N \geq 1$, every $\beta \in [0, \beta_0(d)]$, and every rectangular loop $\ell$ in $\Lambda = [-L, L]^d \cap \mathbb{Z}^d$,
> $$
> \big|\langle W_\ell \rangle_{\Lambda, \beta, N}\big| \leq 13\, N^{|\ell|/4} \exp\!\left(-\tfrac{1}{2}\, \operatorname{area}(\ell)\right).
> $$
> In particular, the `YM-B13` bound holds with the explicit constants $\beta_0(d) = \frac{1}{8000 d^3}$, $C_{1,d} = 13$, $C_{2,d} = \frac{1}{2}$ (independent of both $N$ and $d$), and $C_N = N^{1/4}$ (independent of $d$), uniformly in $L$.

The proof splits at $N_0(d) := 35 d^2$: for $1 \leq N < N_0(d)$ we give an elementary, self-contained high-temperature cluster bijection (Proposition 5) without invoking Osterwalder–Seiler as a black box; for $N \geq N_0(d)$ we give a self-contained, sharpened finite-$N$ master loop equation contraction proof (Sections 4–5) with truncation level $B(N)$ taken to be the largest odd integer $\leq \frac{7}{20}\frac{N}{d-1}$.

> **Theorem 2 (Sharpened Large-$N$ Regime, $O(d^{-2})$ Threshold).**
> For every integer $d \geq 2$, set
> $$
> \beta_1(d) := \frac{1}{1000\, d^2}, \qquad N_1(d) := \lceil 60\, d^2 \log(10 d) \rceil.
> $$
> Then for every $L \geq 1$, every $N \geq N_1(d)$, every $\beta \in [0, \beta_1(d)]$, and every rectangular loop $\ell$ in $\Lambda = [-L, L]^d \cap \mathbb{Z}^d$,
> $$
> \big|\langle W_\ell \rangle_{\Lambda, \beta, N}\big| \leq 19\, N^{|\ell|/4} \exp\!\left(-\tfrac{1}{2}\, \operatorname{area}(\ell)\right).
> $$

Compared with `arXiv:2505.16585v3` Theorem 4.1 (which requires $\beta \leq 10^{-10d} d^{-1}$ and $N \geq 10^{10} d^{10}$, and has a false step $|\ell| \leq \operatorname{area}(\ell)$ detailed in Section 8), Theorem 2 replaces the exponentially small threshold $10^{-10d} d^{-1}$ with the polynomial threshold $\frac{1}{1000 d^2}$ and reduces $N_1(d)$ from $10^{10} d^{10}$ to $O(d^2 \log d)$.

> **Theorem 3 (Dimension-Specific Sharpened Bounds and Truncated-Model Estimate).**
> (a) With $C_{1,d} = 13$, $C_{2,d} = \frac{1}{2}$, and $C_N = N^{1/4}$, Theorem 1 holds for all $N \geq 1$, $L \geq 1$, and $0 \leq \beta \leq \beta_0^{\mathrm{sharp}}(d)$ at the certified rational thresholds and rank splits below (verified by `flint.arb` outward rounding in `verify.py` Section 5):
>
> | $d$ | $\beta_0^{\mathrm{sharp}}(d)$ | $N_0(d)$ | $B_{\min}(d)$ | $\log_{10}(\beta_0^{\mathrm{sharp}} / (10^{-10d} d^{-1}))$ | $\log_{10}(10^{10} d^{10} / N_0)$ | Certified $C_2^{\mathrm{large}} \geq$ | Certified $C_2^{\mathrm{small}} \geq$ |
> |---:|---:|---:|---:|---:|---:|---:|---:|
> | $2$ | $31/100000 = 3.1 \times 10^{-4}$ | $32$ | $11$ | $\geq 16.79$ | $\geq 11.50$ | $0.861$ | $0.536$ |
> | $3$ | $13/500000 = 2.6 \times 10^{-5}$ | $132$ | $23$ | $\geq 25.89$ | $\geq 12.65$ | $0.714$ | $0.509$ |
> | $4$ | $17/2500000 = 6.8 \times 10^{-6}$ | $300$ | $35$ | $\geq 35.43$ | $\geq 13.54$ | $0.602$ | $0.515$ |
> | $5$ | $27/10000000 = 2.7 \times 10^{-6}$ | $540$ | $47$ | $\geq 45.13$ | $\geq 14.25$ | $0.587$ | $0.512$ |
> | $6$ | $13/10000000 = 1.3 \times 10^{-6}$ | $846$ | $59$ | $\geq 54.89$ | $\geq 14.85$ | $0.621$ | $0.545$ |
> | $8$ | $47/100000000 = 4.7 \times 10^{-7}$ | $1664$ | $83$ | $\geq 74.57$ | $\geq 15.80$ | $0.647$ | $0.513$ |
> | $10$ | $11/50000000 = 2.2 \times 10^{-7}$ | $2700$ | $105$ | $\geq 94.34$ | $\geq 16.56$ | $0.552$ | $0.520$ |
>
> (b) *(Sharpened truncated model.)* Let $\mu_{\Lambda, \beta, N, B}$ be the truncated measure with density proportional to $\prod_{p \in \mathcal{P}_\Lambda^+} \exp_B(2\beta \operatorname{Re}\operatorname{Tr}(U_p))$, where $\exp_B(x) := \sum_{k=0}^B x^k / k!$. Whenever $B \geq 1$ is odd, $\beta \geq 0$, $\theta \in (2(d-1)B/N, 1)$, and $\rho \in (0, 1]$ satisfies $\exp_B(x) > 0$ and $|\exp_k(x)| \leq \rho^{-(B-k)} \exp_B(x)$ for all $|x| \leq 2N\beta$ and $0 \leq k \leq B$, every rectangular loop $\ell \subseteq \Lambda$ obeys
> $$
> \big|\langle W_\ell \rangle_{\Lambda, \beta, N, B}\big| \leq \frac{1}{1 - \theta}\, N^{|\ell|/4 - 1} \left(\frac{2(d-1)(1 + N^{-1/2})}{\rho(\theta - 2(d-1)B/N)}\, \beta\right)^{\operatorname{area}(\ell)},
> $$
> provided the parenthesized base is $\leq 1$ (if it exceeds $1$, the bound follows trivially from $|W_\ell| \leq 1$). For instance, at $B \leq \frac{N}{20(d-1)}$, $\theta = \frac{9}{10}$, $\rho = \frac{10}{11}$, and $N \geq 100$ (when the $\rho = \frac{10}{11}$ hypothesis holds), the base is $\leq \frac{121}{40}(d-1)\beta$, improving on the base $10^3 d \beta$ of `arXiv:2505.16585v3` Theorem 3.2 by a factor of at least $[661.15, 661.16]$ ($d=2$), $[495.86, 495.87]$ ($d=3$), $[440.77, 440.78]$ ($d=4$), and $[367.30, 367.31]$ ($d=10$).

> **Remark (Degenerate case $\beta = 0$ and $\beta \to 0$ decay rate).**
> When $\beta = 0$, $\mu_{\Lambda, 0, N}$ is product Haar measure, so $\langle W_\ell \rangle_{\Lambda, 0, N} = 0$ for every nonempty rectangular loop $\ell$ by Lemma 3(b) with $J \equiv 0$, and Theorems 1–3 hold trivially. Henceforth we assume $\beta > 0$. Moreover, keeping $\beta$ explicit in the proofs yields $C_2(d, \beta) = \Omega(\log(1/(d^3\beta))) \to +\infty$ as $\beta \to 0^+$ at fixed $d$.

---

## 2. Preliminaries: Geometry, Lattice Animals, and Master Loop Equation

Throughout, a *string* $s = (\ell_1, \dots, \ell_n) \in \mathcal{S}_\Lambda$ is either a null loop $\varnothing_x$ ($x \in \Lambda$) or a finite tuple of nonempty closed loops in $\Lambda$ without backtracks (subwords $e e^{-1}$). For any loop word $w$, $[w]$ denotes the result of iteratively erasing all backtracks (and cyclic backtracks between the last and first edge); this is well-defined and preserves the Wilson trace $W_w = W_{[w]}$ (non-cyclic erasure preserves $U_w = U_{[w]}$, while cyclic erasure conjugates $U_w$). When a string operation produces a null loop in a tuple, we delete that null loop (retaining $\varnothing_x$ if all loops vanish).

A *plaquette count* is a function $K : \mathcal{P}_\Lambda^+ \to \mathbb{N}$ or $J : \mathcal{P}_\Lambda \to \mathbb{N}$ (where $\mathbb{N} = \{0, 1, 2, \dots\}$), with support $\operatorname{supp}(K) := \{p \in \mathcal{P}_\Lambda^+ : K(p) \neq 0\}$ (resp. $\operatorname{supp}(J) := \{p \in \mathcal{P}_\Lambda : J(p) \neq 0\}$). For $p \in \mathcal{P}_\Lambda$, let $|p| \in \mathcal{P}_\Lambda^+$ denote its positively oriented version. Write $J \leq K$ if $J(p) + J(p^{-1}) \leq K(|p|)$ for all $p \in \mathcal{P}_\Lambda^+$, and write $x^J := \prod_p x^{J(p)}$, $J! := \prod_p J(p)!$, and $o(R) := \{p, p^{-1} : p \in R\}$ for $R \subseteq \mathcal{P}_\Lambda^+$. For an oriented edge $e \in E_\Lambda$, let $n_e(s, J)$ be the total number of occurrences of $e$ in the loops of $s$ and the boundaries of the plaquettes in $J$ (with multiplicity $J(p)$). We say $(s, J)$ is *balanced* if $n_e(s, J) = n_{e^{-1}}(s, J)$ for all $e \in E_\Lambda$. For $e \in E_\Lambda^+$, let $n_e(s, K)$ be the total number of occurrences of $e$ or $e^{-1}$ in $s$ and in the plaquettes of $\mathcal{P}_\Lambda^+$ with multiplicity $K(p)$. Define the *area* and *modified area* of $s \in \mathcal{S}_\Lambda$ by

$$
\operatorname{area}(s) := \min\!\left\{\sum_{p \in \mathcal{P}_\Lambda} J(p) : (s, J) \text{ balanced}\right\}, \qquad
\underline{\operatorname{area}}(s) := \min\!\big\{|\operatorname{supp}(J)| : (s, J) \text{ balanced}\big\}.
$$

### Lemma 1 (Lattice Incidence and Rectangular Loop Area)

Let $d \geq 2$, $L \geq 1$, $\Lambda = [-L, L]^d \cap \mathbb{Z}^d$, and let $\ell$ be a rectangular loop of side lengths $R, T \geq 1$ in $\Lambda$.

1. Every edge $e \in E_\Lambda^+$ belongs to at most $2(d-1)$ positively oriented plaquettes of $\Lambda$. Two distinct plaquettes in $\mathcal{P}_\Lambda^+$ share at most one edge, and the plaquette adjacency graph $G_{\mathcal{P}}$ (vertices $\mathcal{P}_\Lambda^+$, with $p \sim p'$ when $p, p'$ share an unoriented edge) has maximum degree at most $\Delta_d := 4(2(d-1) - 1) = 8d - 12 \geq 4$.
2. $|\ell| = 2(R + T) \leq 2RT + 2$.
3. $\operatorname{area}(\ell) = \underline{\operatorname{area}}(\ell) = RT$. Hence $|\ell| \leq 2\,\operatorname{area}(\ell) + 2$.

*Proof.* (1) An edge in direction $i \in \{1, \dots, d\}$ can be extended to a unit square in $\mathbb{Z}^d$ along $\pm e_j$ for any $j \neq i$, yielding $2(d-1)$ plaquettes. Each plaquette has $4$ edges, each shared with at most $2(d-1) - 1 = 2d - 3$ other plaquettes, and two distinct unit squares intersect in at most one edge. Hence $\deg_{G_{\mathcal{P}}}(p) \leq 4(2d-3) = 8d - 12$.

(2) $(R - 1)(T - 1) \geq 0 \implies R + T \leq RT + 1 \implies 2(R + T) \leq 2RT + 2$.

(3) Without loss of generality, $\ell$ lies in the $(x_1, x_2)$-plane and traverses the boundary of the rectangle $D := [a_1, a_1 + R] \times [a_2, a_2 + T] \times \{a_3\} \times \dots \times \{a_d\}$ clockwise (with respect to the standard orientation of $\mathbb{R}^2$). Let $J_0$ assign value $1$ to each of the $RT$ positively oriented (counterclockwise) plaquettes in $D$, so interior edges cancel in opposite pairs and boundary edges cancel $\ell$. Then $(\ell, J_0)$ is balanced with $\sum J_0 = |\operatorname{supp}(J_0)| = RT$, so $\underline{\operatorname{area}}(\ell) \leq \operatorname{area}(\ell) \leq RT$.

Conversely, let $J : \mathcal{P}_\Lambda \to \mathbb{N}$ be any plaquette count such that $(\ell, J)$ is balanced. Let $\pi : \mathbb{Z}^d \to \mathbb{Z}^2$ be the coordinate projection onto $(x_1, x_2)$. For each positively oriented (counterclockwise) unit square $q'$ of $\mathbb{Z}^2$, define
$$
c_J(q') := \sum_{\substack{p \in \mathcal{P}_\Lambda^+ \\ \pi(p) = q'}} \big(J(p) - J(p^{-1})\big),
$$
where plaquettes in $\mathcal{P}_\Lambda^+$ lying in the $(x_1, x_2)$-plane inherit the standard counterclockwise orientation of $\mathbb{Z}^2$. For any oriented edge $e'$ of $\mathbb{Z}^2$, sum the balance identity $n_e(\ell, J) - n_{e^{-1}}(\ell, J) = 0$ over all $e \in E_\Lambda$ with $\pi(e) = e'$: a plaquette $p$ with a spanning direction outside $\{1, 2\}$ either contains no edge projecting to $e'$ or projects to the edge $e'$ traversed once forward and once backward (net contribution $0$), while a plaquette in an $(x_1, x_2)$-slice with $\pi(p) = q'$ contributes $J(p) - J(p^{-1})$ if $e' \in \partial q'$ and $-(J(p) - J(p^{-1}))$ if $(e')^{-1} \in \partial q'$. Hence the discrete 2-chain $c_J - c_{J_0}$ (where $c_{J_0} = \mathbf{1}_{\pi(D)}$ equals $1$ on the $RT$ squares of $\pi(D)$ and $0$ elsewhere) has zero net boundary across every edge $e'$ of $\mathbb{Z}^2$. Consequently, $c_J(q') - c_{J_0}(q')$ is unchanged across every adjacent pair of unit squares of $\mathbb{Z}^2$, hence constant on all unit squares of $\mathbb{Z}^2$. Because $J$ is finitely supported, $c_J - c_{J_0} \equiv 0$, so $c_J(q') = 1$ for every $q' \in \pi(D)$ (equivalently $|c_J(q')| = 1$ regardless of the orientation chosen for $\ell$). Thus each of the $RT$ pairwise disjoint sets $\{p \in \mathcal{P}_\Lambda : \pi(p) = q'\}$ ($q' \in \pi(D)$) contains at least one element of $\operatorname{supp}(J)$, giving $\sum_p J(p) \geq |\operatorname{supp}(J)| \geq RT$. $\square$

### Lemma 2 (Self-Contained Raney/BFS Lattice-Animal and Connected-Cluster Bound)

We say that $\mathcal{C} \subseteq \mathcal{P}_\Lambda^+$ makes $\mathcal{C} \cup \ell$ *connected* if every connected component of $\mathcal{C}$ (in $G_{\mathcal{P}}$) contains at least one plaquette sharing an edge with $\ell$. For $\Delta \geq 4$, define
$$
a(\Delta) := \frac{(\Delta - 1)^{\Delta - 1}}{(\Delta - 2)^{\Delta - 2}}, \qquad a_d := a(\Delta_d) = a(8d - 12).
$$

1. *(Raney's lemma.)* Let $(z_1, \dots, z_M) \in \mathbb{Z}^M$ satisfy $z_j \leq 1$ for all $j$ and $\sum_{j=1}^M z_j = \Delta \geq 1$. Among the $M$ cyclic shifts $(z_{k+1}, \dots, z_M, z_1, \dots, z_k)$ ($k \in \{0, \dots, M-1\}$), exactly $\Delta$ have all partial sums strictly positive.
2. *(Lattice-animal bound.)* For any finite graph $G$ of maximum degree at most $\Delta \geq 4$, any vertex $v \in V(G)$, and any integer $n \geq 1$, the number $A_G(v, n)$ of connected subsets $S \subseteq V(G)$ with $v \in S$ and $|S| = n$ satisfies
   $$
   A_G(v, n) \leq T(\Delta, n) := \frac{\Delta}{(\Delta - 2)n + 2} \binom{(\Delta - 1)n}{n - 1} \leq a(\Delta)^{n - 1}.
   $$
3. *(Connected-cluster bound.)* For every $d \geq 2$, every rectangular loop $\ell \subseteq \Lambda$, and every integer $m \geq 1$,
   $$
   \#\big\{\mathcal{C} \subseteq \mathcal{P}_\Lambda^+ : \mathcal{C} \cup \ell \text{ is connected},\ |\mathcal{C}| = m\big\} \leq \frac{1}{2} (2 a_d)^m \exp\!\left(\frac{2(d-1)}{a_d}\, |\ell|\right).
   $$
   Moreover, for all $d \geq 2$, $\frac{9}{4}(8d - 13) \leq a_d < e(8d - 13)$, $\frac{2(d-1)}{a_d} \leq \frac{8}{27}$; for all $d \geq 3$, $\frac{4(d-1)}{a_d} \leq \frac{32}{99}$; and for all $d \geq 10$, $\frac{4(d-1)}{a_d} \leq \frac{36}{67 \exp(1 - 1/132)} < \frac{1}{5}$.

*Proof.* (1) Extend $(z_j)$ periodically by $z_{j+M} = z_j$ and set $S_0 := 0$, $S_m - S_{m-1} := z_m$ for all $m \in \mathbb{Z}$, so $S_{m+M} = S_m + \Delta$. For each $h \in \mathbb{Z}$, since $S_m \to \pm\infty$ as $m \to \pm\infty$, $k(h) := \max\{m \in \mathbb{Z} : S_m \leq h\}$ is well-defined. By maximality $S_{k(h)+1} > h$, and since $z_{k(h)+1} \leq 1$, we must have $S_{k(h)} = h$. Hence $h \mapsto k(h)$ is strictly increasing and satisfies $k(h + \Delta) = k(h) + M$, so $k(0) < k(1) < \dots < k(\Delta - 1) < k(0) + M$, giving exactly $\Delta$ distinct residue classes modulo $M$. A cyclic shift starting at $k$ has all partial sums strictly positive iff $S_m > S_k$ for all $m > k$, iff $k = k(S_k)$, which selects precisely these $\Delta$ residue classes in $\{0, \dots, M-1\}$.

(2) Fix at each vertex $u \in V(G)$ an ordering of its incident edges (at most $\Delta$). Given a connected $S \ni v$ of size $n$, execute BFS inside $S$ starting from queue $Q = [v]$ and visited set $V_{\mathrm{vis}} = \{v\}$. When popping the $r$-th vertex $u_r$ ($1 \leq r \leq n$): if $r = 1$, inspect all incident edges of $v$ in order, write `1` if the other endpoint lies in $S \setminus V_{\mathrm{vis}}$ (adding it to $V_{\mathrm{vis}}$ and pushing to $Q$) and `0` otherwise, and pad with zeros to length $\Delta$; if $r \geq 2$, skip the tree edge connecting $u_r$ to its BFS parent, inspect the remaining $\leq \Delta - 1$ incident edges identically, and pad with zeros to length $\Delta - 1$. This produces a binary string $b = (b_1, \dots, b_M)$ of length $M := \Delta + (n-1)(\Delta - 1) = (\Delta - 1)n + 1$ with exactly $n - 1$ ones. Replaying the BFS deterministically from $v$ and $b$ recovers $S$ uniquely, so $S \mapsto b(S)$ is injective.

Write $s_t := \sum_{j=1}^t b_j$, $t_0 := 0$, and $t_r := r(\Delta - 1) + 1$ for $1 \leq r \leq n$. For every $1 \leq r \leq n - 1$, after $r$ vertices are popped the queue remains nonempty (since $n > r$ and $S$ is connected), so $s_{t_r} \geq r$. For any $1 \leq t \leq M - 1$, pick $r \in \{1, \dots, n\}$ with $t_{r-1} < t \leq t_r$: if $t = t_r$ (so $r \leq n - 1$), $(\Delta - 1)s_t - t \geq (\Delta - 1)r - (r(\Delta - 1) + 1) = -1 > -\Delta$; if $t < t_r$, then $t \leq r(\Delta - 1)$ and $s_t \geq s_{t_{r-1}} \geq r - 1$, so $(\Delta - 1)s_t - t \geq -(\Delta - 1) > -\Delta$. Setting $z_j := 1 - (\Delta - 1) b_{M+1-j} \in \{2-\Delta, 1\}$ gives $\sum_{j=1}^M z_j = M - (\Delta - 1)(n-1) = \Delta$, and for every $1 \leq u \leq M - 1$, $\sum_{j=1}^u z_j = \Delta + ((\Delta - 1)s_{M-u} - (M-u)) \geq 1$. By part (1), partitioning all $\binom{M}{n-1}$ binary strings of length $M$ with $n-1$ ones into cyclic-shift orbits shows that every orbit of size $s \mid M$ contains exactly $\Delta s / M$ strings with all partial sums of reversed $z$ strictly positive. Hence
$$
A_G(v, n) \leq \frac{\Delta}{M}\binom{M}{n-1} = \frac{\Delta}{M - n + 1}\binom{M - 1}{n - 1} = \frac{\Delta}{(\Delta - 2)n + 2}\binom{(\Delta - 1)n}{n - 1} = T(\Delta, n).
$$
We prove $T(\Delta, n) \leq a(\Delta)^{n-1}$ by induction on $n \geq 1$. For $n = 1$, $T(\Delta, 1) = 1 = a(\Delta)^0$. For $n \geq 1$, writing $q := \Delta - 1 \geq 3$,
$$
\frac{T(\Delta, n+1)}{T(\Delta, n)} = \frac{(qn + 1)((q-1)n + 2)}{n((q-1)n + q + 1)} \prod_{j=2}^q \frac{qn + j}{(q-1)n + j}.
$$
Each of the $q - 1$ factors in the product is strictly less than $\frac{q}{q-1}$ (since $j > 0$), and the leading factor is strictly less than $q$ because
$$
qn((q-1)n + q + 1) - (qn + 1)((q-1)n + 2) = (q-1)^2 n - 2 \geq 4n - 2 > 0.
$$
Thus $T(\Delta, n+1)/T(\Delta, n) < q (q/(q-1))^{q-1} = a(\Delta)$, completing the induction.

(3) Any $\mathcal{C}$ of size $m \geq 1$ with $\mathcal{C} \cup \ell$ connected decomposes into $k \in \{1, \dots, m\}$ distinct connected components $\mathcal{C}_1, \dots, \mathcal{C}_k$ of sizes $n_1 + \dots + n_k = m$ ($n_i \geq 1$), each containing a plaquette sharing an edge with $\ell$. By Lemma 1(1), at most $2(d-1)|\ell|$ plaquettes share an edge with $\ell$. Applying part (2) with $\Delta_d = 8d - 12$, using $\sum_{n_1+\dots+n_k=m} 1 = \binom{m-1}{k-1} \leq 2^{m-1}$, and accounting for the $k!$ orderings of the components yields
$$
\begin{aligned}
\#\{\mathcal{C} : \mathcal{C} \cup \ell \text{ conn.},\ |\mathcal{C}| = m\}
&\leq \sum_{k=1}^m \frac{1}{k!} \sum_{\substack{n_1,\dots,n_k \geq 1 \\ n_1+\dots+n_k = m}} \prod_{i=1}^k \big(2(d-1)|\ell|\, a_d^{n_i - 1}\big) \\
&= a_d^m \sum_{k=1}^m \frac{1}{k!} \binom{m-1}{k-1} \left(\frac{2(d-1)|\ell|}{a_d}\right)^k \\
&\leq \frac{1}{2}(2 a_d)^m \sum_{k=1}^m \frac{1}{k!}\left(\frac{2(d-1)|\ell|}{a_d}\right)^k
\leq \frac{1}{2}(2 a_d)^m \exp\!\left(\frac{2(d-1)}{a_d}|\ell|\right).
\end{aligned}
$$
Finally, $a_d / (8d - 13) = (1 + 1/x)^x$ with $x := 8d - 14 \geq 2$. Since $\frac{d}{dx}[x \log(1 + 1/x)] = \log(1 + 1/x) - \frac{1}{x+1} > 0$, this ratio is strictly increasing in $x$ and approaches $e$ from below, giving $\frac{9}{4} = (3/2)^2 \leq a_d/(8d-13) < e$ for all $d \geq 2$. Since $(d-1)/(8d-13) = \frac{1}{8}(1 + \frac{5}{8d-13})$ is strictly decreasing in $d$, we obtain $\frac{2(d-1)}{a_d} \leq \frac{8}{9}\cdot\frac{1}{3} = \frac{8}{27}$ ($d \geq 2$) and $\frac{4(d-1)}{a_d} \leq \frac{16}{9}\cdot\frac{2}{11} = \frac{32}{99}$ ($d \geq 3$). For $d \geq 10$, $x \geq 66$ and $\log(1 + 1/x) \geq \frac{1}{x} - \frac{1}{2x^2}$ give $a_d/(8d-13) \geq \exp(1 - 1/132)$, so $\frac{4(d-1)}{a_d} \leq \frac{36}{67 \exp(1 - 1/132)} < \frac{1}{5}$. $\square$

### String Operations and Single-Location Master Loop Equation

Let $s = (\ell_1, \dots, \ell_n) \in \mathcal{S}_\Lambda$ be non-null and let $\mathbf{e}$ be an edge occurrence in $s$ (by symmetry, say the first edge of $\ell_1$, lying on lattice edge $e \in E_\Lambda$). Define:

- **Splittings** $\mathbb{S}_+(s, \mathbf{e}), \mathbb{S}_-(s, \mathbf{e})$: for each other edge occurrence $\mathbf{e}' \neq \mathbf{e}$ in $\ell_1$ matching $e$ (resp. $e^{-1}$), write $\ell_1 = \mathbf{e} a \mathbf{e}' b$ and form $s' := ([\mathbf{e} a], [\mathbf{e}' b], \ell_2, \dots, \ell_n)$ (resp. $([a], [b], \ell_2, \dots, \ell_n)$).
- **Mergers** $\mathbb{M}_+(s, \mathbf{e}), \mathbb{M}_-(s, \mathbf{e})$: for each edge occurrence $\mathbf{e}'$ in $\ell_j$ ($2 \leq j \leq n$) matching $e$ (resp. $e^{-1}$), write $\ell_1 = \mathbf{e} a$, $\ell_j = \mathbf{e}' b$ (cyclically), and form $s' := ([\mathbf{e} a \mathbf{e}' b], \ell_2, \dots, \widehat{\ell}_j, \dots, \ell_n)$ (resp. $([a b], \ell_2, \dots, \widehat{\ell}_j, \dots, \ell_n)$, deleting $[ab]$ if null).
- **Deformations** $\mathbb{D}_+(s, \mathbf{e}), \mathbb{D}_-(s, \mathbf{e})$: for each oriented plaquette $p \in \mathcal{P}_\Lambda$ containing $e$ (resp. $e^{-1}$), write $\partial p = \mathbf{e}' c$ with $\mathbf{e}' = e$ (resp. $e^{-1}$), write $\ell_1 = \mathbf{e} a$, and form $s' := ([\mathbf{e} c \mathbf{e} a], \ell_2, \dots, \ell_n)$ (resp. $([c a], \ell_2, \dots, \ell_n)$, deleting $[ca]$ if null). Note that $\mathbb{S}_\pm, \mathbb{M}_\pm, \mathbb{D}_\pm$ are understood as multisets (indexed by the partner edge $\mathbf{e}'$ or plaquette $p$, though on simple plaquettes and distinct occurrences no duplicate ambiguity arises in the sum).

Note that every string operation preserves membership in $\mathcal{S}_\Lambda$, and in the negative splitting case $[a], [b]$ are both nonempty because $\ell_1$ has no backtracks (every nonempty word reducing to the identity in the free group contains an adjacent inverse pair $f f^{-1}$ inside the word, so neither $a$ nor $b$ can reduce to the null loop even under cyclic backtrack erasure).

### Lemma 3 (Self-Contained Single-Location Master Loop Equation and Balance Vanishing)

Let $N \geq 1$, $\beta \geq 0$, and for each $p \in \mathcal{P}_\Lambda^+$ let $\rho_p \in C^1(\mathbb{R}; \mathbb{R})$.

(a) *(Master loop equation.)* For every non-null $s = (\ell_1, \dots, \ell_n) \in \mathcal{S}_\Lambda$ and every edge occurrence $\mathbf{e}$ of $s$ (say the first edge of $\ell_1$, on lattice edge $e \in E_\Lambda$),
$$
\begin{aligned}
\int W_s(U) \prod_{p \in \mathcal{P}_\Lambda^+} \rho_p(x_p)\, dU
&= -\sum_{s' \in \mathbb{S}_+(s, \mathbf{e})} \int W_{s'}(U) \prod_p \rho_p(x_p)\, dU
   +\sum_{s' \in \mathbb{S}_-(s, \mathbf{e})} \int W_{s'}(U) \prod_p \rho_p(x_p)\, dU \\
&\quad -\frac{1}{N^2}\sum_{s' \in \mathbb{M}_+(s, \mathbf{e})} \int W_{s'}(U) \prod_p \rho_p(x_p)\, dU
       +\frac{1}{N^2}\sum_{s' \in \mathbb{M}_-(s, \mathbf{e})} \int W_{s'}(U) \prod_p \rho_p(x_p)\, dU \\
&\quad -\frac{\beta}{N}\sum_{\substack{s' \in \mathbb{D}_+(s, \mathbf{e}) \\ s' = s \oplus_{\mathbf{e}} p_0}} \int W_{s'}(U)\, \rho_{|p_0|}'(x_{|p_0|}) \prod_{q \neq |p_0|} \rho_q(x_q)\, dU \\
&\quad +\frac{\beta}{N}\sum_{\substack{s' \in \mathbb{D}_-(s, \mathbf{e}) \\ s' = s \ominus_{\mathbf{e}} p_0}} \int W_{s'}(U)\, \rho_{|p_0|}'(x_{|p_0|}) \prod_{q \neq |p_0|} \rho_q(x_q)\, dU,
\end{aligned}
$$
where $x_p := 2\beta \operatorname{Re}\operatorname{Tr}(U_p)$.

(b) *(Balance vanishing.)* If $s \in \mathcal{S}_\Lambda$ and $J : \mathcal{P}_\Lambda \to \mathbb{N}$ are such that $(s, J)$ is not balanced, then $\int W_s(U) \prod_{p \in \mathcal{P}_\Lambda} \operatorname{Tr}(U_p)^{J(p)}\, dU = 0$.

(c) *(Minimal balancing support.)* If $(s, J)$ is balanced and $S \subseteq \operatorname{supp}(J)$ is the union of all connected components of $\operatorname{supp}(J)$ (identifying opposite orientations: two oriented plaquettes are adjacent if they share an unoriented edge) containing at least one plaquette that shares an edge with $s$, then $|\{|p| : p \in S\}| \geq \underline{\operatorname{area}}(s)$ (and hence also $|S| \geq \underline{\operatorname{area}}(s)$).

*Proof.* (a) This direct Lie-derivative proof avoids Weingarten calculus and holomorphy assumptions entirely (compare `arXiv:2505.16585v3` Proposition 2.17 and `arXiv:2307.06790` Theorem 5.7, which builds on the single-location word recursion Proposition 5.3). Take the orthonormal basis $\mathcal{B}$ of the skew-Hermitian Lie algebra $\mathfrak{u}(N)$ under $\langle X, Y \rangle = -\operatorname{Tr}(XY)$ consisting of $i E_{aa}$ ($1 \leq a \leq N$), $\frac{1}{\sqrt{2}}(E_{ab} - E_{ba})$, and $\frac{i}{\sqrt{2}}(E_{ab} + E_{ba})$ ($1 \leq a < b \leq N$). Direct entrywise summation yields the $\mathfrak{u}(N)$ completeness (Casimir) identity:
$$
\sum_{X \in \mathcal{B}} X_{ab} X_{cd} = -\delta_{ad}\delta_{bc} \qquad \forall\, a, b, c, d \in \{1, \dots, N\}.
$$
(For $a = b = c = d$, only $i E_{aa}$ contributes $i^2 = -1$; for $a \neq b$, $\frac{1}{2}(E_{ab}-E_{ba})^{\otimes 2} - \frac{1}{2}(E_{ab}+E_{ba})^{\otimes 2} = -E_{ab}\otimes E_{ba} - E_{ba}\otimes E_{ab}$; all other terms vanish.) Thus for any $N \times N$ matrices $A, B$,
$$
\sum_{X \in \mathcal{B}} \operatorname{Tr}(X A X B) = -\operatorname{Tr}(A)\operatorname{Tr}(B), \qquad
\sum_{X \in \mathcal{B}} \operatorname{Tr}(X A)\operatorname{Tr}(X B) = -\operatorname{Tr}(A B), \qquad
\sum_{X \in \mathcal{B}} X^2 = -N I_N.
$$
Set $V := U_e \in \mathrm{U}(N)$; whether $e \in E_\Lambda^+$ or $e^{-1} \in E_\Lambda^+$, $V$ is Haar-distributed and independent of all remaining edges (since inversion preserves Haar measure on $\mathrm{U}(N)$). Write $\ell_1 = \mathbf{e} a$, $F := \prod_{j=2}^n W_{\ell_j}(U) \cdot \prod_{p \in \mathcal{P}_\Lambda^+} \rho_p(x_p)$, and for each $X \in \mathcal{B}$ define
$$
G_X(V) := \frac{1}{N} \operatorname{Tr}(X V U_a)\, F(U)\big|_{U_e = V}.
$$
By left-invariance of Haar measure, $\int G_X(e^{tX} V)\, dV = \int G_X(V)\, dV$ for all $t \in \mathbb{R}$. Because $\mathrm{U}(N)$ is compact and $\rho_p \in C^1$, differentiating at $t = 0$ under the integral sign (dominated convergence) and summing over $X \in \mathcal{B}$ gives $\sum_{X \in \mathcal{B}} \int \left.\frac{d}{dt}\right|_{t=0} G_X(e^{tX} V)\, dU = 0$. Using $(e^{tX} V)'|_{t=0} = XV$ and $((e^{tX} V)^{-1})'|_{t=0} = -V^{-1}X$, apply the Leibniz rule to every occurrence of $V$ and $V^{-1}$:

1. *First factor $V$ (at $\mathbf{e}$):* $\frac{1}{N}\sum_X \operatorname{Tr}(X^2 V U_a) F = -\operatorname{Tr}(V U_a) F = -N W_s(U) \prod_p \rho_p(x_p)$.
2. *Another $V$ in $U_a$ (write $a = a_1 \mathbf{e}' a_2$):* $\frac{1}{N}\sum_X \operatorname{Tr}(X V U_{a_1} X V U_{a_2}) F = -\frac{1}{N}\operatorname{Tr}(V U_{a_1})\operatorname{Tr}(V U_{a_2}) F = -N W_{[\mathbf{e}a_1]} W_{[\mathbf{e}'a_2]} F = -N W_{s'}(U) \prod_p \rho_p(x_p)$ ($s' \in \mathbb{S}_+$).
3. *A $V^{-1}$ in $U_a$ (write $a = a_1 \mathbf{e}' a_2$):* $\frac{1}{N}\sum_X \operatorname{Tr}(X V U_{a_1}(-V^{-1}X) U_{a_2}) F = +\frac{1}{N}\operatorname{Tr}(U_{a_1})\operatorname{Tr}(U_{a_2}) F = +N W_{s'}(U) \prod_p \rho_p(x_p)$ ($s' \in \mathbb{S}_-$).
4. *A $V$ in $\ell_j$ ($j \geq 2$, cyclically $\ell_j = \mathbf{e}' b$):* $\frac{1}{N^2}\sum_X \operatorname{Tr}(X V U_a)\operatorname{Tr}(X V U_b) = -\frac{1}{N^2}\operatorname{Tr}(V U_a V U_b) = -\frac{1}{N} W_{[\mathbf{e}a\mathbf{e}'b]}$, contributing $-\frac{1}{N} W_{s'}(U) \prod_p \rho_p(x_p)$ ($s' \in \mathbb{M}_+$).
5. *A $V^{-1}$ in $\ell_j$ ($j \geq 2$, cyclically $\ell_j = \mathbf{e}' b$):* $\frac{1}{N^2}\sum_X \operatorname{Tr}(X V U_a)\operatorname{Tr}(-V^{-1} X U_b) = +\frac{1}{N^2}\operatorname{Tr}(U_a U_b) = +\frac{1}{N} W_{[ab]}$, contributing $+\frac{1}{N} W_{s'}(U) \prod_p \rho_p(x_p)$ ($s' \in \mathbb{M}_-$).
6. *A factor $\rho_{p_0}(x_{p_0})$ with $p_0 \in \mathcal{P}_\Lambda^+$ containing $e$ or $e^{-1}$:* pick the orientation $q_0 \in \{p_0, p_0^{-1}\}$ containing $e$, write $\partial q_0 = \mathbf{e}' c$ ($\mathbf{e}' = e$), and note $x_{p_0} = \beta(\operatorname{Tr}(V U_c) + \operatorname{Tr}(U_c^{-1} V^{-1}))$. Since $p_0$ is a simple $4$-cycle, $V$ appears once and $V^{-1}$ once in $x_{p_0}$. Differentiating gives $\beta \rho_{p_0}'(x_{p_0}) \cdot \frac{1}{N}\sum_X \operatorname{Tr}(XVU_a)\big(\operatorname{Tr}(XVU_c) - \operatorname{Tr}(U_c^{-1}V^{-1}X)\big) = \beta \rho_{p_0}'(x_{p_0})\big(-\frac{1}{N}\operatorname{Tr}(V U_c V U_a) + \frac{1}{N}\operatorname{Tr}(U_c^{-1} U_a)\big) = \beta \rho_{p_0}'(x_{p_0})(-W_{s \oplus_{\mathbf{e}} q_0} + W_{s \ominus_{\mathbf{e}} q_0^{-1}})$.

Move term 1 to the left-hand side and divide by $N$. This yields the claimed identity.

(b) Choose $e_0 \in E_\Lambda^+$ with $m := n_{e_0}(s, J) - n_{e_0^{-1}}(s, J) \neq 0$, and pick $\theta \in [0, 2\pi)$ with $e^{i\theta m} \neq 1$. Replacing $U_{e_0}$ by $e^{i\theta} U_{e_0}$ preserves product Haar measure and multiplies the integrand by $e^{i\theta m}$, forcing the integral to vanish.

(c) Write $J = J_1 + J_2$ with $J_1 := J \mathbf{1}_S$. Since no plaquette in $\operatorname{supp}(J_2)$ shares an edge with $s$ or with $\operatorname{supp}(J_1)$, the balance condition for $(s, J)$ decouples edgewise into balance of $(s, J_1)$ and balance of $(\varnothing_x, J_2)$. Canceling $\min(J_1(p), J_1(p^{-1}))$ copies of both $p$ and $p^{-1}$ for every $p \in \mathcal{P}_\Lambda^+$ preserves balance (since $\delta_p + \delta_{p^{-1}}$ contributes zero net count on every edge) and yields a count $\widehat{J}_1$ with at most one orientation of each unoriented plaquette in $\operatorname{supp}(\widehat{J}_1)$. Hence $|S| \geq |\{|p| : p \in S\}| \geq |\operatorname{supp}(\widehat{J}_1)| \geq \underline{\operatorname{area}}(s)$. $\square$

### Lemma 4 (Elementary Truncated-Exponential Bounds)

Let $B \geq 3$ be an odd integer, $X \geq 0$, and $r \in (0, 1/4)$ satisfy $X/B \leq r$. Set $\exp_k(x) := \sum_{j=0}^k x^j/j!$ and $\tau_B(x) := e^x - \exp_B(x) = \sum_{j=B+1}^\infty x^j/j!$. Suppose
$$
\frac{2 e r}{1 - r} < 1, \qquad
\frac{2}{1 - 2r}\big(e^r \sqrt{2 e r}\big)^B \leq \rho^{-1} - 1, \qquad
2 \leq \big(e^{-2r} \rho^{-1/2}\big)^B
$$
for some $\rho \in (0, 1)$ with $e^r \sqrt{2er} < 1$ and $e^{-2r} \rho^{-1/2} > 1$. Then for all $x \in [-X, X]$:

1. $\frac{1}{2} e^{-X} \leq \exp_B(x) \leq e^x$.
2. $|\tau_B(x)| \leq e^{-\kappa B} \exp_B(x)$, where $\kappa := -\log(e^{1+r} r) > 0$.
3. $|\exp_k(x)| \leq \rho^{-(B-k)} \exp_B(x)$ for every integer $0 \leq k \leq B$.

*Proof.* First observe that $e^k > k^k / k!$ for every integer $k \geq 1$, hence $1/k! < (e/k)^k$.

(1) Because $B$ is odd, $B + 1$ is even so $x^{B+1} \geq 0$, and since $X/(B+2) < r < 1/4$,
$$
\tau_B(x) = \frac{x^{B+1}}{(B+1)!} + \sum_{j=B+2}^\infty \frac{x^j}{j!}
\geq \frac{x^{B+1}}{(B+1)!}\left(1 - \sum_{m=1}^\infty \left(\frac{X}{B+2}\right)^m\right)
\geq \frac{2}{3}\frac{x^{B+1}}{(B+1)!} \geq 0,
$$
proving $\exp_B(x) \leq e^x$. For the upper bound on $|\tau_B(x)|$, since $X/(B+1) < X/B \leq r$,
$$
|\tau_B(x)| \leq \sum_{j=B+1}^\infty \frac{X^j}{j!} \leq \frac{X^{B+1}}{(B+1)!}\frac{1}{1 - r} \leq \frac{(er)^{B+1}}{1 - r}.
$$
Using $e^X = e^{(X/B)B} \leq e^{rB}$ and $\frac{2er}{1-r} < 1$ (which gives $er < \frac{1-r}{2} < \frac{1}{2}$, and since $r < \frac{1}{4}$ implies $e^r < 2$, we have $e^{1+r} r < 1$), we obtain
$$
\frac{|\tau_B(x)|}{e^{-X}} \leq \frac{er}{1-r} \big(e^{1+r} r\big)^B < \frac{1}{2},
$$
so $\exp_B(x) = e^x - \tau_B(x) \geq e^{-X} - |\tau_B(x)| \geq \frac{1}{2} e^{-X} > 0$.

(2) Dividing the tail bound by $\exp_B(x) \geq \frac{1}{2} e^{-rB}$ gives
$$
\frac{|\tau_B(x)|}{\exp_B(x)} \leq \frac{2er}{1-r}\big(e^{1+r} r\big)^B \leq \big(e^{1+r} r\big)^B = e^{-\kappa B}.
$$

(3) If $k = B$ there is nothing to prove. Since $B$ is odd, split at $k_0 := (B+1)/2$.
- *Case $\frac{B+1}{2} \leq k \leq B - 1$:* Then $k + 1 > B/2$, so $X/(k+1) \leq 2X/B \leq 2r$, and since $2er < 1 - r < 1$,
  $$
  |\exp_k(x) - \exp_B(x)| \leq \sum_{j=k+1}^B \frac{X^j}{j!} \leq \frac{(2er)^{k+1}}{1 - 2r} \leq \frac{(2er)^{B/2}}{1 - 2r}.
  $$
  Dividing by $\exp_B(x) \geq \frac{1}{2} e^{-rB}$ gives $|\exp_k(x) - \exp_B(x)| \leq \frac{2}{1-2r}(e^r \sqrt{2er})^B \exp_B(x) \leq (\rho^{-1} - 1)\exp_B(x)$. By the triangle inequality, $|\exp_k(x)| \leq \rho^{-1} \exp_B(x) \leq \rho^{-(B-k)} \exp_B(x)$.
- *Case $0 \leq k \leq \frac{B-1}{2}$:* Then $B - k \geq \frac{B+1}{2} > \frac{B}{2}$, and $|\exp_k(x)| \leq \sum_{j=0}^k X^j/j! \leq e^X \leq 2 e^{2X} \exp_B(x) \leq 2 e^{2rB} \exp_B(x) \leq \rho^{-B/2} \exp_B(x) \leq \rho^{-(B-k)} \exp_B(x)$. $\square$

---

## 3. Small-$N$ Regime: Self-Contained High-Temperature Bijection

### Proposition 5 (Elementary Area Law for Any $N \geq 1$ at Small $N\beta$)

Let $d \geq 2$, $L \geq 1$, $N \geq 1$, $\beta \geq 0$, and put $x := 2N\beta$. Define
$$
c_{\mathrm{per}}^S := 2(d-1)\!\left(\frac{1}{a_d} + x\right), \qquad
q_S := 2 a_d (e^x - 1) \exp\!\big((8d - 11)x + 2 c_{\mathrm{per}}^S\big).
$$
If $q_S < 1$, then for every rectangular loop $\ell \subseteq \Lambda = [-L, L]^d \cap \mathbb{Z}^d$,
$$
\big|\langle W_\ell \rangle_{\Lambda, \beta, N}\big| \leq \frac{e^{2 c_{\mathrm{per}}^S}}{2(1 - q_S)} \exp\!\big(-(-\log q_S)\,\operatorname{area}(\ell)\big).
$$

*Proof.* Set $S_p := 2\beta \operatorname{Re}\operatorname{Tr}(U_p) \in [-x, x]$ and $g_p := e^{S_p} - 1$, so $e^{S_p} = 1 + g_p$ and $|g_p| \leq e^x - 1$ (since $|e^u - 1| \leq e^{|u|} - 1$ for all $u \in \mathbb{R}$). For any subset $A \subseteq \mathcal{P}_\Lambda^+$ with $A \cup \ell$ connected, let $D(A) := \{p \in \mathcal{P}_\Lambda^+ \setminus A : p \text{ shares an edge with } \ell \text{ or } A\}$. We claim the exact algebraic identity
$$
\prod_{p \in \mathcal{P}_\Lambda^+} e^{S_p} = \sum_{\substack{A \subseteq \mathcal{P}_\Lambda^+ \\ A \cup \ell \text{ conn.}}} \left(\prod_{p \in A} g_p\right) \left(\prod_{p \in \mathcal{P}_\Lambda^+ \setminus (A \cup D(A))} e^{S_p}\right).
$$
Indeed, expanding $\prod_{p \notin A \cup D(A)} (1 + g_p) = \sum_{B \subseteq \mathcal{P}_\Lambda^+ \setminus (A \cup D(A))} \prod_{p \in B} g_p$, the map $(A, B) \mapsto S := A \sqcup B$ is a bijection onto all subsets $S \subseteq \mathcal{P}_\Lambda^+$: given any $S$, $A$ is uniquely recovered as the union of all connected components of $S$ containing a plaquette sharing an edge with $\ell$, and $B = S \setminus A$ necessarily avoids $D(A)$ (otherwise a plaquette of $B$ would share an edge with $A$ or $\ell$, contradicting the definition of $A$).

For each fixed $A$ with $A \cup \ell$ connected, no edge in $\ell$ or in any plaquette of $A$ lies in any plaquette of $\mathcal{P}_\Lambda^+ \setminus (A \cup D(A))$. Hence the numerator integral factorizes:
$$
\int W_\ell(U) \left(\prod_{p \in A} g_p\right)\left(\prod_{p \notin A \cup D(A)} e^{S_p}\right) dU
= \left(\int W_\ell(U) \prod_{p \in A} g_p\, dU\right) Z_{\Lambda, A \cup D(A)},
$$
where $Z_{\Lambda, A \cup D(A)} := \int \prod_{p \notin A \cup D(A)} e^{S_p}\, dU$. We claim the first factor vanishes whenever $|A| < \operatorname{area}(\ell)$. Indeed, expanding each $g_p = \sum_{k_p \geq 1} \frac{\beta^{k_p}}{k_p!}(\operatorname{Tr}(U_p) + \operatorname{Tr}(U_{p^{-1}}))^{k_p}$ (uniformly and absolutely convergent on the compact group $\mathrm{U}(N)^{E_\Lambda^+}$) produces a sum of integrals $\int W_\ell(U) \prod_{q \in \mathcal{P}_\Lambda} \operatorname{Tr}(U_q)^{J(q)}\, dU$ with $\operatorname{supp}(J) \subseteq o(A)$. By Lemma 3(b), a term can be nonzero only if $(\ell, J)$ is balanced. Canceling $\min(J(p), J(p^{-1}))$ copies of both $p$ and $p^{-1}$ for every $p \in A$ preserves balance (since $\delta_p + \delta_{p^{-1}}$ contributes zero net count on every edge) and yields a count $\widehat{J}$ with $|\operatorname{supp}(\widehat{J})| \leq |A|$ such that $(\ell, \widehat{J})$ is balanced; thus $|A| \geq |\operatorname{supp}(\widehat{J})| \geq \underline{\operatorname{area}}(\ell) = \operatorname{area}(\ell)$ by Lemma 1(3).

For the surviving terms ($|A| \geq \operatorname{area}(\ell) \geq 1$), since $|W_\ell(U)| \leq 1$, $|g_p| \leq e^x - 1$, and $e^{S_p} \geq e^{-x}$ pointwise for every $p \in A \cup D(A)$, we have $Z_{\Lambda, A \cup D(A)} / Z_{\Lambda, \beta, N} \leq e^{x |A \cup D(A)|}$. By Lemma 1(1), $|D(A)| \leq 2(d-1)|\ell| + (8d - 12)|A|$, so $|A \cup D(A)| \leq 2(d-1)|\ell| + (8d - 11)|A|$. Applying Lemma 2(3) and Lemma 1(3) ($|\ell| \leq 2\,\operatorname{area}(\ell) + 2$),
$$
\begin{aligned}
\big|\langle W_\ell \rangle_{\Lambda, \beta, N}\big|
&\leq \sum_{m = \operatorname{area}(\ell)}^{\infty} \frac{1}{2}(2a_d)^m e^{\frac{2(d-1)}{a_d}|\ell|}\, (e^x - 1)^m e^{2(d-1)x|\ell| + (8d-11)xm} \\
&= \frac{1}{2} e^{c_{\mathrm{per}}^S |\ell|} \sum_{m = \operatorname{area}(\ell)}^\infty \big(2a_d(e^x - 1)e^{(8d-11)x}\big)^m \\
&\leq \frac{1}{2} e^{2 c_{\mathrm{per}}^S} \sum_{m = \operatorname{area}(\ell)}^\infty q_S^m
= \frac{e^{2 c_{\mathrm{per}}^S}}{2(1 - q_S)}\, q_S^{\operatorname{area}(\ell)}. \quad \square
\end{aligned}
$$

---

## 4. Large-$N$ Regime: Truncated Model, Revival Contraction, and Bad-Plaquette Reduction

Throughout this section, fix $d \geq 2$, $L \geq 1$, $N \geq 1$, $\beta > 0$, an odd integer $B \geq 3$, and a rectangular loop $\ell \subseteq \Lambda = [-L, L]^d \cap \mathbb{Z}^d$. Assume $X := 2N\beta$ and $r \in (0, 1/4)$ satisfy $X/B \leq r$ and the hypotheses of Lemma 4 for some $\rho \in (0, 1)$, so that $\frac{1}{2} e^{-X} \leq \exp_B(x) \leq e^x$, $|\tau_B(x)| \leq e^{-\kappa B} \exp_B(x)$, and $|\exp_k(x)| \leq \rho^{-(B-k)} \exp_B(x)$ for all $|x| \leq X$ and $0 \leq k \leq B$.

### 4.1 Splitting Complexity and Operation Counts

For a non-null string $s = (\ell_1, \dots, \ell_n) \in \mathcal{S}_\Lambda$, define its *splitting complexity* $\iota(s) := \frac{|s|}{4} - n$; for null loops set $\iota(\varnothing_x) := 0$. Every nonempty backtrack-free closed loop on the bipartite graph $\mathbb{Z}^d$ has even length $\geq 4$, so $\iota(s) \geq 0$ for all $s \in \mathcal{S}_\Lambda$. For a rectangular loop $\ell$, $\iota(\ell) = \frac{|\ell|}{4} - 1$.

### Lemma 6 (Splitting Complexity and Sharpened Operation Counts)

Let $s = (\ell_1, \dots, \ell_n) \in \mathcal{S}_\Lambda$ be non-null and $\mathbf{e}$ be an edge occurrence in $\ell_1$, on lattice edge $e \in E_\Lambda$.

1. *(Splittings.)* For all $s' \in \mathbb{S}_+(s, \mathbf{e})$, $\iota(s') \leq \iota(s) - 1$. For all $s' \in \mathbb{S}_-(s, \mathbf{e})$, $\iota(s') \leq \iota(s) - \frac{3}{2} \leq \iota(s) - 1$.
2. *(Mergers.)* For all $s' \in \mathbb{M}_+(s, \mathbf{e})$, $\iota(s') \leq \iota(s) + 1$. For all $s' \in \mathbb{M}_-(s, \mathbf{e})$, $\iota(s') \leq \iota(s) + \frac{1}{2} \leq \iota(s) + 1$.
3. *(Deformations — asymmetric sharpening.)* For all $s' \in \mathbb{D}_+(s, \mathbf{e})$, $\iota(s') \leq \iota(s) + 1$. For all $s' \in \mathbb{D}_-(s, \mathbf{e})$, $\iota(s') \leq \iota(s) + \frac{1}{2}$.
4. *(Coupled operation counts.)* Let $K : \mathcal{P}_\Lambda^+ \to \mathbb{N}$ satisfy $n_{|e|}(s, K) \leq 1 + 2(d-1)B$. Then
   $$
   |\mathbb{S}_\pm(s, \mathbf{e})| + |\mathbb{M}_\pm(s, \mathbf{e})| \leq 2(d-1)B, \qquad
   |\mathbb{D}_+(s, \mathbf{e})| \leq 2(d-1), \qquad
   |\mathbb{D}_-(s, \mathbf{e})| \leq 2(d-1).
   $$
   (Here $\mathbb{S}_\pm := \mathbb{S}_+ \sqcup \mathbb{S}_-$ and $\mathbb{M}_\pm := \mathbb{M}_+ \sqcup \mathbb{M}_-$.)

*Proof.* (1) Positive splitting replaces $\ell_1 = \mathbf{e} a \mathbf{e}' b$ by $([\mathbf{e}a], [\mathbf{e}'b])$, giving $|s'| \leq |s|$ and $n' = n + 1$, so $\iota(s') \leq \iota(s) - 1$. Negative splitting replaces $\ell_1$ by $([a], [b])$, both nonempty, giving $|s'| \leq |s| - 2$ and $n' = n + 1$, so $\iota(s') \leq \iota(s) - \frac{3}{2}$.

(2) Positive merger replaces $(\ell_1, \ell_j)$ by $[\mathbf{e} a \mathbf{e}' b]$, giving $|s'| \leq |s|$ and $n' = n - 1$, so $\iota(s') \leq \iota(s) + 1$. Negative merger replaces $(\ell_1, \ell_j)$ by $[ab]$: if $[ab]$ is nonempty, $|s'| \leq |s| - 2$ and $n' = n - 1$, so $\iota(s') \leq \iota(s) + \frac{1}{2}$; if $[ab]$ is null, then since $|\ell_1|, |\ell_j| \geq 4$, $|s'| \leq |s| - 8$ and $n' = n - 2$, so $\iota(s') \leq \iota(s)$.

(3) Positive deformation replaces $\ell_1 = \mathbf{e} a$ by $[\mathbf{e} c \mathbf{e} a]$ with $|c| = 3$, so $|s'| \leq |s| + 4$ and $n' = n$, giving $\iota(s') \leq \iota(s) + 1$. Negative deformation replaces $\ell_1 = \mathbf{e} a$ by $[ca]$ with $|c| = 3$: if $[ca]$ is nonempty, $|[ca]| \leq 3 + |a| = |\ell_1| + 2$ (correcting the `$+3$` typo in `arXiv:2505.16585v3` line 902), so $\iota(s') \leq \iota(s) + \frac{1}{2}$; if $[ca]$ is null, $|s'| \leq |s| - 4$ and $n' = n - 1$, so $\iota(s') \leq \iota(s)$.

(4) Let $k_i$ be the number of occurrences of $e$ or $e^{-1}$ in $\ell_i$. Each splitting pairs $\mathbf{e}$ with a distinct other occurrence in $\ell_1$ (at most $k_1 - 1$ choices), and each merger pairs $\mathbf{e}$ with a distinct occurrence in $\bigcup_{i=2}^n \ell_i$ (at most $\sum_{i=2}^n k_i$ choices). Thus $|\mathbb{S}_\pm| + |\mathbb{M}_\pm| \leq \sum_{i=1}^n k_i - 1 \leq n_{|e|}(s, K) - 1 \leq 2(d-1)B$. Each of the at most $2(d-1)$ positively oriented plaquettes containing $|e|$ (Lemma 1(1)) has one orientation containing $e$ (contributing to $\mathbb{D}_+$) and the opposite orientation containing $e^{-1}$ (contributing to $\mathbb{D}_-$), so $|\mathbb{D}_+| \leq 2(d-1)$ and $|\mathbb{D}_-| \leq 2(d-1)$. $\square$

### 4.2 Proof of Theorem 3(b) (Sharpened Truncated Model)

Define $\Omega_B := \{(s, K) : s \in \mathcal{S}_\Lambda,\ K \leq B,\ \max_{e \in E_\Lambda^+} n_e(s, K) \leq 1 + 2(d-1)B\}$. This set is finite (since $|s|$ and $K$ are bounded on the finite lattice $\Lambda$), and $(\ell, B) \in \Omega_B$ because the simple loop $\ell$ visits each edge at most once and each edge lies in at most $2(d-1)$ plaquettes. Set $\phi_B(s, K) := \int W_s(U) \prod_{p \in \mathcal{P}_\Lambda^+} \exp_{K(p)}(x_p)\, dU$, so $\phi_B(\varnothing_x, B) = Z_{\Lambda, \beta, N, B} > 0$ and $\langle W_\ell \rangle_{\Lambda, \beta, N, B} = \phi_B(\ell, B) / Z_{\Lambda, \beta, N, B}$.

Each operation in $\mathbb{S}_\pm, \mathbb{M}_\pm, \mathbb{D}_\pm$ (where for deformation by $p_0$ we require $K(|p_0|) \geq 1$ and replace $K(|p_0|)$ by $K(|p_0|) - 1$) maps $\Omega_B$ into $\Omega_B$: splittings and mergers do not increase $n_e(s, K)$ (negative ones decrease it by $2$, plus backtrack erasure), positive deformation by $p_0$ adds $1$ to $s$ and subtracts $1$ from $K(|p_0|)$ on all four edges of $p_0$ (net $0$, before backtrack erasure), and negative deformation removes $e$ from $s$ and $K(|p_0|)$ (net $-2$ on $e$, net $0$ on the other three edges, before backtrack erasure). For any string or plaquette count, write $c(\cdot) : E_\Lambda^+ \to \mathbb{Z}$ for its signed edge current ($f \mapsto n_f - n_{f^{-1}}$), which is invariant under backtrack erasure, cyclic backtrack erasure, and null-loop deletion; thus $(s, J)$ is balanced iff $c(s) + c(J) = 0$. For any $s' \in \mathbb{S}_\pm \cup \mathbb{M}_\pm$, $c(s') = c(s)$, so $(s', J)$ is balanced iff $(s, J)$ is balanced and $\operatorname{area}(s') = \operatorname{area}(s)$. For $s'$ a deformation of $s$ by an oriented plaquette $p_0$, we have $c(s') = c(s) + c(\partial p_0)$ in both cases: in a positive deformation ($s' = [\mathbf{e} c \mathbf{e} a]$ with $\partial p_0 = e c$, $\ell_1 = e a$), $c(\mathbf{e} c \mathbf{e} a) = c(\partial p_0) + c(\ell_1)$; in a negative deformation ($s' = [c a]$ with $\partial p_0 = e^{-1} c$, $\ell_1 = e a$), $c(e^{-1}) + c(e) = 0$ yields $c(c a) = (c(e^{-1}) + c(c)) + (c(e) + c(a)) = c(\partial p_0) + c(\ell_1)$. Consequently, $(s', J')$ balanced implies $c(s) + c(J' + \delta_{p_0}) = c(s') + c(J') = 0$, so $(s, J' + \delta_{p_0})$ is balanced (for example, deforming $s = (p)$ negatively by $p_0 = p^{-1}$ produces $\varnothing_x$, balanced with $J' = 0$, and $((p), \delta_{p^{-1}})$ is balanced whereas $((p), \delta_p)$ has doubled edge current $2 c(\partial p) \neq 0$ and is unbalanced). Therefore $\operatorname{area}(s) \leq \operatorname{area}(s') + 1$.

Take $\lambda := N^{-1}$, $\gamma := \frac{2(d-1)(1 + N^{-1/2})}{\rho(\theta - 2(d-1)B/N)} \beta$ (assuming $\gamma \leq 1$; otherwise $|W_\ell| \leq 1$ suffices), and define $\|f\|_{\lambda, \gamma^{-1}, \rho} := \sup_{(s, K) \in \Omega_B} \lambda^{\iota(s)} \gamma^{-\operatorname{area}(s)} \rho^{B - K} |f(s, K)|$ (where $\rho^{B-K} := \prod_{p \in \mathcal{P}_\Lambda^+} \rho^{B - K(p)}$). Applying Lemma 3(a) with $\rho_p = \exp_{K(p)}$ (noting $\exp_k' = \exp_{k-1}$ for $k \geq 1$ and $\exp_0' = 0$) at the first edge $\mathbf{e}_s$ of every non-null $s$, and bounding each term via Lemma 6:
- Splittings and mergers: $\lambda |\mathbb{S}_\pm| + \frac{1}{\lambda N^2} |\mathbb{M}_\pm| = \frac{1}{N}(|\mathbb{S}_\pm| + |\mathbb{M}_\pm|) \leq \frac{2(d-1)B}{N}$.
- Deformations: each $(s', K') \in \mathbb{D}_+$ contributes at most $\frac{\beta}{N} \lambda^{-1} \gamma^{-1} \rho^{-1} = \frac{\beta}{\gamma \rho}$, and each $(s', K') \in \mathbb{D}_-$ contributes at most $\frac{\beta}{N} \lambda^{-1/2} \gamma^{-1} \rho^{-1} = \frac{\beta N^{-1/2}}{\gamma \rho}$. By Lemma 6(4), their sum is at most $\frac{2(d-1)(1 + N^{-1/2})\beta}{\gamma \rho} = \theta - \frac{2(d-1)B}{N}$.
- Null loops: by Lemma 4(3), $\rho^{B - K} |\phi_B(\varnothing_x, K)| \leq \int \prod_{p \in \mathcal{P}_\Lambda^+} \rho^{B - K(p)} |\exp_{K(p)}(x_p)|\, dU \leq Z_{\Lambda, \beta, N, B}$.

Combining yields $\|\phi_B\|_{\lambda, \gamma^{-1}, \rho} \leq \theta \|\phi_B\|_{\lambda, \gamma^{-1}, \rho} + Z_{\Lambda, \beta, N, B}$. Since $\Omega_B$ is finite, $\|\phi_B\|_{\lambda, \gamma^{-1}, \rho} < \infty$, so $\|\phi_B\|_{\lambda, \gamma^{-1}, \rho} \leq \frac{1}{1-\theta} Z_{\Lambda, \beta, N, B}$. Evaluating at $(\ell, B) \in \Omega_B$ gives Theorem 3(b). $\square$

### 4.3 Modified Master Loop Equation for a Fixed Bad-Plaquette Set $P$

Fix a subset $P \subseteq \mathcal{P}_\Lambda^+$ of *bad* plaquettes; plaquettes in $\mathcal{P}_\Lambda^+ \setminus P$ are *good*. An edge $e \in E_\Lambda$ is *good* if no bad plaquette contains $e$ or $e^{-1}$. For any $Q \subseteq P$, define its good plaquette boundary
$$
\partial Q := \{p \in \mathcal{P}_\Lambda^+ \setminus P : p \sim p' \text{ for some } p' \in Q\}.
$$
By Lemma 1(1), $|\partial Q| \leq (8d - 12)|Q|$ and $|o(\partial Q)| = 2|\partial Q| \leq 2(8d - 12)|Q| < 16(d-1)|Q|$.

For a string $s \in \mathcal{S}_\Lambda$ and a good-plaquette count $K : \mathcal{P}_\Lambda^+ \setminus P \to \mathbb{N}$ (extended by convention so $B - K$ is supported on $\mathcal{P}_\Lambda^+ \setminus P$, zero on $P$), define
$$
\phi(s, K) := \int W_s(U) \prod_{p \in \mathcal{P}_\Lambda^+ \setminus P} \exp_{K(p)}(x_p) \prod_{p \in P} \tau_B(x_p)\, dU,
$$
and set $Z_{\Lambda, P} := \phi(\varnothing_x, B) = \int \prod_{p \in \mathcal{P}_\Lambda^+ \setminus P} \exp_B(x_p) \prod_{p \in P} \tau_B(x_p)\, dU$. Because $B$ is odd, $\exp_B(x_p) > 0$ and $\tau_B(x_p) \geq 0$ pointwise by Lemma 4(1) and its proof, so $Z_{\Lambda, P} \geq 0$.

A non-null string $s$ is *stuck* in $\tilde{Q} \subseteq P$ if $\tilde{Q}$ is the union of all connected components of $P$ (in $G_{\mathcal{P}}$) containing a plaquette sharing an edge with $s$, and every edge of $s$ lies in some plaquette of $\tilde{Q}$ (equivalently, $s$ has no good edges). For any revival set $R \subseteq \mathcal{P}_\Lambda^+ \setminus P$ and $J : o(R) \to \mathbb{N}$ with $J \leq K$, define $s \Delta_R J$ by prepending $J(p)$ copies of each oriented plaquette loop $p \in o(R)$ to $s$, and define $(s, K) \Delta_R J := (s \Delta_R J, K')$ where $K' = 0$ on $R$ and $K' = K$ on $(\mathcal{P}_\Lambda^+ \setminus P) \setminus R$. Notice $\iota(s \Delta_R J) = \iota(s)$ because each added plaquette loop adds $4$ to $|s|$ and $1$ to the number of loops.

### Lemma 7 (Modified Master Loop Equation)

1. If $s \in \mathcal{S}_\Lambda$ is non-null with a good edge occurrence $\mathbf{e}$, then
   $$
   \phi(s, K) = \mp \sum_{s' \in \mathbb{S}_\pm(s, \mathbf{e})} \phi(s', K) \mp \frac{1}{N^2}\sum_{s' \in \mathbb{M}_\pm(s, \mathbf{e})} \phi(s', K) \mp \frac{\beta}{N}\sum_{(s', K') \in \mathbb{D}_\pm((s, K), \mathbf{e})} \phi(s', K'),
   $$
   where $\mathbb{D}_\pm((s, K), \mathbf{e})$ decrements $K(|p_0|)$ by $1$ for deformations using $p_0$ with $K(|p_0|) \geq 1$.
2. If $s \in \mathcal{S}_\Lambda$ is non-null, stuck in $\tilde{Q} \subseteq P$, and $|\tilde{Q}| < \underline{\operatorname{area}}(s)$, then
   $$
   \phi(s, K) = \sum_{\substack{J : o(\partial \tilde{Q}) \to \mathbb{N} \\ J \neq 0,\ J \leq K}} \frac{(N\beta)^J}{J!}\, \phi\big((s, K) \Delta_{\partial \tilde{Q}} J\big).
   $$

*Proof.* (1) Apply Lemma 3(a) with $\rho_p = \exp_{K(p)}$ on $\mathcal{P}_\Lambda^+ \setminus P$ and $\rho_p = \tau_B$ on $P$. Since $\mathbf{e}$ is good, no bad plaquette contains $\mathbf{e}$, so $\tau_B'$ never appears; on good plaquettes $\exp_k' = \exp_{k-1}$ ($k \geq 1$) and $\exp_0' = 0$.

(2) Expand $\exp_{K(p)}(2\beta \operatorname{Re}\operatorname{Tr}(U_p)) = \sum_{j_+ + j_- \leq K(p)} \frac{\beta^{j_+ + j_-}}{j_+! j_-!} \operatorname{Tr}(U_p)^{j_+} \operatorname{Tr}(U_{p^{-1}})^{j_-}$ for each $p \in \partial \tilde{Q}$. Since $W_s(U)\prod_{q \in o(\partial \tilde{Q})} \operatorname{Tr}(U_q)^{J(q)} = N^J W_{s \Delta_{\partial \tilde{Q}} J}(U)$, this gives $\phi(s, K) = \sum_{J \leq K} \frac{(N\beta)^J}{J!} \phi((s, K)\Delta_{\partial \tilde{Q}} J)$. It remains to show the $J \equiv 0$ term vanishes. Expanding the remaining $\exp_{K(p)}$ and $\tau_B$ (the latter absolutely convergent on $\mathrm{U}(N)^{E_\Lambda^+}$) expresses the $J \equiv 0$ term as a convergent sum of integrals $\int W_s(U)\prod_{q \in \mathcal{P}_\Lambda} \operatorname{Tr}(U_q)^{\tilde{J}(q)}\, dU$ where $\tilde{J}$ vanishes on $o(\partial \tilde{Q})$. For every such $\tilde{J}$, any plaquette in $\operatorname{supp}(\tilde{J})$ sharing an edge with $s$ must belong to $P$ (since every edge of $s$ lies in $\tilde{Q}$, so any good plaquette sharing an edge with $s$ lies in $\partial \tilde{Q}$, where $\tilde{J} = 0$), and hence belongs to $\tilde{Q}$ by definition of $\tilde{Q}$. Similarly, no plaquette in $\operatorname{supp}(\tilde{J}) \cap (P \setminus \tilde{Q})$ shares an edge with $\tilde{Q}$, and no good plaquette in $\operatorname{supp}(\tilde{J})$ shares an edge with $\tilde{Q}$ (as $\tilde{J} = 0$ on $o(\partial \tilde{Q})$). Hence the union $S$ of all connected components of $\operatorname{supp}(\tilde{J})$ touching $s$ satisfies $S \subseteq o(\tilde{Q})$, so its unoriented support satisfies $|\{|p| : p \in S\}| \leq |\tilde{Q}| < \underline{\operatorname{area}}(s)$. If $(s, \tilde{J})$ were balanced, then decoupling $\tilde{J} = \tilde{J}_1 + \tilde{J}_2$ ($\tilde{J}_1 := \tilde{J} \mathbf{1}_S$) and canceling conjugate pairs $\min(\tilde{J}_1(p), \tilde{J}_1(p^{-1}))(\delta_p + \delta_{p^{-1}})$ for every $p \in \tilde{Q}$ as in Lemma 3(c) would produce a balanced pair $(s, \widehat{J}_1)$ with $|\operatorname{supp}(\widehat{J}_1)| \leq |\{|p| : p \in S\}| \leq |\tilde{Q}| < \underline{\operatorname{area}}(s)$, contradicting Lemma 3(c) and the definition of $\underline{\operatorname{area}}(s)$. Thus $(s, \tilde{J})$ cannot be balanced, and every integral vanishes by Lemma 3(b). $\square$

### 4.4 String Trajectories, Configuration Space $\Omega$, and Terminal Decomposition

Fix for every non-null, non-stuck $s \in \mathcal{S}_\Lambda$ a designated good edge occurrence $\mathbf{e}_s$. Consider triples $(s, K, Q)$ with $s \in \mathcal{S}_\Lambda$, $K : \mathcal{P}_\Lambda^+ \setminus P \to \mathbb{N}$ satisfying $K \leq B$, and $Q \subseteq P$. Define operations on triples:
- If $s$ is non-null and not stuck, $(s', K', Q') \in \mathbb{S}_\pm((s, K, Q), \mathbf{e}_s) \cup \mathbb{M}_\pm((s, K, Q), \mathbf{e}_s) \cup \mathbb{D}_\pm((s, K, Q), \mathbf{e}_s)$ means $Q' = Q$ and $(s', K')$ arises from the corresponding operation at $\mathbf{e}_s$.
- If $s$ is non-null and stuck in $\tilde{Q} \subseteq P$ with $|\tilde{Q}| < \underline{\operatorname{area}}(s)$, define $\mathcal{R}(s, K, Q)$ to be the set of all triples $((s, K)\Delta_{\partial \tilde{Q}} J, Q \cup \tilde{Q})$ with $J : o(\partial \tilde{Q}) \to \mathbb{N}$, $J \neq 0$, and $J \leq K$.

A *string trajectory* starting at $(\ell, B, \varnothing)$ is a finite sequence $((s_0, K_0, Q_0), \dots, (s_l, K_l, Q_l))$ with $(s_0, K_0, Q_0) = (\ell, B, \varnothing)$ where each step applies one of the allowed operations above. Let $\Omega$ be the set of all triples $(s, K, Q)$ occurring in some string trajectory starting at $(\ell, B, \varnothing)$ and satisfying $|\operatorname{supp}(B - K) \cup Q| \leq \operatorname{area}(\ell)$. Note that $\Omega$ is finite, $(\ell, B, \varnothing) \in \Omega$, and the bad-plaquette cluster maximum is
$$
M(P) := \max\big\{|P \cap \mathcal{C}| : \mathcal{C} \subseteq \mathcal{P}_\Lambda^+,\ \mathcal{C} \cup \ell \text{ is connected},\ |\mathcal{C}| \leq \operatorname{area}(\ell)\big\}.
$$

### Lemma 8 (Invariants of String Trajectories — Global Balanced-History Proof)

For every $(s, K, Q)$ reached by a string trajectory $((s_0, K_0, Q_0), \dots, (s_l, K_l, Q_l))$ starting at $(\ell, B, \varnothing)$:

1. *(Good-edge monotonicity.)* $n_e(s, K) \leq n_e(\ell, B) \leq 1 + 2(d-1)B$ for every good edge $e \in E_\Lambda^+$.
2. *(Boundary zeroing.)* $K(p) = 0$ for all $p \in \partial Q$, and $K$ is pointwise non-increasing along the trajectory.
3. *(Cluster connectivity.)* $\operatorname{supp}(B - K) \cup Q \cup \ell$ is connected (meaning $\operatorname{supp}(B-K) \cup Q$ is a connected cluster of $\ell$), and every edge of $s$ lies in $\operatorname{supp}(B-K) \cup Q \cup \ell$. If $s$ is stuck in $\tilde{Q}$, then $\operatorname{supp}(B-K) \cup Q \cup \tilde{Q}$ is also a connected cluster of $\ell$. In particular, if $(s, K, Q) \in \Omega$, then $|Q| \leq M(P)$ and $|\partial Q| \leq (8d - 12)M(P)$.
4. *(Global area-support inequality.)* $\operatorname{area}(\ell) = \underline{\operatorname{area}}(\ell) \leq \underline{\operatorname{area}}(s) + |\operatorname{supp}(B - K)|$.

*Proof.* (1) holds at $l = 0$ since $\ell$ is a simple loop and each edge lies in at most $2(d-1)$ plaquettes. Splittings, mergers, and deformations preserve or decrease $n_e$ as in Section 4.2. On a revival at $\tilde{Q}$ with $J \leq K_{i}$, for any good edge $e$ and each $p \in \partial \tilde{Q}$ containing $e$, $J(p) + J(p^{-1})$ copies of $e$ or $e^{-1}$ are added to $s$ while $K_i(p)$ copies are removed from $K_i$, changing $n_e$ by $J(p) + J(p^{-1}) - K_i(p) \leq 0$.

(2) holds at $l = 0$ since $\partial \varnothing = \varnothing$. Each step only decreases $K$. On a revival at $\tilde{Q}$, $K_{i+1}$ is set to $0$ on $\partial \tilde{Q}$ and $Q_{i+1} = Q_i \cup \tilde{Q}$, so $\partial Q_{i+1} = \partial Q_i \cup \partial \tilde{Q}$ and $K_{i+1} \equiv 0$ on $\partial Q_{i+1}$.

(3) holds at $l = 0$ since $\operatorname{supp}(B - B) \cup \varnothing = \varnothing$. Splittings/mergers leave $K, Q$ unchanged and only use edges already in $s_i$. Deformation by $p_0$ adds at most $|p_0|$ (which shares an edge with $s_i$, hence connects to $\operatorname{supp}(B-K_i) \cup Q_i \cup \ell$) and keeps $s_{i+1}$ inside the union with $|p_0|$. Revival at $\tilde{Q}_i$ zeroes $K_{i+1}$ on all of $\partial \tilde{Q}_i$ (so since $B \geq 1$, it adds $\tilde{Q}_i$ — each component sharing an edge with $s_i$ — and $\partial \tilde{Q}_i \setminus \operatorname{supp}(B-K_i)$ — each element sharing an edge with $\tilde{Q}_i$ — to $\operatorname{supp}(B - K_i) \cup Q_i$), keeping $s_{i+1}$ inside the new union. If $s_l$ is stuck in $\tilde{Q}$, every component of $\tilde{Q}$ shares an edge with $s_l$, hence connects to $\operatorname{supp}(B-K_l) \cup Q_l \cup \ell$. For $(s, K, Q) \in \Omega$, $|\operatorname{supp}(B-K) \cup Q| \leq \operatorname{area}(\ell)$ and $Q \subseteq P$ immediately give $|Q| \leq M(P)$ and $|\partial Q| \leq (8d-12)M(P)$.

(4) This global argument repairs the incomplete step-by-step induction in `arXiv:2505.16585v3` line 1671 (where repeated deformations of the same plaquette do not increase $|\operatorname{supp}(B-K)|$). We prove by induction on $l$ that there exists $J_{\mathrm{hist}} : \mathcal{P}_\Lambda \to \mathbb{N}$ such that (i) whenever $(s_l, J)$ is balanced, $(\ell, J + J_{\mathrm{hist}})$ is balanced, and (ii) every $p \in \operatorname{supp}(J_{\mathrm{hist}})$ satisfies $|p| \in \operatorname{supp}(B - K_l)$. At $l = 0$, take $J_{\mathrm{hist}} \equiv 0$. A splitting or merger (including backtrack and null-loop erasure) preserves signed edge currents and thus balance, while $K$ is unchanged. A deformation using an oriented plaquette $p_0$ satisfies $c(s_{i+1}) = c(s_i) + c(\partial p_0)$ in both positive and negative deformations (as verified in Section 4.2, since backtrack and null-loop erasure preserve signed edge currents): if $(s_{i+1}, J)$ is balanced, then $c(s_i) + c(J + \delta_{p_0}) = c(s_{i+1}) + c(J) = 0$, so $(s_i, J + \delta_{p_0})$ is balanced (e.g. deforming $s_i = (p)$ negatively by $p_0 = p^{-1}$ gives $\varnothing_x$, balanced with $J = 0$, and $((p), \delta_{p^{-1}})$ is balanced while $((p), \delta_p)$ has current $2 c(\partial p) \neq 0$ and is unbalanced). Updating $J_{\mathrm{hist}} \mapsto J_{\mathrm{hist}} + \delta_{p_0}$ preserves (i), and $K_{i+1}(|p_0|) = K_i(|p_0|) - 1 < B$ implies $|p_0| \in \operatorname{supp}(B - K_{i+1})$, preserving (ii). A revival using $J_{\mathrm{rev}} \leq K_i$ supported on $o(\partial \tilde{Q}_i)$ satisfies $c(s_{i+1}) = c(s_i) + c(J_{\mathrm{rev}})$: if $(s_{i+1}, J)$ is balanced, then $(s_i, J + J_{\mathrm{rev}})$ is balanced, and every $p \in \operatorname{supp}(J_{\mathrm{rev}})$ has $K_{i+1}(|p|) = 0 < B$, so $|p| \in \operatorname{supp}(B - K_{i+1})$. Since $K$ only decreases, $\operatorname{supp}(B - K_i) \subseteq \operatorname{supp}(B - K_{i+1})$, completing the induction.

Now cancel $\min(J_{\mathrm{hist}}(p), J_{\mathrm{hist}}(p^{-1}))$ from both $J_{\mathrm{hist}}(p)$ and $J_{\mathrm{hist}}(p^{-1})$ for every $p \in \mathcal{P}_\Lambda^+$ to obtain $\widehat{J}_{\mathrm{hist}}$. Cancellation preserves property (i), keeps property (ii), and guarantees at most one of $p, p^{-1}$ lies in $\operatorname{supp}(\widehat{J}_{\mathrm{hist}})$, so $|\operatorname{supp}(\widehat{J}_{\mathrm{hist}})| \leq |\operatorname{supp}(B - K_l)|$. Taking $J$ attaining $\underline{\operatorname{area}}(s_l)$ gives $\operatorname{area}(\ell) = \underline{\operatorname{area}}(\ell) \leq |\operatorname{supp}(J + \widehat{J}_{\mathrm{hist}})| \leq |\operatorname{supp}(J)| + |\operatorname{supp}(\widehat{J}_{\mathrm{hist}})| \leq \underline{\operatorname{area}}(s_l) + |\operatorname{supp}(B - K_l)|$. $\square$

Notice that because $K$ is pointwise non-increasing and $Q$ only grows along every string trajectory, $|\operatorname{supp}(B - K) \cup Q|$ is non-decreasing along trajectories; hence any single-step allowed successor $(s', K', Q')$ of $(s, K, Q) \in \Omega$ belongs to $\Omega$ if and only if $|\operatorname{supp}(B - K') \cup Q'| \leq \operatorname{area}(\ell)$. Call $(s, K, Q) \in \Omega$ *terminal* (write $(s, K, Q) \in \partial \Omega$) if either (a) it has no allowed operations, or (b) it has at least one allowed operation producing a triple outside $\Omega$; put $\Omega^\circ := \Omega \setminus \partial \Omega$ (so every $(s, K, Q) \in \Omega^\circ$ has at least one allowed operation, and *every* allowed operation from $(s, K, Q)$ lands inside $\Omega$). Partition $\partial \Omega = \partial_0 \Omega \sqcup \partial_1 \Omega$, where $\partial_0 \Omega$ consists of all $(s, K, Q) \in \partial \Omega$ such that either (i) $s$ contains a good edge occurrence whose underlying edge $e \in E_\Lambda^+$ satisfies $n_e(s, K) = 1$, or (ii) $s$ is stuck in some $\tilde{Q} \subseteq P$ with $|\tilde{Q}| < \underline{\operatorname{area}}(s)$ and $\mathcal{R}(s, K, Q) = \varnothing$.

### Lemma 9 (Terminal String Decomposition — Sharpened to $16d - 23$)

1. For all $(s, K, Q) \in \partial_0 \Omega$, $\phi(s, K) = 0$.
2. For all $(s, K, Q) \in \partial_1 \Omega$,
   $$
   |\operatorname{supp}(B - K) \setminus \partial Q| \geq \big(\operatorname{area}(\ell) - (16d - 23) M(P)\big)_+.
   $$

*Proof.* (1) If $(s, K)$ has a good edge $e \in E_\Lambda^+$ occurring in $s$ with $n_e(s, K) = 1$, then no bad plaquette contains $e$ or $e^{-1}$ and no good plaquette with $K(p) \geq 1$ contains $e$ or $e^{-1}$. Expanding each $\exp_{K(p)}$ and $\tau_B$ (the latter uniformly and absolutely convergent on $\mathrm{U}(N)^{E_\Lambda^+}$) expresses $\phi(s, K)$ as a convergent sum of integrals $\int W_s(U) \prod_{q \in \mathcal{P}_\Lambda} \operatorname{Tr}(U_q)^{J(q)}\, dU$ in each of which $n_e(s, J) + n_{e^{-1}}(s, J) = 1$ is odd; hence $(s, J)$ is unbalanced and every term vanishes by Lemma 3(b). If $s$ is stuck in $\tilde{Q}$ with $|\tilde{Q}| < \underline{\operatorname{area}}(s)$ and $\mathcal{R}(s, K, Q) = \varnothing$, then the sum in Lemma 7(2) is empty, so $\phi(s, K) = 0$.

(2) Let $(s, K, Q) \in \partial_1 \Omega$. By Lemma 8(3), $|Q| \leq M(P)$ and $|\partial Q| \leq (8d - 12)M(P)$. It suffices to show $|\operatorname{supp}(B - K) \setminus \partial Q| \geq \operatorname{area}(\ell) - (16d - 23)M(P)$. We examine all four exhaustive cases:

- *Case 1: $s$ is non-null and not stuck.* Since $(s, K, Q) \notin \partial_0 \Omega$, condition (i) fails, so $n_{|\mathbf{e}_s|}(s, K) \geq 2$. Because $|\mathbf{e}_s|$ is a good edge, either $s$ contains another occurrence of $|\mathbf{e}_s|$ (giving a splitting or merger at $\mathbf{e}_s$) or some good plaquette containing $|\mathbf{e}_s|$ has $K(p) \geq 1$ (giving deformations at $\mathbf{e}_s$). Hence $(s, K, Q)$ has at least one allowed operation, so by terminality (branch (b)) at least one allowed operation produces a triple $(s', K', Q') \notin \Omega$, i.e., $|\operatorname{supp}(B - K') \cup Q'| > \operatorname{area}(\ell)$. Because splittings and mergers leave $K, Q$ unchanged (preserving $|\operatorname{supp}(B - K) \cup Q| \leq \operatorname{area}(\ell)$ and thus staying in $\Omega$), this leaving operation must be a deformation by some good plaquette $p_0$ with $K(|p_0|) \geq 1$. Since $Q' = Q$ and $\operatorname{supp}(B - K') \subseteq \operatorname{supp}(B - K) \cup \{|p_0|\}$, we have $\operatorname{area}(\ell) < |\operatorname{supp}(B - K') \cup Q'| \leq |\operatorname{supp}(B - K) \cup Q| + 1$, forcing $|\operatorname{supp}(B - K) \cup Q| = \operatorname{area}(\ell)$. (For example, when $d = 2$, $L = 2$, $P = \varnothing$, $B \geq 3$, and $\ell = \partial p$ on an interior unit square $p$, positive deformation by $p$ reaches $(p^2, K_1, \varnothing) \in \Omega$, where splitting stays in $\Omega$ with support $\{p\}$ while deforming by an adjacent interior plaquette $q$ leaves $\Omega$ with support $\{p, q\}$ of size $2 > 1$; under this definition $(p^2, K_1, \varnothing) \in \partial_1 \Omega$, with $|\operatorname{supp}(B - K_1) \cup \varnothing| = 1 = \operatorname{area}(\ell)$.) Therefore $|\operatorname{supp}(B - K) \setminus \partial Q| \geq |\operatorname{supp}(B - K) \cup Q| - |Q| - |\partial Q| \geq \operatorname{area}(\ell) - (8d - 11)M(P)$.
- *Case 2: $s$ is non-null, stuck in $\tilde{Q}$, and $|\operatorname{supp}(B - K) \cup Q \cup \tilde{Q}| \leq \operatorname{area}(\ell) - (8d - 12)M(P)$.* By Lemma 8(3), $\mathcal{C} := \operatorname{supp}(B - K) \cup Q \cup \tilde{Q}$ is a connected cluster of $\ell$ with $|\mathcal{C}| \leq \operatorname{area}(\ell)$, so $|Q \cup \tilde{Q}| = |P \cap \mathcal{C}| \leq M(P)$ and hence $|\tilde{Q}| \leq M(P)$. If $|\tilde{Q}| < \underline{\operatorname{area}}(s)$, then $(s, K, Q) \notin \partial_0 \Omega$ implies $\mathcal{R}(s, K, Q) \neq \varnothing$, so $(s, K, Q)$ has at least one allowed operation; by terminality (branch (b)), some $(s_1, K_1, Q_1) \in \mathcal{R}(s, K, Q)$ must leave $\Omega$. Yet *every* $(s_1, K_1, Q_1) \in \mathcal{R}(s, K, Q)$ satisfies $\operatorname{supp}(B - K_1) \cup Q_1 \subseteq \operatorname{supp}(B - K) \cup Q \cup \tilde{Q} \cup \partial \tilde{Q}$ and hence $|\operatorname{supp}(B - K_1) \cup Q_1| \leq \operatorname{area}(\ell) - (8d - 12)M(P) + (8d - 12)|\tilde{Q}| \leq \operatorname{area}(\ell)$, so $(s_1, K_1, Q_1) \in \Omega$, a contradiction. Thus $\underline{\operatorname{area}}(s) \leq |\tilde{Q}| \leq M(P)$ (including the case where $s$ has no allowed operations because $|\tilde{Q}| \geq \underline{\operatorname{area}}(s)$). By Lemma 8(4), $\operatorname{area}(\ell) \leq \underline{\operatorname{area}}(s) + |\operatorname{supp}(B - K)| \leq M(P) + |\operatorname{supp}(B - K) \setminus \partial Q| + |\partial Q| \leq |\operatorname{supp}(B - K) \setminus \partial Q| + (8d - 11)M(P)$.
- *Case 3: $s$ is non-null, stuck in $\tilde{Q}$, and $|\operatorname{supp}(B - K) \cup Q \cup \tilde{Q}| > \operatorname{area}(\ell) - (8d - 12)M(P)$.* If $\tilde{Q} \subseteq Q$, set $Q' := Q$; if $\tilde{Q} \setminus Q \neq \varnothing$ and $|\operatorname{supp}(B - K) \cup Q \cup \tilde{Q}| \leq \operatorname{area}(\ell)$, set $Q' := Q \cup \tilde{Q}$. Otherwise $|\operatorname{supp}(B - K) \cup Q| \leq \operatorname{area}(\ell) < |\operatorname{supp}(B - K) \cup Q \cup \tilde{Q}|$. Decompose $\tilde{Q} = \tilde{Q}_1 \sqcup \dots \sqcup \tilde{Q}_k$ into connected components in $G_{\mathcal{P}}$. For each component $\tilde{Q}_j$ meeting $\tilde{Q} \setminus Q$, pick a spanning forest of $\tilde{Q}_j$ rooted at $\tilde{Q}_j \cap Q$ if nonempty, or at a single vertex $r_j \in \tilde{Q}_j$ sharing an edge with $\operatorname{supp}(B - K) \cup Q \cup \ell$ if $\tilde{Q}_j \cap Q = \varnothing$ (possible by Lemma 8(3), since $\operatorname{supp}(B - K) \cup Q \cup \tilde{Q}$ is a connected cluster of $\ell$). Because every connected component of $\operatorname{supp}(B - K) \cup Q$ already touches $\ell$ (Lemma 8(3)), deleting non-root leaves of these forests one at a time (and then deleting any remaining root $r_j$ of a component disjoint from $Q$ once all other vertices of $\tilde{Q}_j$ are removed) removes elements of $\tilde{Q} \setminus Q$ while keeping $\operatorname{supp}(B - K) \cup Q \cup \tilde{Q}'$ a connected cluster of $\ell$ and reducing its cardinality by $1$ per step down to $|\operatorname{supp}(B - K) \cup Q| \leq \operatorname{area}(\ell)$. Stopping at the first step where cardinality reaches $\operatorname{area}(\ell)$ yields $Q' := Q \cup \tilde{Q}' \subseteq P$ such that $\operatorname{supp}(B - K) \cup Q'$ is a connected cluster of $\ell$ with $\operatorname{area}(\ell) - (8d - 12)M(P) \leq |\operatorname{supp}(B - K) \cup Q'| \leq \operatorname{area}(\ell)$ in all subcases. Hence $|Q'| = |P \cap (\operatorname{supp}(B - K) \cup Q')| \leq M(P)$, and since $\operatorname{supp}(B - K)$ and $Q'$ are disjoint, $|\operatorname{supp}(B - K) \setminus \partial Q| \geq |\operatorname{supp}(B - K) \cup Q'| - |Q'| - |\partial Q| \geq \operatorname{area}(\ell) - (8d - 12)M(P) - M(P) - (8d - 12)M(P) = \operatorname{area}(\ell) - (16d - 23)M(P)$.
- *Case 4: $s = \varnothing_x$.* No allowed operations exist, so $(s, K, Q) \in \partial_1 \Omega$. By Lemma 8(4), $|\operatorname{supp}(B - K)| \geq \operatorname{area}(\ell)$, so $|\operatorname{supp}(B - K) \setminus \partial Q| \geq \operatorname{area}(\ell) - |\partial Q| \geq \operatorname{area}(\ell) - (8d - 12)M(P)$.

In all four cases, since $8d - 11 \leq 16d - 23$ for all $d \geq 2$ (as $8d - 12 \geq 4 > 0$), the claim follows. $\square$

### 4.5 Contraction Estimate, Terminal Bound, and Fixed-Plaquette-Config Reduction

For $\lambda, \gamma, \rho \in (0, 1]$ and $\eta > 0$, define the weighted norm on $\mathbb{R}^\Omega$ by
$$
\|f\| := \sup_{(s, K, Q) \in \Omega} w(s, K, Q)\, |f(s, K, Q)|, \qquad
w(s, K, Q) := \gamma^{|\operatorname{supp}(B-K) \setminus \partial Q|} \rho^{\sum_{p \in \mathcal{P}_\Lambda^+ \setminus (P \cup \partial Q)} (B - K(p))} \lambda^{\iota(s)} e^{\eta B |Q|}.
$$
Define the affine operator $M : \mathbb{R}^\Omega \to \mathbb{R}^\Omega$ by setting $(Mf)(s, K, Q)$ to the right-hand side of Lemma 7(1) when $(s, K, Q) \in \Omega^\circ$ is non-stuck, to the right-hand side of Lemma 7(2) (with $f((s, K)\Delta_{\partial \tilde{Q}} J, Q \cup \tilde{Q})$) when $(s, K, Q) \in \Omega^\circ$ is stuck in $\tilde{Q}$, and to $\phi(s, K)$ when $(s, K, Q) \in \partial \Omega$. Under the redefined terminal boundary, $M$ is well-defined on all of $\Omega$: every $(s, K, Q) \in \Omega^\circ$ has at least one allowed operation (so $s$ is non-null, and if $s$ is stuck in $\tilde{Q}$ then necessarily $|\tilde{Q}| < \underline{\operatorname{area}}(s)$ and $\mathcal{R}(s, K, Q) \neq \varnothing$), and *every* allowed operation from $(s, K, Q)$ lands inside $\Omega$ (so every successor triple appearing on the right-hand side of Lemma 7(1) or Lemma 7(2) belongs to $\Omega$). Writing $\phi(s, K, Q) := \phi(s, K)$, Lemma 7 and the definition on $\partial \Omega$ give $M\phi = \phi$ on all of $\Omega$.

### Proposition 10 (Sharpened Contraction Estimate and Fixed-Plaquette Bound)

Assume $\lambda = N^{-1}$, $\gamma, \rho \in (0, 1]$, $\eta, \eta' > 0$, and $\theta \in (0, 1)$ satisfy:
$$
\frac{2(d-1)B}{N} + \frac{2(d-1)(1 + N^{-1/2})\beta}{\gamma \rho} + \exp\!\Big(-\big(\eta - 16(d-1)\tfrac{N\beta}{B}\big)B\Big) \leq \theta, \qquad
(8d - 12)\!\left(\frac{\log 2}{B} + \frac{4N\beta}{B}\right) \leq \eta'.
$$
Then for every bad-plaquette set $P \subseteq \mathcal{P}_\Lambda^+$:
$$
\big|\phi(\ell, B)\big| \leq \frac{1}{1 - \theta}\, N^{|\ell|/4 - 1}\, \gamma^{(\operatorname{area}(\ell) - (16d - 23) M(P))_+}\, \exp\!\big((\eta + \eta') B M(P)\big)\, Z_{\Lambda, P}.
$$

*Proof.* First check the contraction bound on $\|Mf\|$:
- *Splitting and merger* ($(s, K, Q) \in \Omega^\circ$ non-stuck): $K, Q$ are unchanged, so only $\lambda^{\iota(s)}$ changes. By Lemma 6(1)–(2), each splitting contributes at most $\lambda = N^{-1}$ and each merger at most $\lambda^{-1}/N^2 = N^{-1}$. By Lemma 8(1) and Lemma 6(4), their combined contribution is at most $\frac{2(d-1)B}{N}\|f\|$.
- *Deformation* ($(s, K, Q) \in \Omega^\circ$ non-stuck): decrementing $K(|p_0|)$ by $1$ with $Q' = Q$ increases $|\operatorname{supp}(B-K) \setminus \partial Q|$ and $\sum_{p \notin P \cup \partial Q}(B - K(p))$ by at most $1$ each, contributing at most $\gamma^{-1}\rho^{-1}$. By Lemma 6(3)–(4), positive deformations contribute at most $\frac{\beta}{N} \cdot 2(d-1)\lambda^{-1}\gamma^{-1}\rho^{-1} = \frac{2(d-1)\beta}{\gamma\rho}$ and negative deformations at most $\frac{\beta}{N}\cdot 2(d-1)\lambda^{-1/2}\gamma^{-1}\rho^{-1} = \frac{2(d-1)N^{-1/2}\beta}{\gamma\rho}$.
- *Revival* ($(s, K, Q) \in \Omega^\circ$ stuck in $\tilde{Q}$): set $Q' := Q \cup \tilde{Q}$. By Lemma 8(2), $K \equiv 0$ on $\partial Q$, so every nonzero $J \leq K$ on $o(\partial \tilde{Q})$ actually satisfies $\operatorname{supp}(J) \subseteq o(\partial \tilde{Q} \setminus \partial Q) \subseteq o(\partial(\tilde{Q} \setminus Q)) = o(\partial(Q' \setminus Q))$. (Indeed, any $p \in \partial \tilde{Q} \setminus \partial Q$ is a good plaquette adjacent to some $q \in \tilde{Q}$ that cannot lie in $Q$, since otherwise $p \in \partial Q$.) In particular, $Q' \setminus Q = \tilde{Q} \setminus Q \neq \varnothing$ (otherwise $\partial \tilde{Q} \subseteq \partial Q$, where $K \equiv 0$, forcing $\mathcal{R}(s, K, Q) = \varnothing$ and contradicting $(s, K, Q) \in \Omega^\circ$), so $|Q'| - |Q| \geq 1$. Under revival, $\iota(s') = \iota(s)$, $K' = K$ outside $\partial \tilde{Q} \subseteq \partial Q'$, and $\partial Q \subseteq \partial Q'$, so both $|\operatorname{supp}(B-K') \setminus \partial Q'| \leq |\operatorname{supp}(B-K) \setminus \partial Q|$ and $\sum_{p \notin P \cup \partial Q'}(B - K'(p)) \leq \sum_{p \notin P \cup \partial Q}(B - K(p))$. Since $\gamma, \rho \leq 1$, $w(s, K, Q) \leq e^{-\eta B(|Q'| - |Q|)} w(s', K', Q')$. Because $|o(\partial(Q' \setminus Q))| \leq 2(8d-12)(|Q'|-|Q|) < 16(d-1)(|Q'|-|Q|)$,
  $$
  \sum_{\substack{J : o(\partial(Q'\setminus Q)) \to \mathbb{N} \\ J \neq 0,\ J \leq K}} \frac{(N\beta)^J}{J!}
  \leq \exp\!\big(16(d-1)N\beta(|Q'|-|Q|)\big).
  $$
  Multiplying by $e^{-\eta B(|Q'|-|Q|)}$ and using $|Q'| - |Q| \geq 1$ (with $\eta - 16(d-1)N\beta/B > 0$ forced by the first hypothesis since $\theta < 1$) yields at most $\exp(-(\eta - 16(d-1)N\beta/B)B)\|f\|$.
- *Terminal boundary* ($(s, K, Q) \in \partial \Omega$): on $\partial_0 \Omega$, $\phi(s, K) = 0$ by Lemma 9(1). On $\partial_1 \Omega$, using $|W_s(U)| \leq 1$, $|\exp_{K(p)}(x_p)| \leq \rho^{-(B-K(p))} \exp_B(x_p)$ for $p \in \mathcal{P}_\Lambda^+ \setminus (P \cup \partial Q)$ (Lemma 4(3), fixing the dropped absolute value bars in `arXiv:2505.16585v3` line 1938), and $|\exp_{K(p)}(x_p)| \leq e^X \leq 2 e^{2X} \exp_B(x_p)$ for $p \in \partial Q$ (Lemma 4(1)), together with $\tau_B(x_p) \geq 0$ (Lemma 4(1) proof) and $|\partial Q| \leq (8d-12)|Q|$:
  $$
  \rho^{\sum_{p \notin P \cup \partial Q}(B-K(p))}\, e^{\eta B|Q|} |\phi(s, K)|
  \leq e^{\eta B|Q|} \big(2 e^{2X}\big)^{|\partial Q|} Z_{\Lambda, P}
  \leq \exp\!\big((\eta + \eta')B|Q|\big) Z_{\Lambda, P}.
  $$

Since $\lambda^{\iota(s)} \leq 1$, applying Lemma 9(2) and $|Q| \leq M(P)$ (Lemma 8(3)) to $\phi = M\phi$ yields
$$
\|\phi\| \leq \theta \|\phi\| + \gamma^{(\operatorname{area}(\ell) - (16d-23)M(P))_+} \exp\!\big((\eta + \eta')B M(P)\big) Z_{\Lambda, P}.
$$
Because $\Omega$ is finite, $\|\phi\| < \infty$; solving for $\|\phi\|$ and evaluating at $(\ell, B, \varnothing) \in \Omega$ (where $w(\ell, B, \varnothing) = N^{-(|\ell|/4 - 1)}$) completes the proof. $\square$

### Proposition 11 (Reduction to Fixed Bad-Plaquette Configuration)

Under the hypotheses of Proposition 10, suppose $\kappa > \eta + \eta'$. Set
$$
\alpha := \max\!\left(\gamma,\ \exp\!\left(-\frac{(\kappa - \eta - \eta')B}{16d - 23}\right)\right), \qquad c_{\mathrm{per}}^L := \frac{2(d-1)}{a_d}.
$$
Then for every rectangular loop $\ell \subseteq \Lambda$,
$$
\big|\langle W_\ell \rangle_{\Lambda, \beta, N}\big| \leq \frac{e^{2 c_{\mathrm{per}}^L}}{1 - \theta}\, N^{|\ell|/4}\, \Big(4 a_d e^{2 c_{\mathrm{per}}^L} \alpha\Big)^{\operatorname{area}(\ell)}.
$$

*Proof.* Write $A := \operatorname{area}(\ell) \geq 1$. Expanding $\exp(x_p) = \exp_B(x_p) + \tau_B(x_p)$,
$$
\left|\int W_\ell(U) \prod_{p \in \mathcal{P}_\Lambda^+} e^{x_p}\, dU\right|
\leq \sum_{P \subseteq \mathcal{P}_\Lambda^+} |\phi(\ell, B)|_P
\leq \sum_{\mathcal{C}} \sum_{\substack{P \subseteq \mathcal{P}_\Lambda^+ \\ \mathcal{C}(P) = \mathcal{C}}} |\phi(\ell, B)|_P,
$$
where $\mathcal{C}$ ranges over all subsets of $\mathcal{P}_\Lambda^+$ such that $\mathcal{C} \cup \ell$ is connected and $|\mathcal{C}| \leq A$, and for each $P$ we pick a maximizer $\mathcal{C}(P)$ satisfying $|P \cap \mathcal{C}(P)| = M(P)$. Write $P = P_0 \sqcup Q_{\mathrm{out}}$ with $P_0 := P \cap \mathcal{C}$ ($|P_0| = M(P)$) and $Q_{\mathrm{out}} := P \setminus \mathcal{C}$. By Lemma 4(2), $0 \leq \tau_B(x_p) \leq e^{-\kappa B} \exp_B(x_p)$ for every $p \in P_0$, so $Z_{\Lambda, P} \leq e^{-\kappa B |P_0|} Z_{\Lambda, Q_{\mathrm{out}}}$. Substituting Proposition 10 and noting $N^{|\ell|/4 - 1} \leq N^{|\ell|/4}$ gives
$$
\gamma^{(A - (16d-23)|P_0|)_+} e^{-(\kappa - \eta - \eta')B|P_0|} \leq \alpha^{(A - (16d-23)|P_0|)_+ + (16d-23)|P_0|} \leq \alpha^A
$$
(since $\alpha \leq 1$). Swapping sums so $Q_{\mathrm{out}}$ is outside, for each fixed $\mathcal{C}$ there are $2^{|\mathcal{C}|}$ choices of $P_0 \subseteq \mathcal{C}$, and $P_0, Q_{\mathrm{out}}$ uniquely determine $P$. By Lemma 2(3) (with $m = 0$ giving $1$),
$$
\sum_{\mathcal{C}} 2^{|\mathcal{C}|} \leq 1 + \frac{1}{2} e^{c_{\mathrm{per}}^L |\ell|} \sum_{m=1}^A (4 a_d)^m
\leq e^{c_{\mathrm{per}}^L |\ell|} (4 a_d)^A \left(\frac{1}{4a_d} + \frac{1}{2}\cdot\frac{4a_d}{4a_d - 1}\right)
\leq e^{c_{\mathrm{per}}^L |\ell|} (4 a_d)^A,
$$
since $4 a_d \geq 27$ implies $\frac{1}{27} + \frac{27}{52} < 1$. Finally, $\sum_{Q_{\mathrm{out}} \subseteq \mathcal{P}_\Lambda^+} Z_{\Lambda, Q_{\mathrm{out}}} = Z_{\Lambda, \beta, N}$ by the binomial theorem, and $|\ell| \leq 2A + 2$ (Lemma 1(3)) gives $e^{c_{\mathrm{per}}^L |\ell|} \leq e^{2 c_{\mathrm{per}}^L} e^{2 c_{\mathrm{per}}^L A}$. Dividing by $Z_{\Lambda, \beta, N}$ completes the proof. $\square$

---

## 5. Proofs of Theorems 1, 2, and 3(a)

In all three theorems, given $d, N, \beta$ with $N \geq N_0(d)$ and $0 < \beta \leq \beta_0(d)$, we choose $B = B(N)$ to be the largest odd integer $\leq c_B \frac{N}{d-1}$. Then $c_B \frac{N}{d-1} - 2 < B(N) \leq c_B \frac{N}{d-1}$, so $B(N) \geq B_{\min}(d)$ (the largest odd integer $\leq c_B \frac{N_0(d)}{d-1}$) and
$$
\frac{2N\beta}{B(N)} < \frac{2(d-1)\beta}{c_B - 2(d-1)/N} \leq \frac{2(d-1)\beta_0(d)}{c_B - 2(d-1)/N_0(d)} =: r(d).
$$
Notice that if the inequalities of Lemma 4, Proposition 10, and Proposition 11 hold with $(B_{\min}(d), r(d), N_0(d))$ in place of $(B, X/B, N)$ — with $\frac{2er}{1-r} < 1$, $e^r\sqrt{2er} < 1$, and $e^{-2r}\rho^{-1/2} > 1$ — then by monotonicity they hold for ALL $N \geq N_0(d)$ and ALL $\beta \in (0, \beta_0(d)]$.

### Proof of Theorem 1

Take $c_B = \frac{7}{20}$, $\eta = \frac{3}{10}$, $\eta' = \frac{1}{2}$, $\theta = \frac{17}{20}$, $\rho = \frac{4}{5}$ ($\rho^{-1} = \frac{5}{4}$), $N_0(d) = 35 d^2$, $\beta_0(d) = \frac{1}{8000 d^3}$.

- *Large-$N$ regime ($N \geq 35 d^2$):* Since $d^2 - 4(d-1) = (d-2)^2 \geq 0$, we have $\frac{40(d-1)}{35 d^2} = \frac{8(d-1)}{7 d^2} \leq \frac{2}{7}$, hence $7 - \frac{40(d-1)}{35 d^2} \geq \frac{47}{7}$, giving
  $$
  r(d) \leq \frac{7(d-1)}{9400 d^3} \leq r(2) = \frac{7}{75200} < 10^{-4}.
  $$
  (Check: $\frac{d}{dd}\frac{d-1}{d^3} = \frac{3-2d}{d^4} < 0$ for $d \geq 2$.) For $B_{\min}(d)$: $B_{\min}(2) = 49$, $B_{\min}(3) = 55$, and for $d \geq 3$ the polynomial identity $(49 d^2 - 8(d-1)) - 48 d(d-1) = d^2 + 40d + 8 > 0$ gives $B_{\min}(d) \geq B_{\mathrm{lb}}(d) := \frac{49 d^2}{4(d-1)} - 2 > 12 d$; in particular $B_{\min}(d) \geq 49$ for all $d \geq 2$ (for $d \geq 4$, odd and $> 48$).
  - *Lemma 4:* Checked uniformly at $r \leq r(2) < 10^{-4}$ and $B \geq 49$ (`verify.py` Section 3): $\frac{2er}{1-r} < 1$, $e^{1+r}r < 1$, $\frac{2}{1-2r}(e^r\sqrt{2er})^{49} \leq \frac{1}{4}$, and $(e^{-2r}\sqrt{5/4})^{49} \geq 2$.
  - *Contraction & revival:* Since $4 d^3 - 27(d-1)^2 = (d-3)^2(4d-3) \geq 0$, we have $\frac{(d-1)^2}{d^3} \leq \frac{4}{27}$ for all $d \geq 2$, so $8(d-1)r(d) \leq \frac{56 \cdot 4}{9400 \cdot 27} < 0.0009$. Thus $\exp(-(\eta - 8(d-1)r(d))B) \leq \exp(-(\frac{3}{10} - \frac{224}{253800})\cdot 49) \in [4.31 \times 10^{-7}, 4.32 \times 10^{-7}] \leq \frac{1}{20}$. With $\frac{2(d-1)B}{N} \leq \frac{7}{10}$ and $N \geq 140 \implies 1 + N^{-1/2} < \frac{6}{5}$, setting $\gamma := 30(d-1)\beta$ gives $\frac{2(d-1)(1+N^{-1/2})\beta}{\gamma\rho} < \frac{2(d-1)(6/5)(5/4)}{30(d-1)} = \frac{1}{10}$, so the contraction sum is $\leq \frac{7}{10} + \frac{1}{10} + \frac{1}{20} = \frac{17}{20} = \theta$. Also $\gamma \leq \frac{30}{8000 d^2} < 1$.
  - *Terminal string:* At $d = 2$, $(8d-12)(\frac{\log 2}{49} + 2r(2)) < 0.058 < \frac{1}{2}$. For $d \geq 3$, since $B_{\min}(d) \geq 12d$, $(8d-12)(\frac{\log 2}{12d} + 2r(d)) < \frac{2}{3}\log 2 + \frac{112}{9400 \cdot 3} \in [0.466069, 0.466070] \leq \frac{1}{2} = \eta'$.
  - *Prefactor:* By Lemma 2(3), $C_{1,d}^L = \frac{e^{2 c_{\mathrm{per}}^L}}{1 - \theta} \leq \frac{20}{3} e^{16/27} \in [12.057809, 12.057810] \leq 13$.
  - *Good-plaquette base:* For all $d \geq 2$, $4 a_d e^{2 c_{\mathrm{per}}^L} \gamma \leq 4(8ed) e^{16/27} \frac{30}{8000 d^2} \leq 32 e \cdot e^{16/27} \cdot \frac{30}{16000} \in [0.294988, 0.294989] \leq e^{-1/2}$.
  - *Bad-plaquette base:* For $2 \leq d \leq 9$, `verify.py` Section 3 certifies directly via `flint.arb` that $C_2^L \geq 2.12 > \frac{1}{2}$. For all $d \geq 10$, the polynomial identity $16(49 d^2 - 8d + 8) - 49(16 d^2 - 39d + 23) = 1783 d - 999 > 0$ gives $\frac{B_{\mathrm{lb}}(d)}{16d - 23} > \frac{49}{64}$; also $\kappa(d) - \frac{4}{5} = \log\frac{9400 d^3}{7(d-1)} - \frac{9}{5} - r(d) > \log\frac{9400}{7} - 1.801 + 2\log d$ and $\frac{4(d-1)}{a_d} \leq \frac{16}{67}$ (Lemma 2(3)). Therefore
    $$
    4 a_d e^{2 c_{\mathrm{per}}^L} e^{-(\kappa(d) - 4/5)B_{\mathrm{lb}}(d)/(16d-23)}
    < 32 e \exp\!\left(\tfrac{16}{67} - \tfrac{49}{64}\!\left(\log\tfrac{9400}{7} - 1.801\right)\right) d^{-17/32}.
    $$
    Since $d^{-17/32}$ is decreasing in $d$, evaluating at $d = 10$ gives $[0.519820, 0.519821] \leq e^{-1/2} = [0.606530\dots]$ (`verify.py` Section 3). Hence $4 a_d e^{2 c_{\mathrm{per}}^L} \alpha \leq e^{-1/2}$ for all $d \geq 2$.

- *Small-$N$ regime ($1 \leq N < 35 d^2$):* Here $x = 2N\beta < \frac{70 d^2}{8000 d^3} = \frac{7}{800 d}$. Using $e^x - 1 \leq x e^x$,
  $$
  q_S = 2 a_d (e^x - 1) e^{(8d-11)x + 4(d-1)(a_d^{-1}+x)} \leq 2 a_d x e^{(12d-14)x + 4(d-1)/a_d}.
  $$
  At $d = 2$, `verify.py` certifies $C_2^S \geq 2.195 > \frac{1}{2}$ and $C_1^S \leq 1.036 \leq 13$. For all $d \geq 3$, using $a_d < 8ed$, $(12d-14)x < \frac{84}{800} = 0.105$, and $\frac{4(d-1)}{a_d} \leq \frac{32}{99}$, we get $q_S < \frac{14 e}{100} e^{0.105 + 32/99} \in [0.583984, 0.583985] \leq e^{-1/2}$, and $\frac{e^{2c_{\mathrm{per}}^S}}{2(1 - q_S)} \leq \frac{e^{16/27 + 7/200}}{2(1 - e^{-1/2})} \in [2.3802, 2.3803] \leq 13$. Since $1 \leq N^{|\ell|/4}$ for all $N \geq 1$, Proposition 5 gives $|\langle W_\ell \rangle| \leq 13 N^{|\ell|/4} e^{-\operatorname{area}(\ell)/2}$.

Combining both regimes proves Theorem 1 for all $d \geq 2$, $N \geq 1$, $L \geq 1$, and $\beta \in [0, \beta_0(d)]$. $\square$

### Proof of Theorem 2

Take $c_B = \frac{1}{4}$, $\eta = 1$, $\eta' = \frac{1}{2}$, $\theta = \frac{9}{10}$, $\rho = \frac{10}{11}$, $N_1(d) = \lceil 60 d^2 \log(10 d) \rceil$, $\beta_1(d) = \frac{1}{1000 d^2}$. For $2 \leq d \leq 9$, `verify.py` Section 4 certifies every inequality directly via `flint.arb` (with $C_1^L \leq 18.087 \leq 19$ and $C_2^L \geq 0.822 \geq \frac{1}{2}$). For all $d \geq 10$: since $\log 100 > 4.6$, $N_1(d) > 276 d^2$, so $N_1(d)^{-1/2} < \frac{1}{100}$ (as $\sqrt{27600} > 100$), $\frac{8(d-1)}{N_1(d)} < \frac{8}{2760} < \frac{1}{300}$, $B(N) > \frac{299}{300} \cdot \frac{N}{4(d-1)} > 68 d \geq 680$, and $r(d) < \frac{300}{299}\cdot\frac{8}{1000 d} < \frac{1}{124 d} \leq \frac{1}{1240}$. `verify.py` Section 4 certifies all inequalities uniformly at $r \leq \frac{1}{1240}$ and $B \geq 680$: Lemma 4 holds; revival $\leq \exp(-0.93 \cdot 680) \leq 10^{-3}$; terminal string $\leq 8(\frac{\log 2}{68} + \frac{1}{62}) \leq 0.2106 \leq \frac{1}{2}$; $\frac{4(d-1)}{a_d} \leq \frac{36}{67 \exp(1 - 1/132)}$ (Lemma 2(3)) yields good-plaquette base $\leq 32 e \cdot e^{36/(67 e^{1-1/132})} \cdot \frac{2(1.01)(1.1)}{0.399 \cdot 1000} \leq 0.5912 \leq e^{-1/2}$; bad-plaquette base (with $B/(16d-23) > 68/16 = 17/4$ and $\kappa(d) - 1.5 > \log(1240) - 2.501 + \log(d/10)$, writing $4 a_d < 32 e d = 320 e (d/10)$) is $\leq 320 e \cdot e^{36/(67 e^{1-1/132})} e^{-(17/4)(\log(1240)-2.501)} (d/10)^{-13/4} \leq 4 \times 10^{-6} \leq e^{-1/2}$; and $C_1^L \leq 10 e^{16/27} \leq 18.087 \leq 19$. $\square$

### Proof of Theorem 3(a)

Each row $(d, \beta_0^{\mathrm{sharp}}(d), N_0(d))$ uses the exact same parameters $c_B = \frac{7}{20}$, $\eta = \frac{3}{10}$, $\eta' = \frac{1}{2}$, $\theta = \frac{17}{20}$, $\rho = \frac{4}{5}$ as Theorem 1, with every hypothesis of Lemma 4, Proposition 5, Proposition 10, and Proposition 11 certified individually by exact `flint.arb` outward rounding in `verify.py` Section 5. $\square$

---

## 6. Exact Two-Dimensional Free-Cube Formula and Independent Finite-$N$ Checks

### Proposition 12 (Exact 2D Free-Cube $\mathrm{U}(N)$ Wilson Loop)

For $d = 2$, $L \geq 1$, $N \geq 1$, $\beta \geq 0$, and every rectangular loop $\ell \subseteq [-L, L]^2 \cap \mathbb{Z}^2$,
$$
\langle W_\ell \rangle_{[-L, L]^2, \beta, N} = W_p(\beta, N)^{\operatorname{area}(\ell)}, \qquad
W_p(\beta, N) := \frac{1}{2N} \frac{d}{d\beta} \log \det_{0 \leq j, k \leq N-1} I_{j - k}(2\beta),
$$
where $I_n$ denotes the modified Bessel function of the first kind.

*Proof.* In the 2D free box, fix axial gauge: set every vertical edge variable and every bottom-row horizontal edge variable to $I_N$ (a spanning tree). The remaining horizontal edges map bijectively (with Haar Jacobian $1$) to the plaquette variables $\{U_p\}_{p \in \mathcal{P}_\Lambda^+}$, which are therefore i.i.d. with density $Z_N(\beta)^{-1} \exp(2\beta \operatorname{Re}\operatorname{Tr}(U))\, dU$. By the Weyl integration formula and the Andréief/Cauchy–Binet identity, $Z_N(\beta) = \int_{\mathrm{U}(N)} \exp(2\beta \operatorname{Re}\operatorname{Tr}(U))\, dU = \det_{0 \leq j,k \leq N-1} I_{j-k}(2\beta)$, so $W_p(\beta, N) := \langle W_p \rangle = \frac{1}{2N}\frac{d}{d\beta}\log Z_N(\beta)$. Since the law of each $U_p$ is conjugation-invariant and the fundamental representation $\mathbb{C}^N$ is irreducible, Schur's lemma gives $\mathbb{E}[U_p] = W_p(\beta, N) I_N$ (and $W_p \in \mathbb{R}$ since $U_p \stackrel{d}{=} U_p^{-1}$). For any $R \times T$ rectangle $\ell$, peel plaquettes row-by-row from top to bottom and right to left: the current top-right plaquette $p$ has a unique top horizontal edge $e_{\mathrm{top}}$ that lies in no remaining plaquette, so in axial gauge $U_p$ is independent of the remaining boundary word $U_{\ell'}$ and the connecting path $g$. Writing $U_\ell = g U_p g^{-1} U_{\ell'}$ (up to cyclic permutation) and conditioning on all plaquettes except $p$ gives $\mathbb{E}[W_\ell] = \mathbb{E}[\operatorname{tr}(g (W_p I_N) g^{-1} U_{\ell'})] = W_p(\beta, N)\, \mathbb{E}[W_{\ell'}]$. Iterating $RT$ times yields $\langle W_\ell \rangle = W_p(\beta, N)^{RT}$. $\square$

In `verify.py` Section 6, we independently compute certified `flint.arb` enclosures (using Jacobi's identity $\frac{d}{d\beta}\log\det M = \operatorname{Tr}(M^{-1} M')$ and $I_k'(z) = \frac{1}{2}(I_{k-1}(z) + I_{k+1}(z))$ with certified Taylor remainders) for:
1. Exact 2D $\mathrm{U}(N)$ free-cube Wilson loops ($N = 1, 2, 3, 4$; $\beta \in \{10^{-5}, 1/64000, 1/4000, 3.1 \times 10^{-4}\}$; rectangles $1\times 1, 1\times 5, 2\times 3, 4\times 4, 10\times 10$), all strictly below the certified bound (e.g., at $N=1, \beta = 3.1\times 10^{-4}$, $W_p \in [0.000309999985, 0.000309999986]$, ratio $\leq 0.000039316$ to the $1\times 1$ upper bound).
2. Exact 3D unit-cube ($S^2$, $6$ faces) $\mathrm{U}(1)$ Wilson loops via $W_p = (\sum_{n\in\mathbb{Z}} I_{n+1} I_n^5)/(\sum_{n\in\mathbb{Z}} I_n^6)$ with certified tail bounds, at $\beta \in \{1/216000, 2.6\times 10^{-5}\}$.
3. Exact 3D unit-cube $\mathrm{U}(2)$ Wilson loops via the character expansion $c_{a,b}(\beta) = I_a(2\beta) I_b(2\beta) - I_{a+1}(2\beta) I_{b-1}(2\beta)$ ($a \geq b \in \mathbb{Z}$) with certified truncation tails, plus the certified identity $\sum_{a \geq b} c_{a,b}(0.3)^2 = Z_2(0.6)$ (difference encloses $0$).
4. Exact certified verification of our single-location master loop equation (Lemma 3(a)) for $\mathrm{U}(1)$ ($s = (p_0), (p_0^2), (p_0, p_0), (p_0, p_0^{-1})$, truncated $\exp_3$, and 3D unit cube $s = (p_1)$), $\mathrm{U}(2)$ ($s = (p_0), (p_0^2), (p_0, p_0), (p_0, p_0^{-1})$), exact $\mathfrak{u}(N)$ Casimir identity for $N = 1, \dots, 5$, and exact $\mathbb{S}_-$ Casimir contraction for $N = 2, 3$.

---

## 7. Comparison with Prior and Companion Work (`arXiv:2509.04688v2` and Zenodo `24820663`)

### 7.1 Companion Dynamical Paper (`arXiv:2509.04688v2`)

The companion dynamical paper Cao–Nissim–Sheffield (`arXiv:2509.04688v2`, Theorem 1.6) establishes area law for $\mathrm{U}(N)$, $N \geq 2$, in the wider 't Hooft window $\beta_{\mathrm{tH}} < \frac{1}{8(d-1)}$, which translates in the `YM-B13` normalization ($2\beta = N\beta_{\mathrm{tH}}$) to $\beta < \frac{N}{16(d-1)}$. However, that result (i) excludes $N = 1$, and (ii) yields a decay constant $C_2(\beta, d, N)$ that decays with $N$ rather than staying rank-independent (as noted in `arXiv:2505.16585v3` Remark 1.3(4)). Thus Theorems 1–3 here resolve `YM-B13` with genuinely $N$-independent $C_{1,d}, C_{2,d}$, explicit $\beta_0(d)$ for all $N \geq 1$, and zero black-box citations.

### 7.2 Prior Public Deposit (Sonny, v1.0.0, Zenodo `24820663`, `2026-12-04`)

Sonny's prior public deposit *Explicit Tightened Constants for Large-N Lattice U(N) Yang-Mills Area Law (arXiv:2505.16585)*, v1.0.0 (`gcy-ym-arealaw-explicit-2505-v1`, [Zenodo 24820663](https://zenodo.org/records/24820663), [doi:10.5281/zenodo.24820663](https://doi.org/10.5281/zenodo.24820663), published `2026-12-04`, CC-BY-4.0, archive SHA-256 `0657524e72e7b9dbdb28cdbf28877cc158f88a330cf7422e96c0a2deedd3bfeb`) predates this submission and reports tightened finite-$N$ constants for $d \in \{2, 3, 4, 5\}$ conditional on the structural Master Loop Equation / string-trajectory framework of `arXiv:2505.16585` (leaving the Osterwalder–Seiler small-$N$ range $1 \leq N < N_0(d)$ `CITED / OPEN`). It also already disclosed that the final display of `arXiv:2505.16585` Theorem 4.1 uses $|\ell| \leq \operatorname{area}(\ell)$ (valid when $(R - 2)(T - 2) \geq 4$) and replaced it with $|\ell| \leq 4\,\operatorname{area}(\ell)$ in its `all_rect` variant.

Direct comparison across the overlapping dimensions $d \in \{2, 3, 4, 5\}$ (exact values verified from `data/verified_constants.json` in Zenodo `24820663` and `verify.py` Section 9):

| $d$ | Sonny v1.0.0 `perim_sep` ($\beta_0$, $N_0$, $C_{\mathrm{perim}}$) | Sonny v1.0.0 `all_rect` ($\beta_0$, $N_0$) | Ours Thm 1, all $N \geq 1$ ($\beta_0$, $N_0$) | Ours Thm 2, $N \geq N_1$ ($\beta_1$, $N_1$) | Ours Thm 3(a), all $N \geq 1$ ($\beta_0^{\mathrm{sharp}}$, $N_0$) |
|---:|---|---|---|---|---|
| $2$ | $1/1000$, $160$, $16/9$ | $1/10000$, $160$ | $1/64000$, $140$ | $1/4000$, $719$ | $3.1 \times 10^{-4}$, $32$ |
| $3$ | $1/6000$, $658$, $20736/14641$ | $1/25000$, $552$ | $1/216000$, $315$ | $1/9000$, $1837$ | $2.6 \times 10^{-5}$, $132$ |
| $4$ | $1/16000$, $1520$, $64000000/47045881$ | $1/50000$, $1360$ | $1/512000$, $560$ | $1/16000$, $3542$ | $6.8 \times 10^{-6}$, $300$ |
| $5$ | $1/30000$, $2667$, $377801998336/282429536481$ | $1/90000$, $2525$ | $1/1000000$, $875$ | $1/25000$, $5869$ | $2.7 \times 10^{-6}$, $540$ |

Summary of tradeoffs and new contributions beyond Zenodo `24820663`:

- **Overlapping dimensions and coupling thresholds:** On $d = 2$–$5$, Sonny v1.0.0's `all_rect` thresholds ($1/10000, 1/25000, 1/50000, 1/90000$) exceed our universal closed-form Theorem 1 values ($1/(8000 d^3)$) and (for $d = 3, 4, 5$) our Theorem 3(a) values, while Sonny's `perim_sep` values are larger still because they leave $C_{\mathrm{perim}}(d)^{|\ell|}$ unabsorbed. Conversely, in the pure-area large-$N$ regime (comparing apples-to-apples against `all_rect`), our Theorem 2 ($\beta_1(d) = 1/(1000 d^2)$) is $2.50\times$ ($d=2$), $2.78\times$ ($d=3$), $3.125\times$ ($d=4$), and $3.60\times$ ($d=5$) larger than `all_rect` (and equals `perim_sep` at $d=4$ and exceeds it by $1.20\times$ at $d=5$), and at $d=2$ our Theorem 3(a) ($\beta_0^{\mathrm{sharp}}(2) = 3.1 \times 10^{-4}$) is $3.10\times$ larger than `all_rect` for all $N \geq 1$. Beyond $d = 5$, Theorems 1 and 2 hold analytically for *all* $d \geq 2$ with polynomial thresholds $\Omega(d^{-3})$ and $\Omega(d^{-2})$, whereas Zenodo `24820663` certifies only $d \in \{2, 3, 4, 5\}$.
- **Rank floors and small-$N$ regime:** On $d = 2$–$5$, our Theorem 3(a) rank split $N_0 \in \{32, 132, 300, 540\}$ is $4.18\times$–$5.00\times$ lower than Sonny's `all_rect` $N_0 \in \{160, 552, 1360, 2525\}$ (and Theorem 1's $N_0(d) = 35 d^2 \in \{140, 315, 560, 875\}$ is also strictly lower), while Theorem 2 requires a higher rank floor $N_1(d) \in \{719, 1837, 3542, 5869\}$ to sustain $\beta_1(d) = 1/(1000 d^2)$. More importantly, Sonny v1.0.0 applies only for $N \geq N_0(d)$ and leaves $1 \leq N < N_0(d)$ `CITED / OPEN` (invoking Osterwalder–Seiler without explicit constants), whereas our Theorems 1 and 3(a) prove explicit, self-contained bounds for *all* $N \geq 1$ (including $N = 1$, Proposition 5).
- **Perimeter conventions and constants:** Sonny v1.0.0 keeps the sharper prefactor $C_{1,d} = 2$ (with $N^{|\ell|/4 - 1}$) and decay rate $C_{2,d} \geq \ln 2 \approx 0.6931$ ($\alpha \leq 1/2$); its `perim_sep` form carries an extra factor $C_{\mathrm{perim}}(d)^{|\ell|}$ (with $C_{\mathrm{perim}}(d) = (\Delta_d/(\Delta_d-1))^{2(d-1)} \in [1.3376, 1.7778]$ for $d = 2$–$5$), while its `all_rect` form absorbs it via $|\ell| \leq 4\,\operatorname{area}(\ell)$ for all $R, T \geq 1$. Our Theorems 1–3(a) are pure-area bounds valid for all $R, T \geq 1$ via $|\ell| \leq 2\,\operatorname{area}(\ell) + 2$, with $C_{2,d} \geq 1/2$, $C_N = N^{1/4}$, and larger prefactors $C_{1,d} = 13$ (Theorems 1 and 3(a)) or $19$ (Theorem 2).
- **Truncated-model base:** Sonny v1.0.0 (labeled Theorem 3.1 of `arXiv:2505.16585` in v1.0.0; Theorem 3.2 in `v3`) achieves base $\frac{160}{9}(d-1)\beta$ (prefactor $2$, $\theta = 1/2$, $\rho = 9/10$, $B \in [\frac{9}{80(d-1)}N, \frac{1}{8(d-1)}N]$, $N \geq N_0^{\mathrm{trunc}}(d) = 160(d-1)$ with $B_{\mathrm{trunc}} = 18$; at $d = 4$, $(160/3)\beta$ at $N_0^{\mathrm{trunc}} = 480$, $B \in [18, 20]$). Our Theorem 3(b) yields the smaller base $\frac{121}{40}(d-1)\beta$ at $B \leq \frac{N}{20(d-1)}$, $\theta = 9/10$, $\rho = 10/11$, $N \geq 100$ (when the $\rho = 10/11$ hypothesis holds — e.g., at $d = 4, \beta \leq 1/16000$, $N \geq 1500$, and $B$ the largest odd integer $\leq N/60$, so $B \geq 25$ and $N/B \leq 1619/25$), improving the slope by $\frac{160/9}{121/40} = \frac{6400}{1089} \in [5.876951, 5.876952]\times$ at the cost of prefactor $10$ (vs $2$). Even matching Sonny's exact $d = 4, N \geq 480, B \leq N/24$ ($B = 19$ at $N = 480$), $\theta = 1/2$, $\rho = 9/10$, and prefactor $2$ at $\beta \leq 1/16000$, our asymmetric negative-deformation bound (Lemma 6(3)) certifies $\frac{80}{3}(1 + 480^{-1/2})\beta \leq 27.884\beta$ vs $(160/3)\beta$ (a factor of $[1.912697, 1.912698]\times$ smaller).
- **Proof scope, errata repairs, and mechanization:** Zenodo `24820663` has stronger *arithmetic* mechanization — kernel-checked Lean 4.34.1 (`trustLevel = 0`, axioms `[propext]`, zero Mathlib) for lattice-geometry invariants and the finite rational/Taylor chains of its 8 configurations plus `B_trunc = 18`, dual-checked by `fractions.Fraction` and 256-bit `flint.arb` — whereas our submission uses Python `fractions.Fraction` and `flint.arb` outward rounding (no Lean 4 formalization) alongside exact finite-$N$/finite-box Bessel/Toeplitz and MLE checks (Proposition 12). Conversely, Zenodo `24820663` is *conditional* on the unformalized structural MLE/trajectory proofs of `arXiv:2505.16585` (and does not address the line 1110 rank-cutoff mismatch, line 1671 deformation induction, line 1938 dropped $|\cdot|$ bars, or line 902 `$+3$` typo), whereas our submission provides a complete, self-contained, zero-black-box proof of the full `YM-B13` statement (including direct $\mathfrak{u}(N)$ Casimir MLE, Raney/BFS animal bound, 2D projection area proof, explicit small-$N$ bijection, repaired global history-cancellation Lemma 8(4), repaired terminal boundary Lemma 9, repaired $\delta_{p_0}$ orientation balance, and repaired $|\cdot|$ bars).

---

## 8. Errata and Gaps Found in `arXiv:2505.16585v3`

Direct line-by-line inspection of the LaTeX source of `arXiv:2505.16585v3` (`main.tex`, 2257 lines; note `sky.sty` shares the `definition` counter across all theorem-like environments) identified the following substantive errors/gaps (items 1–4 verified with exact witnesses in `verify.py` Section 7) and minor typos:

1. **False inequality $|\ell| \leq \operatorname{area}(\ell)$ (line 1987, proof of Theorem 4.1 / `thm:area-law`):** Claims `e^{2d|\ell|} \leq e^{2d|\area(\ell)|}`. For rectangles of sides $R \leq T$, $|\ell| = 2(R+T) > RT = \operatorname{area}(\ell)$ holds for all $1 \times T$, all $2 \times T$, and $(3,3), (3,4), (3,5)$ (equivalently, $|\ell| \leq \operatorname{area}(\ell)$ holds iff $(R-2)(T-2) \geq 4$, as already publicly noted by Sonny v1.0.0, [doi:10.5281/zenodo.24820663](https://doi.org/10.5281/zenodo.24820663), `2026-12-04`, which replaced it with $|\ell| \leq 4\,\operatorname{area}(\ell)$ in its `all_rect` variant). The sharp uniform bound is $|\ell| \leq 4\,\operatorname{area}(\ell)$ (or $|\ell| \leq 2\,\operatorname{area}(\ell) + 2$, Lemma 1(3)). Since $(e^8 \cdot 50 / 10^3)^d \in [22215.27, 22215.28]$ at $d=2$, $[3311140.26, 3311140.27]$ at $d=3$, and $[493518501.14, 493518501.15]$ at $d=4$, the passage from line 1989 to line 1990 ($\alpha = 2 \times 10^{3d}\max(\dots)$) is invalid without enlarging $10^{3d}$ (e.g. to $10^{6d}$) or modifying the cluster bound.
2. **Unquantified small-$N$ black box and rank-cutoff mismatch (lines 369 vs 1110, proof of Theorem 1.2 / `thm:area-law-main`):** Equation (369) assumes $N \geq 10^{10} d^{10}$, whereas line 1110 minimizes over $N \leq 10^{10d} d^{10}$ (a factor of $10^{10(d-1)}$ mismatch) and invokes Osterwalder–Seiler (1978) Theorem 5.1 without explicit $\beta_0(d, N)$, $C_{1,d}$, or $C_{2,d}$. Our Proposition 5 replaces this entirely with an explicit, self-contained proof for all $N \geq 1$.
3. **Dropped absolute value bars in terminal string bound (line 1938, proof of Lemma 4.43 / `lemma:terminal-string-bound`):** Drops $|\cdot|$ around $\exp_{K(p)}(2\beta \operatorname{Re}\operatorname{Tr}(U_p))$. When $K(p)$ is odd, $\exp_{K(p)}(x)$ can be negative (e.g. $\exp_1(-2) = -1 < 0$). Line 1941 correctly uses $|\exp_{K(p)}(x)| \leq e^{B-K(p)}\exp_B(x)$, so retaining absolute values fixes the step (as done in our Proposition 10).
4. **Incomplete inductive step for area-support bound (line 1671, proof of Proposition 4.35 / `prop: terminal string decomposition`):** Claims that inductively applying Lemma 4.25 (`lemma:area-after-loop-operation-original`) yields $\underline{\operatorname{area}}(\ell) \leq \underline{\operatorname{area}}(s) + |\operatorname{supp}(B-K)| + 8(d-1)|Q|$. However, step-by-step induction counts the *number of deformation steps* $\sum_p (B-K(p))$, not the *support size* $|\operatorname{supp}(B-K)|$, when the same plaquette is deformed more than once. Our Lemma 8(4) proves the stronger bound $\operatorname{area}(\ell) \leq \underline{\operatorname{area}}(s) + |\operatorname{supp}(B-K)|$ rigorously via global history cancellation.
5. **Overestimate on negative deformation complexity (line 902, Lemma 3.14 / `lemma:splitting-complexity-deformation`):** Writes `at most 3 new edges, so \iota(s') \leq (|s|+3)/4 - n`. Since one edge of $s_1$ is removed and $3$ edges of $p$ are added, $|cb| = |\ell_1| + 2$, giving $\iota(s') \leq \iota(s) + \frac{1}{2}$ (Lemma 6(3)), which we exploit to sharpen the deformation term.
6. **Minor typos in `arXiv:2505.16585v3`:** line 430 (`> 0` should be `\geq 0` at $x=0$); line 490 (`e^{-2N\beta}\exp_B(x)` should be `\exp_B(x)`); line 503 (`|x|^k/k!` should be `|x|^j/j!`); lines 538 & 551 (`\oplus` should be `\ominus`); lines 587 & 589 (`U_{\tilde{p}}` should be `U_{p_0}`); line 605 (spurious `\sum_{j=0}^k`); line 891 (`|s|-n` should be `|s|/4 - n`); lines 1000 & 1002 (`|f(s,K)|` should be `|(Mf)(s,K)|`); line 1188 ($0/0$ convention at $k=1$); line 1191 (omits $e^k \leq e^m$ step); lines 1560 & 1566 (omit `\cup \ell`; line 1566 also writes `Q_i, Q_{i+1}` for `Q_j, Q_{j+1}`); line 1790 (`s\Delta_{\partial Q} J, Q'` should be `(s,K)\Delta_{\partial \tilde{Q}} J, Q'`, and `\partial Q'` should be `\partial \tilde{Q}`); lines 1821–1822 (omit `, Q` and `\beta`); line 1836 (`splittings` should be `mergers`); line 1843 (cites merger lemma instead of deformation lemma); line 1907 (`\partial_1 Q` should be `\partial_1 \Omega`); line 1971 (`|\phi(s,K,Q)|`, `P_\Lambda^+`); line 1985 (missing `|\cdot|` around `\phi(\ell, B)`, jumps $B/50 \to B/40$); line 1989 (spurious `|\ell|` factor from commented line 1210).

---

## 9. Verified References

1. S. Cao, R. Nissim, and S. Sheffield, *Expanded regimes of area law for lattice Yang–Mills theories*, [arXiv:2505.16585v3](https://arxiv.org/abs/2505.16585v3) (2025). (HTTP 200 verified.)
2. S. Cao, R. Nissim, and S. Sheffield, *Dynamical approach to area law for lattice Yang–Mills*, [arXiv:2509.04688v2](https://arxiv.org/abs/2509.04688v2) (2025). (HTTP 200 verified.)
3. S. Cao, M. Park, and S. Sheffield, *Random surfaces and lattice Yang–Mills*, *Comm. Amer. Math. Soc.* **5** (2025), 774–896, [doi:10.1090/cams/59](https://doi.org/10.1090/cams/59), [arXiv:2307.06790](https://arxiv.org/abs/2307.06790). (Crossref + HTTP 200 verified.)
4. K. Osterwalder and E. Seiler, *Gauge field theories on a lattice*, *Ann. Phys.* **110** (1978), 440–471, [doi:10.1016/0003-4916(78)90039-8](https://doi.org/10.1016/0003-4916(78)90039-8). (Crossref HTTP 200 verified.)
5. S. Chatterjee, *Rigorous solution of strongly coupled $\mathrm{SO}(N)$ lattice gauge theory in the large $N$ limit*, *Comm. Math. Phys.* **366** (2019), 203–268, [doi:10.1007/s00220-019-03353-3](https://doi.org/10.1007/s00220-019-03353-3). (Crossref HTTP 200 verified.)
6. H. Shen, S. A. Smith, and R. Zhu, *A new derivation of the finite $N$ master loop equation for lattice Yang–Mills*, *Electron. J. Probab.* **29** (2024), Paper No. 29, 1–18, [doi:10.1214/24-EJP1090](https://doi.org/10.1214/24-EJP1090). (Crossref HTTP 200 verified.)
7. B. Durhuus and J. Fröhlich, *A connection between $\nu$-dimensional Yang–Mills theory and $(\nu - 1)$-dimensional, non-linear $\sigma$-models*, *Comm. Math. Phys.* **75** (1980), 103–151, [doi:10.1007/BF01222514](https://doi.org/10.1007/BF01222514). (Crossref HTTP 200 verified.)
8. K. G. Wilson, *Confinement of quarks*, *Phys. Rev. D* **10** (1974), 2445–2459, [doi:10.1103/PhysRevD.10.2445](https://doi.org/10.1103/PhysRevD.10.2445). (Crossref HTTP 200 verified.)
9. D. J. Gross and E. Witten, *Possible third-order phase transition in the large-$N$ lattice gauge theory*, *Phys. Rev. D* **21** (1980), 446–453, [doi:10.1103/PhysRevD.21.446](https://doi.org/10.1103/PhysRevD.21.446). (Crossref HTTP 200 verified.)
10. G. N. Raney, *Functional composition patterns and power series reversion*, *Trans. Amer. Math. Soc.* **94** (1960), 441–451, [doi:10.1090/S0002-9947-1960-0114765-9](https://doi.org/10.1090/S0002-9947-1960-0114765-9). (Crossref HTTP 200 verified.)
11. Sonny, *Explicit Tightened Constants for Large-N Lattice U(N) Yang-Mills Area Law (arXiv:2505.16585)*, v1.0.0, Zenodo (2026-12-04), [doi:10.5281/zenodo.24820663](https://doi.org/10.5281/zenodo.24820663), [zenodo.org/records/24820663](https://zenodo.org/records/24820663). (Zenodo API + archive verified; CC-BY-4.0, bundle `gcy-ym-arealaw-explicit-2505-v1`, SHA-256 `0657524e72e7b9dbdb28cdbf28877cc158f88a330cf7422e96c0a2deedd3bfeb`.)
