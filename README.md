# PC-141 · `YM-B13` — Rank-Independent $\mathrm{U}(N)$ Area Law with Explicit Certified Constants

Complete, self-contained proof and certified `flint.arb` + exact `Fraction` verification package for **Yang–Mills collection (`PC-141`), block `YM-B13`**:

> For the $\mathrm{U}(N)$ Wilson law on free cubes $\Lambda = [-L, L]^d$ ($d \geq 2$) with defining action $\exp(2\beta \sum_{p \in \mathcal{P}_\Lambda^+} \operatorname{Re}\operatorname{Tr} U_p)$, $\beta \geq 0$, and normalized Wilson trace $W_\ell(U) = \frac{1}{N}\operatorname{Tr}(U_\ell)$, prove for some $\beta_0(d) > 0$ independent of $N$ that $|\langle W_\ell \rangle_{\Lambda, \beta, N}| \leq C_{1,d} C_N^{|\ell|} \exp(-C_{2,d}\,\operatorname{area}(\ell))$ for every rectangle $\ell$ in $\Lambda$ whenever $\beta \leq \beta_0(d)$.

## Summary of Main Results

| Result | Scope | Coupling threshold | Rank split $N_0(d)$ | $C_{1,d}$ | $C_{2,d}$ | $C_N$ |
|---|---|---|---|---:|---:|---:|
| **Theorem 1** (universal) | all $d \geq 2$, $N \geq 1$, $L \geq 1$ | $\beta_0(d) = \dfrac{1}{8000\, d^3}$ | $35\, d^2$ | $13$ | $1/2$ | $N^{1/4}$ |
| **Theorem 2** (large $N$) | all $d \geq 2$, $N \geq N_1(d)$, $L \geq 1$ | $\beta_1(d) = \dfrac{1}{1000\, d^2}$ | $\lceil 60\, d^2 \log(10d) \rceil$ | $19$ | $1/2$ | $N^{1/4}$ |
| **Theorem 3(a)** ($d = 2$) | $N \geq 1$, $L \geq 1$ | $3.1 \times 10^{-4}$ ($\geq 16.79$ dec gain) | $32$ ($\geq 11.50$ dec gain) | $13$ | $1/2$ | $N^{1/4}$ |
| **Theorem 3(a)** ($d = 3$) | $N \geq 1$, $L \geq 1$ | $2.6 \times 10^{-5}$ ($\geq 25.89$ dec gain) | $132$ ($\geq 12.65$ dec gain) | $13$ | $1/2$ | $N^{1/4}$ |
| **Theorem 3(a)** ($d = 4$) | $N \geq 1$, $L \geq 1$ | $6.8 \times 10^{-6}$ ($\geq 35.43$ dec gain) | $300$ ($\geq 13.54$ dec gain) | $13$ | $1/2$ | $N^{1/4}$ |
| **Theorem 3(b)** (truncated) | $B$ odd $\leq \frac{N}{20(d-1)}$, $N \geq 100$ | $\gamma \leq \frac{121}{40}(d-1)\beta$ | — | $10$ | $-\log\gamma$ | $N^{1/4}$ |

