# Research and Verification Log — PC-141 `YM-B13`

## Chronological Record

1. **Duplicate and scope check.**
   - Queried the GitHub API live on `OpenRSI-Foundation/physics-commons` for `2505.16585` (`0` issues), `YM-B13` (`1` issue: `#4220`, the open Yang–Mills roadmap challenge, no solution issue), and `Osterwalder` (`4` issues, none solving `YM-B13`). Confirmed `YM-B13` is open and unclaimed.
   - Checked local toolchain: `python-flint 0.9.0`, `mpmath 1.4.1`, `sympy 1.14.0`, `numpy 2.5.4`, `scipy 1.18.1` available; `lean`, `elan`, and `lake` are not installed locally, so we pursued a 100% self-contained analytic proof paired with exact `Fraction` and `flint.arb` outward-rounded certification.

2. **Primary source download and full `.tex` audit.**
   - Downloaded the LaTeX sources of `arXiv:2505.16585v3` (2257 lines), `arXiv:2509.04688v2` (458 lines), and `arXiv:2307.06790` (5457 lines) into temporary scratch storage (kept outside the clean deliverable package).
   - Read all uncommented sections of `arXiv:2505.16585v3/main.tex` line-by-line (both `2505.16585v3` and `2509.04688v2` use `sky.sty`'s shared `definition` counter across theorem-like environments: `thm:area-law-main` is Theorem 1.2 in `2505.16585v3`, and `thm:main` is Theorem 1.6 in `2509.04688v2`).
   - Found four substantive gaps/errors:
     - Line 1987: false inequality $|\ell| \leq \operatorname{area}(\ell)$ (fails for $1\times T$, $2\times T$, $3\times 3$, $3\times 4$, $3\times 5$), breaking line 1989 -> 1990 because $(e^8 \cdot 50 / 10^3)^d > 1$ for all $d \geq 2$.
     - Line 1110 vs 369: $N \leq 10^{10d} d^{10}$ vs $N \geq 10^{10} d^{10}$, and unquantified Osterwalder–Seiler black box for small $N$.
     - Line 1938: dropped $|\cdot|$ bars around $\exp_{K(p)}$ (negative at odd $K(p)$, e.g. $\exp_1(-2) = -1$).
     - Line 1671: step-by-step induction on `lemma:area-after-loop-operation-original` counts deformation multiplicity rather than $|\operatorname{supp}(B-K)|$.
   - Also logged 18 minor typos and one self-correction during our own audit: initially suspected line 1191 omitted $e^{2e(d-1)|\ell|}$ vs $e^{2(d-1)|\ell|}$, then caught that $e^k \leq e^m$ for $1 \leq k \leq m$ makes line 1191 valid (just skipping that one step).

3. **Self-contained proof design and dead ends.**
   - Replaced `CPS2023` Proposition 5.3 / Weingarten recursion with a 12-line $\mathfrak{u}(N)$ Haar left-invariance + Casimir completeness proof of the single-location master loop equation (requiring only $C^1$ weights, no holomorphy or Taylor expansion).
   - Replaced the Osterwalder–Seiler small-$N$ black box with an exact cluster-bijection high-temperature expansion valid for all $N \geq 1$ (including $N = 1$). Considered Jensen's inequality for $Z_\Lambda / Z_{\Lambda, A \cup D}$, but dropped it since positivity of $\mathbb{E}_{\Lambda, A \cup D}[\operatorname{Re}\operatorname{Tr}(U_p)]$ on arbitrary free-box complements is non-trivial; kept the unconditional pointwise lower bound $e^{S_p} \geq e^{-2N\beta}$.
   - *Dead end / correction in lattice-animal proof:* Initially wrote a site-percolation proof giving $A_G(v, n) \leq \frac{\Delta-1}{(\Delta-2)^2} a(\Delta)^n$, which loses a factor $c_\Delta = (\frac{\Delta-1}{\Delta-2})^\Delta \leq 81/16$ when pulling out $a(\Delta)^{n-1}$ in the connected-cluster sum. Replaced it with a self-contained Raney/BFS binary-tree encoding proving $A_G(v, n) \leq T(\Delta, n) \leq a(\Delta)^{n-1}$ with unit prefactor.
   - *Dead end / bug caught in parameter sweep:* First version of the parameter-sweep script threw `OverflowError` in `math.exp` at large $d$ (fixed by log-space arithmetic); next missed `(1+t_S)` factor in the small-$N$ line before correcting it; also caught that `a_d^{n_i}` vs `a_d^{n_i-1}` changes `b` vs `b/a_d` (resolved cleanly by the Raney bound with unit prefactor).
   - *Optimization breakthrough:* Combining $|\ell| \leq 2\,\operatorname{area}(\ell) + 2$, coupled splitting+merger count $2(d-1)B/N$, asymmetric negative-deformation complexity $+1/2$, elementary $k! \geq (k/e)^k$ truncated-exponential tail, Raney animal constant $a_d$, and terminal constant $16d - 23$ lowered the threshold from $10^{-10d} d^{-1}$ to the universal closed form $\beta_0(d) = \frac{1}{8000 d^3}$ ($N_0(d) = 35 d^2$, $C_{1,d} = 13$, $C_{2,d} = 1/2$, $C_N = N^{1/4}$), and $\beta_1(d) = \frac{1}{1000 d^2}$ for $N \geq \lceil 60 d^2 \log(10d) \rceil$.

4. **Verification implementation and fixes.**
   - Wrote `verify.py` and `verify.sh` using `flint.arb` with exact `arf.man_exp()` outward-rounded decimal conversion.
   - *Run 1:* `TypeError` in `Fraction(man, 1 << (-exp))` because `flint.fmpz` is not an `int` — fixed via `int(man), int(exp)`.
   - *Run 2:* Sections 1–3 (including all of Theorem 1) passed immediately; Section 4 (`Theorem 2` analytic tail for $d \geq 10$) failed `good_ub_10 <= e^{-1/2}` (`0.61507` vs `0.60653`) due to using the coarse $d \geq 2$ lower bound $a_d/(8d-13) \geq 9/4$ instead of the elementary $d \geq 10$ bound $\exp(1 - 1/132)$. Tightening to $\exp(1 - 1/132)$ gave `good_ub_10 <= 0.5912 <= 0.6065`.
   - *Run 3:* Fixed missing `arb.log10()` (`log() / arb(10).log()`).
   - *Run 4:* Section 5 failed at $d = 3$ (`C2L >= 0.176 < 0.5`) because the earlier sweep used Stirling $\sqrt{2\pi(B+1)}$ whereas `verify_params_arb` uses the simpler elementary $k! \geq (k/e)^k$. Re-computed exact optimal rational $(\beta_0^{\mathrm{sharp}}(d), N_0(d))$ directly under `verify_params_arb` (`d=2: 31/100000, N0=32`, `d=3: 13/500000, N0=132`, etc.).
   - *Prototype check catch:* In the preliminary `U(2)` Bessel/character test, `bessel_I` returned before adding the final `term` (leaving `~1e-53` residual) and `sum c_{a,b}^2` equaled `Z_2(2 beta)` (2-plaquette $S^2$) rather than `Z_2(beta)`. Fixed both in `verify.py` (difference strictly encloses `0`), and changed `arb(2)` to `arb(4)` in `exact_u2_cube_Wp` truncation tail bounds (`S_out`, `S_out_shift`, and `N_tail`) to account for both $\pm$ index signs and $|c_1| + |c_2| \leq 4 e^{2z}$.
   - *Analytic hygiene fix:* Replaced hardcoded `Bmin_10 = 767` in Section 4 with the analytically proved `Bmin_10 = 680` and added explicit assertions for $\log(100) > 4.6$, $\sqrt{27600} > 100$, and explicit $\mathbb{S}_-$ Casimir contraction verification for $N = 2, 3$.
   - *Run 5:* `sh verify.sh > check_output.txt` exited `0`, byte-exact identical on re-run (`cmp` OK), all 6/6 tamper tests caught.

5. **Reference verification.**
   - Queried Crossref API and arXiv live for every cited work. Three initial guessed DOIs (`Cha19`, `SSZ24`, `DF80`) resolved to unrelated papers; replaced them with the verified exact DOIs (`10.1007/s00220-019-03353-3`, `10.1214/24-EJP1090`, `10.1007/BF01222514`) via Crossref search. Confirmed HTTP 200 on all 10 references (all 8 DOIs + `2505.16585v3`, `2509.04688v2`, `2307.06790`).
   - Moved downloaded preprint source archives out of the package directory so the deliverable contains only clean files.

6. **Referee audit fix round.**
   - Independent referee confirmed all core theorems (1, 2, 3a/b, Lemmas 1–4, 6–8, Props 5, 10–12, Raney/BFS, `u(N)` MLE, small-`N` bijection, 2D projection, `arf.man_exp()` rounding, `6/6` tamper, 8 DOIs + 3 arXiv URLs) and flagged four substantive polish/bound items, `sky.sty` shared-counter numbering corrections, and seven minor wording nits.
   - Fixed Theorem 2 `d >= 10` bad-plaquette analytic tail factor `32` -> `320` (writing `4 a_d < 32 e d = 320 e (d/10)`, giving certified `bad <= 0.000004 <= e^{-1/2}`), updated `\partial_0 \Omega` condition (i) to specify a good edge occurrence `e` with `n_e(s, K) = 1`, fixed the `U(2)` character identity tail bound in `verify.py` to `4 * (I_tail_sum(15) + I_tail_sum(14)) * exp(z)`, and completed the Lemma 9(2) Case 3 leaf-deletion step for roots of components disjoint from `Q`.
   - Verified `sky.sty`'s shared `definition` counter directly against the `.tex` sources and updated all theorem/proposition/lemma/remark numbers (`1.2`, `1.3(4)`, `2.17`, `3.2`, `3.14`, `4.25`, `4.35`, `4.43` in `arXiv:2505.16585v3`, and `1.6` in `arXiv:2509.04688v2`), removing the earlier false mismatch note on `CNS2025b` Theorem 1.6 and noting line 1566's `Q_i, Q_{i+1}` typo.
   - Applied all seven minor precision/wording fixes (Theorem 3(b) `\leq` and `\rho = 10/11` caveat, cyclic backtrack conjugation, Lemma 1(3) clockwise orientation, Lemma 2/strings free-group reduction wording, `arXiv:2307.06790` Theorem 5.7 citation, Lemma 8(3) revival boundary zeroing, Theorem 1 `r(d) \leq`), re-ran `PYTHONDONTWRITEBYTECODE=1 sh verify.sh > check_output.txt` (byte-exact rerun verified, `6/6` tamper caught), and re-verified privacy/CRLF/whitespace hygiene.
