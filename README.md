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

"Gain" is relative to `arXiv:2505.16585v3` (`10^{-10d} d^{-1}` and `10^{10} d^{10}`). For the truncated model (when the $\rho = \frac{10}{11}$ hypothesis holds), $\gamma \leq \frac{121}{40}(d-1)\beta$ is at least $[661.15, 661.16]\times$ ($d=2$), $[495.86, 495.87]\times$ ($d=3$), $[440.77, 440.78]\times$ ($d=4$), and $[367.30, 367.31]\times$ ($d=10$) sharper than `10^3 d beta` in `arXiv:2505.16585v3` Theorem 3.2.

## Genuine Novelty Beyond `arXiv:2505.16585v3`

1. **100% self-contained proof (zero black boxes):**
   - Derives the single-location finite-$N$ master loop equation directly via $\mathfrak{u}(N)$ Haar left-invariance and the Casimir completeness identity (no Weingarten recursion or `CPS2023` citation required).
   - Replaces the unquantified Osterwalder–Seiler small-$N$ black box with an explicit 1-page high-temperature cluster bijection valid for all $N \geq 1$ (including $N = 1$).
   - Proves the sharp lattice-animal bound $A_G(v, n) \leq a(\Delta)^{n-1}$ via a self-contained Raney/BFS encoding (no Grimmett citation) and proves $\operatorname{area}(\ell) = \underline{\operatorname{area}}(\ell) = RT$ by 2D projection.
2. **Exponential-to-polynomial sharpening in $d$:** Replaces $\beta_0(d) = \min(10^{-10d} d^{-1}, \min_{N \leq 10^{10d} d^{10}} \beta_0^{\mathrm{OS}}(d, N))$ with $\beta_0(d) = \frac{1}{8000 d^3}$ for all $N \geq 1$ (and $\beta_1(d) = \frac{1}{1000 d^2}$ for $N \geq \lceil 60 d^2 \log(10d) \rceil$), with explicit dimension-independent $C_{1,d} = 13$, $C_{2,d} = 1/2$, and $C_N = N^{1/4}$, via five coupled sharpenings (coupled splitting+merger count $2(d-1)B/N$, asymmetric negative-deformation complexity $+1/2$, exact elementary truncated-exponential tail, Raney linear-in-$d$ animal constant $a_d = \frac{(8d-13)^{8d-13}}{(8d-14)^{8d-14}}$, and terminal-string constant $16d - 23$ with $|\ell| \leq 2\,\operatorname{area}(\ell) + 2$).
3. **Rigorous errata audit of `arXiv:2505.16585v3`:** Identifies and fixes four substantive gaps/errors (including the false $|\ell| \leq \operatorname{area}(\ell)$ step on line 1987, the $10^{10d}$ vs $10^{10}$ rank-cutoff mismatch on line 1110, the dropped $|\cdot|$ around $\exp_{K(p)}$ on line 1938 where $\exp_1(-2) = -1 < 0$, and the incomplete step-by-step deformation induction on line 1671) plus 19 minor typos (using `sky.sty`'s shared `definition` counter numbering).
4. **Independent exact finite-$N$ / finite-box verification:** Certified `flint.arb` checks of exact 2D free-cube $\mathrm{U}(N)$ Wilson loops via Toeplitz determinants of Bessel functions ($N = 1, 2, 3, 4$), exact 3D unit-cube ($S^2$) $\mathrm{U}(1)$ and $\mathrm{U}(2)$ Wilson loops with certified truncation tails, and exact verification of the single-location master loop equation, Casimir identity, and Raney bijection.

## Contents

- [`proof.md`](proof.md) — Complete self-contained proof of Theorems 1–3, Propositions 5, 10–12, Lemmas 1–4, 6–9, errata audit of `arXiv:2505.16585v3`, and Crossref/arXiv-verified bibliography.
- [`verify.py`](verify.py) — Deterministic verification suite using `fractions.Fraction` and `flint.arb` with exact outward-rounded decimal conversion via `arf.man_exp()`, plus 6 tamper-detection self-tests.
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