"Gain" is relative to `arXiv:2505.16585v3` (`10^{-10d} d^{-1}` and `10^{10} d^{10}`). For the truncated model (when the $\rho = \frac{10}{11}$ hypothesis holds), $\gamma \leq \frac{121}{40}(d-1)\beta$ is at least $[661.15, 661.16]\times$ ($d=2$), $[495.86, 495.87]\times$ ($d=3$), $[440.77, 440.78]\times$ ($d=4$), and $[367.30, 367.31]\times$ ($d=10$) sharper than `10^3 d beta` in `arXiv:2505.16585v3` Theorem 3.2, and $[5.876951, 5.876952]\times$ sharper than $\frac{160}{9}(d-1)\beta$ in Sonny v1.0.0 ([Zenodo 24820663](https://zenodo.org/records/24820663), `2026-12-04`; see `proof.md` §7.2 for the full comparison across $d = 2$–$5$, including the matching $d = 4, N \geq 480, B \leq N/24, \theta = 1/2, \rho = 9/10$ bound $\leq 27.884\beta$ vs $(160/3)\beta$).

## Genuine Novelty Beyond `arXiv:2505.16585v3` and Prior Deposit (Zenodo `24820663`)

Sonny's prior public deposit *Explicit Tightened Constants for Large-N Lattice U(N) Yang-Mills Area Law (arXiv:2505.16585)*, v1.0.0 ([Zenodo 24820663](https://zenodo.org/records/24820663), [doi:10.5281/zenodo.24820663](https://doi.org/10.5281/zenodo.24820663), published `2026-12-04`) predates this submission and already reports tightened large-$N$ bounds conditional on `arXiv:2505.16585` for $d = 2$–$5$ (with Lean 4.34.1 arithmetic checks, `C_{1,d} = 2`, `C_{2,d} \ge \ln 2`, and the `|\ell| \le \operatorname{area}(\ell)` disclosure in Theorem 4.1). See `proof.md` §7.2 for the full side-by-side table covering coupling thresholds, rank floors, perimeter conventions, formalization, and truncated-model bases. The new contributions here are:

1. **100% self-contained proof (zero black boxes):**
   - Derives the single-location finite-$N$ master loop equation directly via $\mathfrak{u}(N)$ Haar left-invariance and the Casimir completeness identity (no Weingarten recursion or `CPS2023` citation required).
   - Replaces the unquantified Osterwalder–Seiler small-$N$ black box (left `CITED / OPEN` below $N_0(d)$ in Zenodo `24820663`) with an explicit 1-page high-temperature cluster bijection valid for all $N \geq 1$ (including $N = 1$).
   - Proves the sharp lattice-animal bound $A_G(v, n) \leq a(\Delta)^{n-1}$ via a self-contained Raney/BFS encoding (no Grimmett citation) and proves $\operatorname{area}(\ell) = \underline{\operatorname{area}}(\ell) = RT$ by 2D projection.
2. **All-$d$ polynomial scaling, lower rank splits, and smaller truncated base:** Proves $\beta_0(d) = \frac{1}{8000 d^3}$ for *all* $d \geq 2$ and *all* $N \geq 1$ (and $\beta_1(d) = \frac{1}{1000 d^2}$ for $N \geq \lceil 60 d^2 \log(10d) \rceil$, which is $2.50\times$–$3.60\times$ larger than Zenodo `24820663`'s `all_rect` thresholds on $d = 2$–$5$), lowers the rank split to $N_0 \in \{32, 132, 300, 540\}$ on $d = 2$–$5$ (vs `160, 552, 1360, 2525`), and lowers the truncated-model base from $\frac{160}{9}(d-1)\beta$ to $\frac{121}{40}(d-1)\beta$ (when $\rho = 10/11$ holds, or $\leq 27.884\beta$ vs $(160/3)\beta$ at matching $d=4, N=480, B=19, \theta=1/2, \rho=9/10$).
3. **Full errata audit and structural repairs of `arXiv:2505.16585v3`:** Identifies and fixes four substantive gaps/errors — including the $|\ell| \leq \operatorname{area}(\ell)$ step on line 1987 (also disclosed by Zenodo `24820663`), the $10^{10d}$ vs $10^{10}$ rank-cutoff mismatch on line 1110, the dropped $|\cdot|$ around $\exp_{K(p)}$ on line 1938 where $\exp_1(-2) = -1 < 0$, and the incomplete step-by-step deformation induction on line 1671 (repaired via global history cancellation with the exact $\delta_{p_0}$ orientation sign) — plus 19 minor typos (using `sky.sty`'s shared `definition` counter numbering).
4. **Independent exact finite-$N$ / finite-box verification:** Certified `flint.arb` checks of exact 2D free-cube $\mathrm{U}(N)$ Wilson loops via Toeplitz determinants of Bessel functions ($N = 1, 2, 3, 4$), exact 3D unit-cube ($S^2$) $\mathrm{U}(1)$ and $\mathrm{U}(2)$ Wilson loops with certified truncation tails, exact verification of the single-location master loop equation, Casimir identity, and Raney bijection, plus Revision 1 regression checks (exact BFS of $\Omega$ for $d=2, L=2, P=\varnothing, B=3, \ell=\partial p$ verifying $(p^2, K_1, \varnothing) \in \partial_1 \Omega$, signed edge-current balance with $\delta_{p_0}$ vs $\delta_{p_0^{-1}}$, conjugate-pair cancellation, and Zenodo `24820663` ratios).

## Contents

- [`proof.md`](proof.md) — Complete self-contained proof of Theorems 1–3, Propositions 5, 10–12, Lemmas 1–4, 6–9, comparison with `arXiv:2509.04688v2` and Sonny v1.0.0 (`10.5281/zenodo.24820663`), errata audit of `arXiv:2505.16585v3`, and verified bibliography.
- [`verify.py`](verify.py) — Deterministic verification suite using `fractions.Fraction` and `flint.arb` with exact outward-rounded decimal conversion via `arf.man_exp()`, 8 tamper-detection self-tests, and Section 9 Revision 1 regression checks.
- [`verify.sh`](verify.sh) — Minimal reproducible driver (`sh verify.sh`).
- [`check_output.txt`](check_output.txt) — Exact captured output of `sh verify.sh` (byte-exact across repeated runs).
- [`candidate.json`](candidate.json) — Machine-readable summary of claims, certified enclosures, and verification status.
- [`log.md`](log.md) — Contemporaneous research log including discoveries, dead ends, and corrections.

## Reproduction

Requires Python 3 with `python-flint` (`flint.arb`). Run:

```sh
sh verify.sh > check_output.txt
```

Expected exit code: `0`, final line `=== ALL CHECKS PASSED (exit 0) ===`, matching `check_output.txt` byte-for-byte.

## Reproduction and provenance

Run `sh verify.sh` in this directory. The recorded output is in [check_output.txt](check_output.txt). The derivation is in [proof.md](proof.md) and the research summary in [log.md](log.md).

[Timestamped research trajectory](trace/events.jsonl) includes the recoverable research tool calls, their outputs and final verification. Each row is one pair. Timestamps are in UTC. Earlier screening results need not be part of the proof. Event names beginning with A refer to Antigravity and C to Codex. The last row records a fresh run of the packaged check. Failed attempts are retained where logged. The source harness may have truncated output. External works may be represented by their locators. Private conversation, internal reasoning, unrelated operations, local identifiers and access details are excluded or redacted. Historical commands depend on session state and should not be executed.

Original text and data are offered under CC BY 4.0 and original code under Apache-2.0. External sources remain subject to their own terms.
