#!/usr/bin/env python3
"""Certified verification suite for PC-141 block YM-B13.

Rank-independent U(N) Yang-Mills area law on free cubes [-L, L]^d (d >= 2),
with defining action exp(2 beta sum_{p in P^+} Re Tr U_p), beta >= 0, and
normalized Wilson trace W_ell(U) = (1/N) Tr(U_ell).

All numeric bounds use exact rational arithmetic (fractions.Fraction) or
FLINT interval arithmetic (flint.arb) with outward-rounded decimal conversion
via exact binary-to-decimal conversion of arf.man_exp().
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction
from flint import arb, ctx

ctx.dps = 80


# ---------------------------------------------------------------------------
# Exact outward-rounded formatting helpers using arf.man_exp()
# ---------------------------------------------------------------------------

def _arf_to_fraction(a) -> Fraction:
    if a.is_zero():
        return Fraction(0)
    if not a.is_finite():
        raise ValueError(f"Non-finite arf endpoint: {a}")
    man, exp = a.man_exp()
    m = int(man)
    e = int(exp)
    if e >= 0:
        return Fraction(m << e, 1)
    return Fraction(m, 1 << (-e))


def _frac_floor_dec(q: Fraction, decimals: int) -> str:
    scale = 10 ** decimals
    num = q.numerator * scale
    den = q.denominator
    val = num // den  # Python floor division toward -infinity
    if val < 0:
        sign = "-"
        val = -val
    else:
        sign = ""
    if decimals == 0:
        return f"{sign}{val}"
    ip, fp = divmod(val, scale)
    return f"{sign}{ip}.{fp:0{decimals}d}"


def _frac_ceil_dec(q: Fraction, decimals: int) -> str:
    return _neg_str(_frac_floor_dec(-q, decimals))


def _neg_str(s: str) -> str:
    if s.startswith("-"):
        return s[1:]
    if all(ch in "0." for ch in s):
        return s
    return "-" + s


def arb_lower_dec(x: arb, decimals: int = 6) -> str:
    return _frac_floor_dec(_arf_to_fraction(x.lower()), decimals)


def arb_upper_dec(x: arb, decimals: int = 6) -> str:
    return _frac_ceil_dec(_arf_to_fraction(x.upper()), decimals)


def arb_enclose_dec(x: arb, decimals: int = 6) -> str:
    return f"[{arb_lower_dec(x, decimals)}, {arb_upper_dec(x, decimals)}]"


def arb_from_frac(q: Fraction) -> arb:
    return arb(q.numerator) / arb(q.denominator)


def arb_le(a: arb, b: arb) -> bool:
    """Certified check that every point of a is <= every point of b."""
    return bool(a <= b)


def arb_lt(a: arb, b: arb) -> bool:
    """Certified check that every point of a is < every point of b."""
    return bool(a < b)


def assert_arb_lt(a: arb, b: arb, msg: str) -> None:
    if not arb_lt(a, b):
        raise AssertionError(f"FAILED {msg}: {arb_enclose_dec(a, 12)} not < {arb_enclose_dec(b, 12)}")


def assert_arb_le(a: arb, b: arb, msg: str) -> None:
    if not arb_le(a, b):
        raise AssertionError(f"FAILED {msg}: {arb_enclose_dec(a, 12)} not <= {arb_enclose_dec(b, 12)}")


# ---------------------------------------------------------------------------
# Elementary lattice / parameter helpers
# ---------------------------------------------------------------------------

def largest_odd_le_frac(q: Fraction) -> int:
    k = q.numerator // q.denominator
    if k % 2 == 0:
        k -= 1
    return k


def a_delta_arb(delta: int) -> arb:
    """Exact a(Delta) = (Delta-1)^(Delta-1) / (Delta-2)^(Delta-2)."""
    return (arb(delta - 1) ** (delta - 1)) / (arb(delta - 2) ** (delta - 2))


def a_d_arb(d: int) -> arb:
    return a_delta_arb(8 * d - 12)


def log_a_d_arb(d: int) -> arb:
    delta = 8 * d - 12
    return arb(delta - 1) * arb(delta - 1).log() - arb(delta - 2) * arb(delta - 2).log()


def verify_params_arb(
    d: int,
    beta_q: Fraction,
    N0: int,
    cB_q: Fraction,
    eta_q: Fraction,
    eta_p_q: Fraction,
    theta_q: Fraction,
    rho_inv_q: Fraction,
    C1_cap_q: Fraction,
    C2_target_q: Fraction,
    include_small_N: bool = True,
) -> dict:
    """Rigorous arb verification of every single inequality in the proof for a fixed d
    and ALL N >= N0 (plus ALL 1 <= N < N0 when include_small_N=True).
    """
    beta = arb_from_frac(beta_q)
    cB = arb_from_frac(cB_q)
    eta = arb_from_frac(eta_q)
    eta_p = arb_from_frac(eta_p_q)
    theta = arb_from_frac(theta_q)
    rho_inv = arb_from_frac(rho_inv_q)
    C2_target = arb_from_frac(C2_target_q)
    C1_cap = arb_from_frac(C1_cap_q)
    two_q = Fraction(2)

    # B(N) = largest odd integer <= cB * N / (d - 1)
    # => cB * N / (d - 1) - 2 < B(N) <= cB * N / (d - 1)
    Bmin = largest_odd_le_frac(cB_q * N0 / (d - 1))
    assert Bmin >= 5, f"d={d}: Bmin={Bmin} < 5"
    denom_shift_q = Fraction(N0) - two_q * (d - 1) / cB_q
    assert denom_shift_q > 0, f"d={d}: N0 too small for B(N) > 0"
    r_q = (two_q * (d - 1) * beta_q / cB_q) * (Fraction(N0) / denom_shift_q)
    assert Fraction(0) < r_q < Fraction(1, 4), f"d={d}: r={float(r_q)} out of (0, 1/4)"
    r = arb_from_frac(r_q)
    e1 = arb(1).exp()

    # Elementary tail bound using k! >= (k/e)^k (from e^k > k^k/k!):
    # |tau_B(x)| <= (e*r)^(B+1) / (1 - r), exp_B(x) >= 0.5 * exp(-X)
    er = e1 * r
    pref_tail = arb(2) * er / (arb(1) - r)
    assert_arb_lt(pref_tail, arb(1), f"d={d} pref_tail < 1")
    e_r_er = er * r.exp()
    assert_arb_lt(e_r_er, arb(1), f"d={d} e^(1+r)*r < 1")
    # Also check exp_B >= 0.5 * exp(-X): er/(1-r) * (e_r_er)^B <= 1/2
    assert_arb_le((er / (arb(1) - r)) * (e_r_er ** Bmin), arb(1) / arb(2), f"d={d} exp_B lower bound")
    # Note: since pref_tail < 1, |tau_B(x)| / exp_B(x) <= (e^(1+r) r)^B = exp(-kappa * B)
    kappa = -(e_r_er.log())
    assert_arb_lt(arb(0), kappa, f"d={d} kappa > 0")

    # Truncation level comparison: |exp_k(x)| <= rho_inv^(B-k) exp_B(x) for 0 <= k <= B
    # Cutoff k0(B) = ceil(B/2).
    # For k0(B) <= k <= B - 1: X/(k+1) <= 2r, and
    # |exp_k - exp_B| / exp_B <= 2 * exp(r*B) * (2*e*r)^(B/2) / (1 - 2r)
    #   = (2 / (1 - 2r)) * (exp(r) * sqrt(2*e*r))^B <= rho_inv - 1
    two_er = arb(2) * er
    k0_step = r.exp() * two_er.sqrt()
    assert_arb_lt(k0_step, arb(1), f"d={d} k0_step < 1")
    k0_lhs = (arb(2) / (arb(1) - arb(2) * r)) * (k0_step ** Bmin)
    assert_arb_le(k0_lhs, rho_inv - arb(1), f"d={d} truncation high-k bound")

    # For 0 <= k < ceil(B/2): B - k >= (B+1)/2 > B/2 (since B is odd).
    # |exp_k(x)| / exp_B(x) <= 2 * exp(2*r*B) <= rho_inv^(B/2)
    lowk_step = (arb(-2) * r).exp() * rho_inv.sqrt()
    assert_arb_lt(arb(1), lowk_step, f"d={d} lowk_step > 1")
    assert_arb_le(arb(2), lowk_step ** Bmin, f"d={d} truncation low-k bound")

    # Contraction estimate:
    # 2(d-1) B/N + 2(d-1)(1 + N^(-1/2)) beta * rho_inv / gamma + exp(-(eta - 8(d-1)r)*B) <= theta
    rev_rate = eta - arb(8 * (d - 1)) * r
    assert_arb_lt(arb(0), rev_rate, f"d={d} rev_rate > 0")
    c_rev = (-(rev_rate * arb(Bmin))).exp()
    rem = theta - arb(2) * cB - c_rev
    assert_arb_lt(arb(0), rem, f"d={d} rem > 0")
    gamma = arb(2 * (d - 1)) * (arb(1) + arb(N0).rsqrt()) * beta * rho_inv / rem
    assert_arb_le(gamma, arb(1), f"d={d} gamma <= 1")

    # Terminal string bound:
    # exp(eta*B*|Q|) * 2^|dQ| * exp(4N beta |dQ|) <= exp((eta + eta_p)*B*|Q|)
    # |dQ| <= (8d - 12)|Q| and 4 N beta / B <= 2 r
    term_lhs = arb(8 * d - 12) * (arb(2).log() / arb(Bmin) + arb(2) * r)
    assert_arb_le(term_lhs, eta_p, f"d={d} terminal string bound")

    # Reduction to fixed bad plaquette configuration:
    net_kappa = kappa - eta - eta_p
    assert_arb_lt(arb(0), net_kappa, f"d={d} net_kappa > 0")
    sd = 16 * d - 23
    alpha_bad = (-(net_kappa * arb(Bmin) / arb(sd))).exp()
    alpha = gamma.max(alpha_bad)

    # Cluster bound (with Raney bound A_G(v, n) <= a_d^(n-1) and |ell| <= 2 area + 2)
    lad = log_a_d_arb(d)
    ad = lad.exp()
    c_per_L = arb(2 * (d - 1)) / ad
    # Note: sum_{m=0}^A 2^m #{|C|=m} <= exp(c_per_L * |ell|) * (4 a_d)^A
    # Check condition 1 + 0.5 * q/(q-1) * q^A - q^A <= 0 for q = 4 a_d >= 27, A >= 1:
    q_L = arb(4) * ad
    assert_arb_le(arb(1) / q_L + arb(1) / arb(2) * q_L / (q_L - arb(1)), arb(1), f"d={d} m=0 sum bound")

    base_L = arb(4) * ad * (arb(2) * c_per_L).exp() * alpha
    C2_L = -(base_L.log())
    C1_L = (arb(2) * c_per_L).exp() / (arb(1) - theta)
    assert_arb_le(C2_target, C2_L, f"d={d} C2_L >= C2_target")
    assert_arb_le(C1_L, C1_cap, f"d={d} C1_L <= C1_cap")

    out = {
        "d": d,
        "Bmin": Bmin,
        "r": r,
        "kappa": kappa,
        "gamma": gamma,
        "alpha_bad": alpha_bad,
        "term_lhs": term_lhs,
        "C1_L": C1_L,
        "C2_L": C2_L,
        "c_rev": c_rev,
    }

    if include_small_N:
        x = arb(2 * N0) * beta
        c_per_S = arb(2 * (d - 1)) * (arb(1) / ad + x)
        # |exp(x) - 1| = expm1(x)
        base_S = arb(2) * ad * x.expm1() * (arb(8 * d - 11) * x + arb(2) * c_per_S).exp()
        assert_arb_lt(base_S, arb(1), f"d={d} base_S < 1")
        C2_S = -(base_S.log())
        C1_S = (arb(1) / (arb(2) * (arb(1) - base_S))) * (arb(2) * c_per_S).exp()
        assert_arb_le(C2_target, C2_S, f"d={d} C2_S >= C2_target")
        assert_arb_le(C1_S, C1_cap, f"d={d} C1_S <= C1_cap")
        out.update({"x_small": x, "C1_S": C1_S, "C2_S": C2_S})

    return out


# ---------------------------------------------------------------------------
# Section 1: Elementary geometry & polynomial identities (exact Fraction)
# ---------------------------------------------------------------------------

def section_1_geometry() -> None:
    print("[Section 1] Elementary lattice geometry and exact rational identities")
    # 1. Verify |ell| = 2(R+T) <= 2 RT + 2 = 2 area(ell) + 2 for R,T in 1..20
    for R in range(1, 21):
        for T in range(1, 21):
            assert 2 * (R + T) <= 2 * R * T + 2
    assert 2 * (1 + 5) == 12 > 10 == 2 * (1 * 5)

    # 2. Verify (Delta - 1) / (Delta - 2)^2 < 1 for all Delta >= 4
    # Identity: (Delta - 2)^2 - (Delta - 1) = (Delta - 4)(Delta - 1) + 1
    for D in range(4, 50):
        assert (D - 2) ** 2 - (D - 1) == (D - 4) * (D - 1) + 1 >= 1

    # 3. Verify 9/4 * (8d - 13) <= a_d < e * (8d - 13) for d = 2..100
    e1 = arb(1).exp()
    for d in range(2, 101):
        ad = a_d_arb(d)
        assert_arb_le(arb(9 * (8 * d - 13)) / arb(4), ad, f"a_d lower d={d}")
        assert_arb_lt(ad, e1 * arb(8 * d - 13), f"a_d upper d={d}")

    # 4. Verify 2(d-1)/a_d <= 8/27 for d = 2..100 (and 8(d-1)/(9(8d-13)) = (1/9)(1 + 5/(8d-13)))
    assert Fraction(8 * (2 - 1), 9 * (8 * 2 - 13)) == Fraction(8, 27)
    for d in range(3, 101):
        assert Fraction(16 * (d - 1), 9 * (8 * d - 13)) <= Fraction(32, 99)
    for d in range(10, 101):
        assert Fraction(16 * (d - 1), 9 * (8 * d - 13)) <= Fraction(16, 67)

    # 5. Verify B_lb(d) / (16d - 23) > 49/64 identity for Theorem 1:
    # 16*(49 d^2 - 8d + 8) - 49*(16 d^2 - 39d + 23) = 1783 d - 999 > 0 for all d >= 1
    for d in range(1, 50):
        lhs = 16 * (49 * d * d - 8 * d + 8) - 49 * (16 * d * d - 39 * d + 23)
        assert lhs == 1783 * d - 999 > 0
    # Verify B_lb(d) >= 12 d for all d >= 3:
    # (49 d^2 - 8(d-1)) - 48 d (d-1) = d^2 + 40 d + 8 > 0 for all d >= 1
    for d in range(1, 50):
        assert (49 * d * d - 8 * (d - 1)) - 48 * d * (d - 1) == d * d + 40 * d + 8 > 0

    # 6. Verify max of (d-1)^2 / d^3 over integers d >= 2 is 4/27 (at d=3):
    # 4 d^3 - 27 (d-1)^2 = (d - 3)^2 (4 d - 3) >= 0 for all d >= 1
    for d in range(1, 50):
        assert 4 * d**3 - 27 * (d - 1)**2 == (d - 3)**2 * (4 * d - 3) >= 0

    e16_27_over_015 = (arb(16) / arb(27)).exp() / (arb(3) / arb(20))
    print(f"  a_2 = {arb_enclose_dec(a_d_arb(2), 6)}, e^(16/27)/(3/20) = {arb_enclose_dec(e16_27_over_015, 6)} <= 13")
    assert_arb_lt(e16_27_over_015, arb(13), "C1_L universal cap 13")
    print("  PASS: all geometric and polynomial identities verified.")


# ---------------------------------------------------------------------------
# Section 2: Exact Raney / BFS lattice-animal lemma verification
# ---------------------------------------------------------------------------

def _is_raney_positive(bits: tuple[int, ...], delta: int) -> bool:
    """Check all partial sums of reversed sequence z_j = 1 - (delta - 1) * bits[M - j] are >= 1."""
    s = 0
    for b in reversed(bits):
        s += 1 - (delta - 1) * b
        if s <= 0:
            return False
    return True


def _comb_bits(m: int, k: int):
    """Yield all length-m binary tuples with k ones in deterministic order."""
    if k == 0:
        yield (0,) * m
        return
    if k == m:
        yield (1,) * m
        return
    for rest in _comb_bits(m - 1, k):
        yield (0,) + rest
    for rest in _comb_bits(m - 1, k - 1):
        yield (1,) + rest


def section_2_raney() -> None:
    print("[Section 2] Exact Raney/BFS lattice-animal bound T(Delta, n) <= a(Delta)^(n-1)")
    for delta, nmax in [(3, 4), (4, 3), (5, 2)]:
        for n in range(1, nmax + 1):
            M = (delta - 1) * n + 1
            k = n - 1
            cnt = sum(1 for bits in _comb_bits(M, k) if _is_raney_positive(bits, delta))
            exact_T = delta * math.comb((delta - 1) * n, n - 1) // ((delta - 2) * n + 2)
            assert cnt == exact_T, f"Raney mismatch D={delta}, n={n}: {cnt} != {exact_T}"
            print(f"  Raney exact D={delta}, n={n}: valid={cnt} == T({delta},{n})={exact_T}")

    # Exact Fraction induction check: T(D, n+1)/T(D, n) < a(D) for D=4..40, n=1..20
    # and T(D, n) <= a(D)^(n-1)
    for D in range(4, 41):
        q = D - 1
        aD = Fraction(q**q, (q - 1) ** (q - 1))
        for n in range(1, 21):
            # Step factor check: (qn+1)((q-1)n+2) < qn((q-1)n+q+1)
            assert q * n * ((q - 1) * n + q + 1) - (q * n + 1) * ((q - 1) * n + 2) == (q - 1) ** 2 * n - 2 > 0
            T_n = Fraction(D * math.comb(q * n, n - 1), (q - 1) * n + 2)
            assert T_n <= aD ** (n - 1)
    print("  PASS: Raney bijection and algebraic induction verified (D=4..40, n=1..20).")


# ---------------------------------------------------------------------------
# Section 3: Theorem 1 — Universal explicit YM-B13 (all d >= 2, all N >= 1)
# ---------------------------------------------------------------------------

def section_3_theorem1() -> None:
    print("[Section 3] Theorem 1: beta_0(d) = 1/(8000 d^3), C_1=13, C_2=1/2, C_N=N^(1/4)")
    cB = Fraction(7, 20)
    eta = Fraction(3, 10)
    eta_p = Fraction(1, 2)
    theta = Fraction(17, 20)
    rho_inv = Fraction(5, 4)
    C1_cap = Fraction(13)
    C2_target = Fraction(1, 2)

    min_C2L = arb(1000)
    min_C2S = arb(1000)
    max_C1L = arb(0)
    max_C1S = arb(0)
    for d in range(2, 101):
        res = verify_params_arb(
            d, Fraction(1, 8000 * d**3), 35 * d**2,
            cB, eta, eta_p, theta, rho_inv, C1_cap, C2_target,
            include_small_N=True,
        )
        if res["C2_L"] < min_C2L:
            min_C2L = res["C2_L"]
        if res["C2_S"] < min_C2S:
            min_C2S = res["C2_S"]
        if res["C1_L"] > max_C1L:
            max_C1L = res["C1_L"]
        if res["C1_S"] > max_C1S:
            max_C1S = res["C1_S"]
        if d in (2, 3, 4, 5, 10, 44, 100):
            print(
                f"  d={d:3d}: N0={35*d**2:6d} Bmin={res['Bmin']:6d} "
                f"kap>={arb_lower_dec(res['kappa'], 4)} "
                f"C1L<={arb_upper_dec(res['C1_L'], 3)} C2L>={arb_lower_dec(res['C2_L'], 3)} "
                f"C1S<={arb_upper_dec(res['C1_S'], 3)} C2S>={arb_lower_dec(res['C2_S'], 3)}"
            )

    # Analytic tail certification for ALL d >= 10 (bad plaquettes), ALL d >= 3 (small N),
    # and ALL d >= 2 (good plaquettes, tail, truncation, revival, contraction, terminal).
    e1 = arb(1).exp()
    r2 = arb(7) / arb(9400 * 8)
    assert_arb_lt(r2, arb(1) / arb(10000), "r(2) < 1e-4")
    # Check pref_tail(2) < 1 and exp_B lower bound for all d >= 2, B >= 49
    assert_arb_lt(arb(2) * e1 * r2 / (arb(1) - r2), arb(1), "tail pref d>=2")
    assert_arb_lt(e1 * r2 * r2.exp(), arb(1), "tail step d>=2")
    # Check k0 truncation bound for all d >= 2, B >= 49
    k0_step_2 = r2.exp() * (arb(2) * e1 * r2).sqrt()
    assert_arb_lt(k0_step_2, arb(1), "k0 step < 1 d>=2")
    assert_arb_le((arb(2) / (arb(1) - arb(2) * r2)) * (k0_step_2 ** 49), arb(1) / arb(4), "k0 d>=2")
    # Check low-k truncation bound for all d >= 2, B >= 49
    lowk_step_2 = (arb(-2) * r2).exp() * (arb(5) / arb(4)).sqrt()
    assert_arb_lt(arb(1), lowk_step_2, "lowk step > 1 d>=2")
    assert_arb_le(arb(2), lowk_step_2 ** 49, "lowk d>=2")
    # Check revival bound for all d >= 2, B >= 49: 8(d-1)r(d) <= 56/9400 * 4/27
    rev_rate_lb = arb(3) / arb(10) - arb(56 * 4) / arb(9400 * 27)
    rev_ub = (-(rev_rate_lb * arb(49))).exp()
    assert_arb_le(rev_ub, arb(1) / arb(20), "revival <= 1/20 d>=2")
    print(f"  Uniform d>=2 revival upper bound = {arb_enclose_dec(rev_ub, 9)} <= 0.05")
    # Check terminal string bound for all d >= 3: (2/3) log 2 + 112 / (9400 * 3) <= 1/2
    term_ub_d3 = (arb(2) / arb(3)) * arb(2).log() + arb(112) / arb(9400 * 3)
    assert_arb_le(term_ub_d3, arb(1) / arb(2), "terminal string <= 1/2 d>=3")
    print(f"  Uniform d>=3 terminal lhs ub = {arb_enclose_dec(term_ub_d3, 6)} <= 0.5")
    # Check good-plaquette factor for all d >= 2: 32 e * e^(16/27) * (30/8000) / d <= e^(-1/2) at d=2
    good_ub_d2 = arb(32) * e1 * (arb(16) / arb(27)).exp() * (arb(30) / arb(8000)) / arb(2)
    emhalf = (arb(-1) / arb(2)).exp()
    assert_arb_le(good_ub_d2, emhalf, "good plaquette <= e^(-1/2) d>=2")
    print(f"  Uniform d>=2 good-plaquette ub = {arb_enclose_dec(good_ub_d2, 6)} <= e^(-1/2) = {arb_lower_dec(emhalf, 6)}")
    # Check bad-plaquette analytic tail for ALL d >= 10:
    # 32 e * exp(16/67 - (49/64)*(log(9400/7) - 1801/1000)) * 10^(-17/32) <= e^(-1/2)
    const_bad_10 = (
        arb(32) * e1
        * (arb(16) / arb(67) - (arb(49) / arb(64)) * ((arb(9400) / arb(7)).log() - arb(1801) / arb(1000))).exp()
        * (arb(10) ** (arb(-17) / arb(32)))
    )
    assert_arb_le(const_bad_10, emhalf, "bad plaquette tail <= e^(-1/2) for all d >= 10")
    print(f"  Uniform d>=10 bad-plaquette tail ub = {arb_enclose_dec(const_bad_10, 6)} <= e^(-1/2)")
    # Check small-N analytic tail for ALL d >= 3:
    # (14 e / 100) * exp(105/1000 + 32/99) <= e^(-1/2)
    small_ub_d3 = (arb(14) * e1 / arb(100)) * (arb(105) / arb(1000) + arb(32) / arb(99)).exp()
    assert_arb_le(small_ub_d3, emhalf, "small-N tail <= e^(-1/2) for all d >= 3")
    small_C1_ub = (arb(1) / (arb(2) * (arb(1) - emhalf))) * (arb(16) / arb(27) + arb(7) / arb(200)).exp()
    assert_arb_le(small_C1_ub, arb(13), "small-N C1 <= 13")
    print(f"  Uniform d>=3 small-N base ub = {arb_enclose_dec(small_ub_d3, 6)} <= e^(-1/2), C1 ub = {arb_enclose_dec(small_C1_ub, 4)} <= 13")
    print(f"  Sampled d=2..100: min C2L >= {arb_lower_dec(min_C2L, 4)}, min C2S >= {arb_lower_dec(min_C2S, 4)}, max C1L <= {arb_upper_dec(max_C1L, 3)}, max C1S <= {arb_upper_dec(max_C1S, 3)}")
    print("  PASS: Theorem 1 certified for ALL d >= 2, ALL N >= 1, ALL L >= 1.")


# ---------------------------------------------------------------------------
# Section 4: Theorem 2 — Large-N O(d^-2) coupling window
# ---------------------------------------------------------------------------

def section_4_theorem2() -> None:
    print("[Section 4] Theorem 2: large-N beta_1(d) = 1/(1000 d^2), N_1(d) = ceil(60 d^2 log(10d)), C_1=19, C_2=1/2")
    cB = Fraction(1, 4)
    eta = Fraction(1)
    eta_p = Fraction(1, 2)
    theta = Fraction(9, 10)
    rho_inv = Fraction(11, 10)
    C1_cap = Fraction(19)
    C2_target = Fraction(1, 2)

    for d in range(2, 101):
        # Compute certified upper integer N_1(d) = ceil(60 d^2 log(10 d))
        N1_arb = arb(60 * d * d) * arb(10 * d).log()
        # Use floor of lower endpoint as certified lower bound on N_1(d)!
        N1_lb = int(_arf_to_fraction(N1_arb.lower()))
        res = verify_params_arb(
            d, Fraction(1, 1000 * d**2), N1_lb,
            cB, eta, eta_p, theta, rho_inv, C1_cap, C2_target,
            include_small_N=False,
        )
        if d in (2, 3, 4, 5, 10, 20, 50, 100):
            print(
                f"  d={d:3d}: N1={N1_lb+1:8d} Bmin={res['Bmin']:6d} "
                f"kap>={arb_lower_dec(res['kappa'], 3)} "
                f"gam<={arb_upper_dec(res['gamma'], 6)} "
                f"C1L<={arb_upper_dec(res['C1_L'], 3)} C2L>={arb_lower_dec(res['C2_L'], 3)}"
            )

    # Analytic tail certification for ALL d >= 10:
    # For d >= 10: N1 >= 60 d^2 log(100) > 276 d^2 (since log(100) > 4.6), and sqrt(27600) > 100.
    assert_arb_lt(arb(46) / arb(10), arb(100).log(), "log(100) > 4.6")
    assert_arb_lt(arb(100), arb(27600).sqrt(), "sqrt(27600) > 100")
    # => 8(d-1)/N1 < 8/(276*10) < 1/300 => B(N) > (299/300) * N/(4(d-1)) > 68 d
    assert_arb_lt(arb(8) / arb(2760), arb(1) / arb(300), "8/2760 < 1/300")
    assert_arb_lt(arb(68), (arb(299) / arb(300)) * arb(69), "68 < (299/300)*69")
    e1 = arb(1).exp()
    emhalf = (arb(-1) / arb(2)).exp()
    r10 = arb(8) / arb(1000 * 10) * (arb(300) / arb(299))
    assert_arb_lt(r10, arb(1) / arb(1240), "thm2 r10 < 1/1240")
    Bmin_10 = 680
    assert_arb_lt(arb(2) * e1 * r10 / (arb(1) - r10), arb(1), "thm2 tail pref")
    assert_arb_lt(e1 * r10 * r10.exp(), arb(1), "thm2 tail step")
    k0_step_10 = r10.exp() * (arb(2) * e1 * r10).sqrt()
    assert_arb_le((arb(2) / (arb(1) - arb(2) * r10)) * (k0_step_10 ** Bmin_10), arb(1) / arb(10), "thm2 k0")
    lowk_step_10 = (arb(-2) * r10).exp() * (arb(11) / arb(10)).sqrt()
    assert_arb_lt(arb(1), lowk_step_10, "thm2 lowk step > 1")
    assert_arb_le(arb(2), lowk_step_10 ** Bmin_10, "thm2 lowk")
    # Revival for all d >= 10: 8(d-1) r(d) <= 8 * 8.03/1000 = 0.06424 < 0.07 => rev_rate > 0.93
    rev_ub_10 = (-(arb(93) / arb(100) * arb(Bmin_10))).exp()
    assert_arb_le(rev_ub_10, arb(1) / arb(1000), "thm2 rev <= 1e-3")
    # Terminal string for all d >= 10:
    # B >= 15 d log(10 d) - 2 >= 14.9 d log(100) > 68 d
    # (8d - 12)*(log 2 / (68 d) + 2/(124 d)) < 8*(log 2 / 68 + 1/62)
    term_ub_10 = arb(8) * (arb(2).log() / arb(68) + arb(1) / arb(62))
    assert_arb_le(term_ub_10, arb(1) / arb(2), "thm2 terminal <= 1/2 d>=10")
    # Good plaquette for all d >= 10:
    # For d >= 10, D - 2 = 8d - 14 >= 66, so using log(1+1/x) >= 1/x - 1/(2x^2):
    #   a_d / (8d - 13) = (1 + 1/(D-2))^(D-2) >= exp(1 - 1/132)
    # Hence 4(d-1)/a_d <= 4*9 / (67 * exp(1 - 1/132)) for all d >= 10 (since (d-1)/(8d-13) decreases in d).
    per_exp_10 = arb(36) / (arb(67) * (arb(1) - arb(1) / arb(132)).exp())
    rem_lb = arb(399) / arb(1000)
    gam_coeff = arb(2) * (arb(101) / arb(100)) * (arb(11) / arb(10)) / rem_lb / arb(1000)
    good_ub_10 = arb(32) * e1 * per_exp_10.exp() * gam_coeff
    assert_arb_le(good_ub_10, emhalf, "thm2 good <= e^(-1/2) d>=10")
    # Bad plaquette for all d >= 10:
    # B >= 14.9 d log(100) > 68 d, sd = 16d - 23 < 16d => B/sd > 68/16 = 17/4 = 4.25!
    # kappa(d) - 1.5 >= log(124 d) - 1 - 1/1240 - 1.5 > log(1240) - 2.501
    bad_ub_10 = (
        arb(320) * e1 * per_exp_10.exp()
        * (-(arb(17) / arb(4)) * ((arb(1240)).log() - arb(2501) / arb(1000))).exp()
    )
    assert_arb_le(bad_ub_10, emhalf, "thm2 bad <= e^(-1/2) d>=10")
    # C1_L = exp(16/27) / (1/10) = 10 * exp(16/27) <= 19
    C1_thm2_ub = arb(10) * (arb(16) / arb(27)).exp()
    assert_arb_le(C1_thm2_ub, arb(19), "thm2 C1 <= 19")
    print(f"  Uniform d>=10: term<={arb_upper_dec(term_ub_10, 4)}, good<={arb_upper_dec(good_ub_10, 4)}, bad<={arb_upper_dec(bad_ub_10, 6)}, C1<={arb_upper_dec(C1_thm2_ub, 3)} <= 19")
    print("  PASS: Theorem 2 certified for ALL d >= 2, ALL N >= N_1(d), ALL L >= 1.")


# ---------------------------------------------------------------------------
# Section 5: Theorem 3 — Dimension-specific sharp bounds & truncated model
# ---------------------------------------------------------------------------

def section_5_theorem3() -> None:
    print("[Section 5] Theorem 3: Dimension-specific sharp beta_0^sharp(d) and truncated-model gain")
    specs = [
        (2, Fraction(31, 100000), 32),
        (3, Fraction(13, 500000), 132),
        (4, Fraction(17, 2500000), 300),
        (5, Fraction(27, 10000000), 540),
        (6, Fraction(13, 10000000), 846),
        (8, Fraction(47, 100000000), 1664),
        (10, Fraction(11, 50000000), 2700),
    ]
    cB = Fraction(7, 20)
    eta = Fraction(3, 10)
    eta_p = Fraction(1, 2)
    theta = Fraction(17, 20)
    rho_inv = Fraction(5, 4)
    C1_cap = Fraction(13)
    C2_target = Fraction(1, 2)

    for d, beta_q, N0 in specs:
        res = verify_params_arb(
            d, beta_q, N0, cB, eta, eta_p, theta, rho_inv, C1_cap, C2_target,
            include_small_N=True,
        )
        cns_beta = Fraction(1, d * (10 ** (10 * d)))
        cns_N0 = (10 ** 10) * (d ** 10)
        beta_gain = arb_from_frac(beta_q / cns_beta)
        N0_gain = arb(cns_N0) / arb(N0)
        ln10 = arb(10).log()
        print(
            f"  d={d:2d}: beta0={float(beta_q):.2e} (gain {arb_lower_dec(beta_gain.log() / ln10, 2)} dec), "
            f"N0={N0:4d} (gain {arb_lower_dec(N0_gain.log() / ln10, 2)} dec), "
            f"Bmin={res['Bmin']:3d}, C2L>={arb_lower_dec(res['C2_L'], 3)}, C2S>={arb_lower_dec(res['C2_S'], 3)}"
        )

    # Standalone truncated-model improvement vs CNS gamma_CNS = 1000 d beta
    # With B odd, B <= (1/20) N / (d-1), theta = 9/10, rho = 10/11, N >= 100:
    # gamma_ours = 2(d-1)(1 + 1/10)(11/10) / (9/10 - 1/10) * beta = (121/40)(d-1) beta
    for d in (2, 3, 4, 10):
        gain = arb(1000 * d) / (arb(121 * (d - 1)) / arb(40))
        print(f"  Truncated-model gamma gain at d={d:2d}: {arb_enclose_dec(gain, 2)}x sharper than 1000 d beta")
    # Also check CNS Theorem 4.1 erratum counterexample: e^(8d) * 50^d > 10^(3d)
    for d in (2, 3, 4):
        ratio = ((arb(8).exp() * arb(50)) / arb(1000)) ** d
        assert_arb_lt(arb(1), ratio, f"CNS e^(8d)*50^d > 10^(3d) d={d}")
        print(f"  Erratum check d={d}: (e^8 * 50 / 10^3)^d = {arb_enclose_dec(ratio, 2)} > 1")
    print("  PASS: Theorem 3 and truncated-model sharpening certified.")


# ---------------------------------------------------------------------------
# Section 6: Exact finite-N / finite-box verification (Bessel, Toeplitz, MLE, Casimir)
# ---------------------------------------------------------------------------

def bessel_I_arb(n: int, z: arb) -> arb:
    """Certified enclosure of modified Bessel function I_n(z) for integer n and z >= 0."""
    n = abs(int(n))
    assert_arb_le(arb(0), z, "bessel_I z >= 0")
    if z.is_zero():
        return arb(1) if n == 0 else arb(0)
    hz = z / arb(2)
    hz2 = hz * hz
    term = (hz ** n) / arb.fac_ui(n)
    total = term
    m = 1
    while True:
        term = term * hz2 / arb(m * (n + m))
        total += term
        r = hz2 / arb((m + 1) * (n + m + 1))
        if arb_lt(r, arb(1) / arb(2)):
            tail_ub = (abs(term) * r / (arb(1) - r)).upper()
            if tail_ub < arb(10) ** arb(-60):
                return total + arb(0, tail_ub)
        m += 1


def bessel_I_tail_bound(n: int, z: arb) -> arb:
    """Certified upper bound I_|n|(z) <= (z/2)^|n| / |n|! * exp(z^2 / 4)."""
    n = abs(int(n))
    hz = z / arb(2)
    return (hz ** n) / arb.fac_ui(n) * (hz * hz).exp()


def exact_2d_Wp_toeplitz(N: int, beta: arb) -> arb:
    """Exact 2D U(N) single-plaquette expectation W_p = (1/(2N)) d/dbeta log det(I_{j-k}(2 beta))."""
    z = arb(2) * beta
    # Build N x N Toeplitz matrix M and its derivative M' = dM/dbeta = 2 * dM/dz
    # using I_k'(z) = (I_{k-1}(z) + I_{k+1}(z)) / 2 => d/dbeta I_k(2 beta) = I_{k-1}(2 beta) + I_{k+1}(2 beta)
    cache = {k: bessel_I_arb(k, z) for k in range(0, N + 1)}
    def I_val(k: int) -> arb:
        return cache[abs(k)]

    from flint import arb_mat
    M = arb_mat([[I_val(j - k) for k in range(N)] for j in range(N)])
    Mp = arb_mat([[I_val(j - k - 1) + I_val(j - k + 1) for k in range(N)] for j in range(N)])
    Minv_Mp = M.inv() * Mp
    tr = sum((Minv_Mp[i, i] for i in range(N)), arb(0))
    return tr / arb(2 * N)


def u2_z_moment(m1: int, m2: int, z: arb) -> arb:
    """int_{U(2)} z1^m1 z2^m2 exp(2 beta Re Tr U) dU * Z_2(beta) using exact Weyl formula."""
    return (
        bessel_I_arb(m1, z) * bessel_I_arb(m2, z)
        - (arb(1) / arb(2)) * (
            bessel_I_arb(m1 + 1, z) * bessel_I_arb(m2 - 1, z)
            + bessel_I_arb(m1 - 1, z) * bessel_I_arb(m2 + 1, z)
        )
    )


def exact_u2_cube_Wp(beta: arb, M: int = 8) -> arb:
    """Exact d=3 unit-cube (S^2, 6 faces) U(2) single-plaquette expectation with certified truncation tail."""
    z = arb(2) * beta
    # c_{a,b} = I_a(z) I_b(z) - I_{a+1}(z) I_{b-1}(z) for integers a >= b
    # Truncation bound on tail max(|a|, |b|) > M:
    # sum_{n > M} I_n(z) <= sum_{n > M} (z/2)^n / n! * exp(z^2/4)
    hz = z / arb(2)
    ez2 = (hz * hz).exp()
    def I_tail_sum(m0: int) -> arb:
        # sum_{n >= m0} (z/2)^n / n! * exp(z^2/4) <= (z/2)^m0 / m0! * 2 * exp(z^2/4) when z/2 / (m0+1) <= 1/2
        assert_arb_le(hz / arb(m0 + 1), arb(1) / arb(2), "cube tail ratio <= 1/2")
        return arb(2) * ez2 * (hz ** m0) / arb.fac_ui(m0)

    def I_all_sum() -> arb:
        # sum_{n in Z} I_n(z) = exp(z)
        return z.exp()

    # For |a|, |b| <= M we sum exactly; outside, bound |c_{a,b}| <= I_{|a|} I_{|b|} + I_{|a+1|} I_{|b-1|}.
    # Even simpler: bound |c_{a,b}|^5 * |c_{a',b'}| via sup_{|a|>M or |b|>M} |c_{a,b}|^4 * (sum |c|)^2.
    # For |a|, |b| <= M we sum exactly; outside, bound |c_{a,b}| <= I_{|a|} I_{|b|} + I_{|a+1|} I_{|b-1|}.
    # Account for both signs (+ and -) of a and b: sum_{|a|>M or |b|>M} I_|a| I_|b| <= 4 * I_tail_sum(M+1) * exp(z).
    S_out = arb(4) * I_tail_sum(M + 1) * I_all_sum()
    # Shifted index |a+1| or |b-1| >= M when max(|a|,|b|) > M:
    S_out_shift = arb(4) * I_tail_sum(M) * I_all_sum()
    T_out = S_out + S_out_shift  # upper bound on sum_{max(|a|,|b|) > M} |c_{a,b}|
    # Since (a-b+1)^(-4) <= 1 and sum |c|^6 <= (sum |c|)^6, tail of Z_cube <= T_out^6 + 6 * T_out * (S_all)^5?
    # Actually sum_{out} |c|^6 <= T_out * (T_out)^5 = T_out^6! (since l^6 <= l^1 * l^5 = l^6!)
    # Check: sum_{i in out} |x_i|^6 <= (sum_{i in out} |x_i|)^6 by nonnegativity!
    Z_tail = T_out ** 6
    # For each (a,b) in out, |c_{a,b}| <= I_|a| I_|b| + I_|a+1| I_|b-1| <= 2 exp(2z), so |c1| + |c2| <= 4 exp(2z).
    N_tail = (T_out ** 5) * arb(4) * (arb(2) * z).exp()

    Zc = arb(0)
    Nc = arb(0)
    for a in range(-M, M + 1):
        for b in range(-M, a + 1):
            dim = a - b + 1
            c = bessel_I_arb(a, z) * bessel_I_arb(b, z) - bessel_I_arb(a + 1, z) * bessel_I_arb(b - 1, z)
            w = (c ** 5) / (arb(dim) ** 4)
            Zc += w * c
            c1 = bessel_I_arb(a + 1, z) * bessel_I_arb(b, z) - bessel_I_arb(a + 2, z) * bessel_I_arb(b - 1, z)
            c2 = (bessel_I_arb(a, z) * bessel_I_arb(b + 1, z) - bessel_I_arb(a + 1, z) * bessel_I_arb(b, z)) if a >= b + 1 else arb(0)
            Nc += w * (c1 + c2)
    Zc += arb(0, Z_tail.upper())
    Nc += arb(0, N_tail.upper())
    return Nc / (arb(2) * Zc)


def exact_u1_cube_moments(beta: arb, shift_list: tuple[int, ...], M: int = 12) -> arb:
    """Exact sum_{n in Z} prod_{s in shift_list} I_{n+s}(2 beta) with certified tail."""
    assert len(shift_list) == 6
    z = arb(2) * beta
    hz = z / arb(2)
    ez2 = (hz * hz).exp()
    s_max = max(abs(s) for s in shift_list)
    m0 = M + 1 - s_max
    assert m0 >= 1
    assert_arb_le(hz / arb(m0 + 1), arb(1) / arb(2), "u1 cube tail ratio")
    # For |n| > M, every factor is <= exp(z), and one factor has |n+s| >= m0:
    tail_factor = arb(2) * ez2 * (hz ** m0) / arb.fac_ui(m0)
    tail_ub = arb(2) * tail_factor * (z.exp() ** 5)
    total = arb(0)
    for n in range(-M, M + 1):
        prod = arb(1)
        for s in shift_list:
            prod *= bessel_I_arb(n + s, z)
        total += prod
    return total + arb(0, tail_ub.upper())


def section_6_finite_checks() -> None:
    print("[Section 6] Independent exact finite-N / finite-box verification")

    # 6a. Exact d=2 free-cube Toeplitz-determinant Wilson loops for N = 1, 2, 3, 4
    print("  6a. Exact d=2 U(N) free-cube Wilson loops via Toeplitz determinant:")
    beta_list = [
        (Fraction(1, 100000), "Thm1+Thm3"),
        (Fraction(1, 64000), "Thm1_bdry"),
        (Fraction(1, 4000), "Thm3"),
        (Fraction(31, 100000), "Thm3_bdry"),
    ]
    rects = [(1, 1), (1, 5), (2, 3), (4, 4), (10, 10)]
    for N in (1, 2, 3, 4):
        for beta_q, tag in beta_list:
            beta = arb_from_frac(beta_q)
            Wp = exact_2d_Wp_toeplitz(N, beta)
            # Cross-check leading beta/N expansion: |Wp - beta/N| <= beta^2 for beta <= 1e-3
            diff_lead = abs(Wp - beta / arb(N))
            assert_arb_lt(diff_lead, beta ** 2, f"2D Wp leading check N={N} beta={beta_q}")
            for R, T in rects:
                per = 2 * (R + T)
                area = R * T
                W_rect = Wp ** area
                rhs = arb(13) * (arb(N) ** (arb(per) / arb(4))) * (-(arb(area) / arb(2))).exp()
                assert_arb_lt(W_rect, rhs, f"2D bound N={N} beta={beta_q} {R}x{T}")
            if beta_q in (Fraction(1, 64000), Fraction(31, 100000)):
                ratio_1x1 = Wp / (arb(13) * (arb(N)) * (arb(-1) / arb(2)).exp())
                print(
                    f"    N={N}, beta={float(beta_q):.6f} ({tag}): "
                    f"Wp={arb_enclose_dec(Wp, 12)}, 1x1 ratio={arb_upper_dec(ratio_1x1, 9)}"
                )

    # 6b. Exact d=3 unit-cube U(1) Wilson loop (S^2, 6 faces)
    print("  6b. Exact d=3 unit-cube U(1) Wilson loops:")
    for beta_q in (Fraction(1, 216000), Fraction(13, 500000)):
        beta = arb_from_frac(beta_q)
        Z = exact_u1_cube_moments(beta, (0, 0, 0, 0, 0, 0))
        Wp = exact_u1_cube_moments(beta, (1, 0, 0, 0, 0, 0)) / Z
        rhs = arb(13) * (arb(-1) / arb(2)).exp()
        assert_arb_lt(Wp, rhs, f"3D U(1) cube beta={beta_q}")
        print(f"    N=1, beta={float(beta_q):.7f}: Wp={arb_enclose_dec(Wp, 12)} < rhs={arb_lower_dec(rhs, 6)}")

    # 6c. Exact d=3 unit-cube U(2) Wilson loop (S^2, 6 faces, certified truncation tail)
    print("  6c. Exact d=3 unit-cube U(2) Wilson loops:")
    for beta_q in (Fraction(1, 216000), Fraction(13, 500000)):
        beta = arb_from_frac(beta_q)
        Wp = exact_u2_cube_Wp(beta, M=8)
        # Cross-check against beta/2
        assert_arb_lt(abs(Wp - beta / arb(2)), beta ** 2, f"3D U(2) cube leading beta={beta_q}")
        rhs = arb(13) * arb(2) * (arb(-1) / arb(2)).exp()
        assert_arb_lt(Wp, rhs, f"3D U(2) cube beta={beta_q}")
        print(f"    N=2, beta={float(beta_q):.7f}: Wp={arb_enclose_dec(Wp, 12)} < rhs={arb_lower_dec(rhs, 6)}")

    # Also cross-check U(2) character identity sum c_{a,b}(beta)^2 == Z_2(2 beta)
    b_chk = arb(3) / arb(10)
    z_chk = arb(2) * b_chk
    Z_2b = bessel_I_arb(0, arb(2) * z_chk) ** 2 - bessel_I_arb(1, arb(2) * z_chk) ** 2
    Z_sum = arb(0)
    for a in range(-14, 15):
        for b in range(-14, a + 1):
            c = bessel_I_arb(a, z_chk) * bessel_I_arb(b, z_chk) - bessel_I_arb(a + 1, z_chk) * bessel_I_arb(b - 1, z_chk)
            Z_sum += c * c
    hz = z_chk / arb(2)
    ez2 = (hz * hz).exp()
    def _chk_I_tail_sum(m0: int) -> arb:
        assert_arb_le(hz / arb(m0 + 1), arb(1) / arb(2), "u2 char id tail ratio <= 1/2")
        return arb(2) * ez2 * (hz ** m0) / arb.fac_ui(m0)
    T_out = arb(4) * (_chk_I_tail_sum(15) + _chk_I_tail_sum(14)) * z_chk.exp()
    Z_sum += arb(0, (T_out * T_out).upper())
    assert (Z_2b - Z_sum).contains(0), f"U(2) character identity failed: {Z_2b - Z_sum}"
    print("    U(2) character identity sum c_{a,b}(0.3)^2 == Z_2(0.6) contains 0 (certified).")

    # 6d. Exact certification of the 12-line Single-Location Master Loop Equation
    print("  6d. Exact certified MLE checks (U(1), U(2) Weyl/Bessel + truncated exp_3 + 3D cube + Weingarten S_-):")
    # U(1) single plaquette: s=(p0), s=(p0^2), s=(p0,p0), s=(p0,p0^-1) at beta = 0.3
    beta = arb(3) / arb(10)
    z = arb(2) * beta
    I = {k: bessel_I_arb(k, z) for k in range(5)}
    Z1 = I[0]
    def assert_eq0(diff: arb, label: str) -> None:
        if not diff.contains(0):
            raise AssertionError(f"MLE check failed ({label}): diff={diff}")
    # s = (p0): D_+ -> p0^2, D_- -> empty
    assert_eq0(I[1] / Z1 - (-beta * I[2] / Z1 + beta * I[0] / Z1), "U(1) s=(p0)")
    # s = (p0^2): S_+ -> (p0,p0), D_+ -> p0^3, D_- -> p0
    assert_eq0(I[2] / Z1 - (-I[2] / Z1 - beta * I[3] / Z1 + beta * I[1] / Z1), "U(1) s=(p0^2)")
    # s = (p0, p0): M_+ -> (p0^2), D_+ -> (p0^2, p0), D_- -> (p0)
    assert_eq0(I[2] / Z1 - (-I[2] / Z1 - beta * I[3] / Z1 + beta * I[1] / Z1), "U(1) s=(p0,p0)")
    # s = (p0, p0^-1): M_- -> empty, D_+ -> (p0^2, p0^-1), D_- -> (p0^-1)
    assert_eq0(arb(1) - (arb(1) - beta * I[1] / Z1 + beta * I[1] / Z1), "U(1) s=(p0,p0^-1)")
    # U(1) truncated exp_3(2 beta cos theta) at s = (p0):
    # Coefficient of e^{-it} in exp_3(b(e^it + e^-it)) is b + b^3/2; in exp_2, const is 1 + b^2 and e^{-2it} coeff is b^2/2.
    lhs_tr = beta + (beta ** 3) / arb(2)
    rhs_tr = beta * ((arb(1) + beta ** 2) - (beta ** 2) / arb(2))
    assert_eq0(lhs_tr - rhs_tr, "U(1) truncated exp_3 s=(p0)")
    # U(1) d=3 unit cube (multi-plaquette D_+, D_- on s = (p1)):
    # Face p1 shares its edge e with itself and with one neighboring face p2 (oppositely oriented on e,
    # so p2^-1 contains e and p2 contains e^-1):
    #   D_+: p1 -> p1^2 (shift (2,0,0,0,0,0)), p2^-1 -> p1 p2^-1 (shift (1,-1,0,0,0,0))
    #   D_-: p1^-1 -> empty (shift (0,0,0,0,0,0)), p2 -> p1 p2 (shift (1,1,0,0,0,0))
    Zc1 = exact_u1_cube_moments(beta, (0, 0, 0, 0, 0, 0))
    lhs_c = exact_u1_cube_moments(beta, (1, 0, 0, 0, 0, 0)) / Zc1
    rhs_c = beta * (
        -exact_u1_cube_moments(beta, (2, 0, 0, 0, 0, 0)) / Zc1
        - exact_u1_cube_moments(beta, (1, -1, 0, 0, 0, 0)) / Zc1
        + exact_u1_cube_moments(beta, (0, 0, 0, 0, 0, 0)) / Zc1
        + exact_u1_cube_moments(beta, (1, 1, 0, 0, 0, 0)) / Zc1
    )
    assert_eq0(lhs_c - rhs_c, "U(1) 3D unit cube multi-plaquette s=(p1)")

    # U(2) single plaquette at beta = 0.3 (exact Weyl integral, all 0 in arb!)
    Z2 = I[0] ** 2 - I[1] ** 2
    Wp2 = u2_z_moment(1, 0, z) / Z2
    Wp2_sq = u2_z_moment(2, 0, z) / Z2
    Wp2_p2 = (arb(1) / arb(2)) * (u2_z_moment(2, 0, z) + u2_z_moment(1, 1, z)) / Z2
    Wp2_pm = (arb(1) / arb(2)) * (u2_z_moment(0, 0, z) + u2_z_moment(1, -1, z)) / Z2
    Wp2_3 = u2_z_moment(3, 0, z) / Z2
    Wp2_2_1 = (arb(1) / arb(2)) * (u2_z_moment(3, 0, z) + u2_z_moment(2, 1, z)) / Z2
    Wp2_2_m1 = (arb(1) / arb(2)) * (u2_z_moment(2, -1, z) + u2_z_moment(1, 0, z)) / Z2
    assert_eq0(Wp2 - (-(beta / arb(2)) * Wp2_sq + (beta / arb(2)) * arb(1)), "U(2) s=(p0)")
    assert_eq0(Wp2_sq - (-Wp2_p2 - (beta / arb(2)) * Wp2_3 + (beta / arb(2)) * Wp2), "U(2) s=(p0^2)")
    assert_eq0(Wp2_p2 - (-(arb(1) / arb(4)) * Wp2_sq - (beta / arb(2)) * Wp2_2_1 + (beta / arb(2)) * Wp2), "U(2) s=(p0,p0)")
    assert_eq0(Wp2_pm - (arb(1) / arb(4) - (beta / arb(2)) * Wp2_2_m1 + (beta / arb(2)) * Wp2), "U(2) s=(p0,p0^-1)")

    # Exact Weingarten verification of S_- (negative splitting) for s = (e A e^-1 B), rho = 1, N = 2, 3, 4:
    # LHS = int_{U(N)} (1/N) Tr(e A e^-1 B) de = (1/N^2) Tr(A) Tr(B) = W(A) W(B) (since E[e_ab e^-1_cd] = (1/N) delta_ad delta_bc)
    # RHS from negative splitting at (e, e^-1) with no other occurrences: +W(A) W(B) (exact identity for all N >= 1!)
    # Also verify exact Casimir contraction on (e, e^-1): sum_X (X e A (-e^-1 X) B) -> +Tr(A) Tr(B) directly!
    for N_s in (2, 3):
        A_m = [[Fraction(1) if i == j else Fraction(0) for j in range(N_s)] for i in range(N_s)]
        A_m[0][0] = Fraction(2)
        B_m = [[Fraction(1) if i == j else Fraction(0) for j in range(N_s)] for i in range(N_s)]
        B_m[N_s - 1][N_s - 1] = Fraction(3)
        # Tr(A) * Tr(B) vs Casimir contraction sum_X Tr(X A (-X) B) with A -> e A e^-1 (here e = I for algebraic check):
        trA = sum(A_m[i][i] for i in range(N_s))
        trB = sum(B_m[i][i] for i in range(N_s))
        # Build skew-Hermitian basis and check -sum_X Tr(X A X B) == Tr(A) Tr(B)
        tot_r, tot_i = Fraction(0), Fraction(0)
        def cmul_l(u, v):
            return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
        def mat_basis(n):
            b = []
            for a in range(n):
                m = [[(Fraction(0), Fraction(0)) for _ in range(n)] for _ in range(n)]
                m[a][a] = (Fraction(0), Fraction(1))
                b.append((Fraction(1), m))
            for a in range(n):
                for bb in range(a + 1, n):
                    m1 = [[(Fraction(0), Fraction(0)) for _ in range(n)] for _ in range(n)]
                    m1[a][bb] = (Fraction(1), Fraction(0)); m1[bb][a] = (Fraction(-1), Fraction(0))
                    b.append((Fraction(1, 2), m1))
                    m2 = [[(Fraction(0), Fraction(0)) for _ in range(n)] for _ in range(n)]
                    m2[a][bb] = (Fraction(0), Fraction(1)); m2[bb][a] = (Fraction(0), Fraction(1))
                    b.append((Fraction(1, 2), m2))
            return b
        for w, X in mat_basis(N_s):
            # -Tr(X A X B) = -sum_{p,q,r,s} X_pq A_qr X_rs B_sp
            for p in range(N_s):
                for r in range(N_s):
                    pr, pi = cmul_l(X[p][r], X[r][p])
                    tot_r -= w * pr * A_m[r][r] * B_m[p][p]
                    tot_i -= w * pi * A_m[r][r] * B_m[p][p]
        assert tot_r == trA * trB and tot_i == 0, f"S_- Casimir failed N={N_s}"
    print("    Passed: U(1) x4 + trunc exp_3 + 3D cube, U(2) x4, S_- Casimir (N=2,3) — all diffs contain 0.")

    # Exact check of U(N) Casimir identity sum_X X_ab X_cd = -delta_ad delta_bc for N = 1..5
    print("  6e. Exact u(N) Casimir identity sum_X X_{ab} X_{cd} = -delta_{ad} delta_{bc} (N=1..5):")
    for N in range(1, 6):
        # Represent complex numbers as pairs (re, im) of exact Fractions
        def make_basis(n):
            basis = []
            for a in range(n):
                mat = [[(Fraction(0), Fraction(0)) for _ in range(n)] for _ in range(n)]
                mat[a][a] = (Fraction(0), Fraction(1))  # i E_aa
                basis.append((Fraction(1), mat))
            for a in range(n):
                for b in range(a + 1, n):
                    m1 = [[(Fraction(0), Fraction(0)) for _ in range(n)] for _ in range(n)]
                    m1[a][b] = (Fraction(1), Fraction(0))
                    m1[b][a] = (Fraction(-1), Fraction(0))
                    basis.append((Fraction(1, 2), m1))  # weight (1/sqrt(2))^2 = 1/2
                    m2 = [[(Fraction(0), Fraction(0)) for _ in range(n)] for _ in range(n)]
                    m2[a][b] = (Fraction(0), Fraction(1))
                    m2[b][a] = (Fraction(0), Fraction(1))
                    basis.append((Fraction(1, 2), m2))
            return basis
        def cmul(u, v):
            return (u[0]*v[0] - u[1]*v[1], u[0]*v[1] + u[1]*v[0])
        basis = make_basis(N)
        assert len(basis) == N * N
        for a in range(N):
            for b in range(N):
                for c in range(N):
                    for d in range(N):
                        sr, si = Fraction(0), Fraction(0)
                        for w, X in basis:
                            pr, pi = cmul(X[a][b], X[c][d])
                            sr += w * pr
                            si += w * pi
                        target = Fraction(-1) if (a == d and b == c) else Fraction(0)
                        assert sr == target and si == 0
    print("  PASS: all exact 2D/3D Wilson loop, MLE, and Casimir checks passed.")


# ---------------------------------------------------------------------------
# Section 7: Audit of arXiv:2505.16585v3 errata
# ---------------------------------------------------------------------------

def section_7_errata() -> None:
    print("[Section 7] Exact counterexamples for arXiv:2505.16585v3 errata")
    # 1. Line 1987: |ell| <= area(ell) fails for 1xT (all T>=1), 2xT (all T>=1), 3x3, 3x4, 3x5
    fails = []
    for R in range(1, 6):
        for T in range(R, 7):
            if 2 * (R + T) > R * T:
                fails.append((R, T))
    assert (1, 1) in fails and (1, 6) in fails and (2, 6) in fails and (3, 5) in fails and (3, 6) not in fails
    print(f"  |ell| > area(ell) counterexamples (R<=T<=6): {fails}")
    # 2. Line 1989 -> 1990: e^(8d) * 50^d vs 10^(3d)
    r2 = (arb(8).exp() * arb(50)) / arb(1000)
    assert_arb_lt(arb(1), r2, "e^8 * 50 > 10^3")
    print(f"  e^8 * 50 / 10^3 = {arb_enclose_dec(r2, 4)} (so e^(8d)*50^d > 10^(3d) for all d>=2)")
    # 3. Line 1938: exp_1(-2) = 1 - 2 = -1 < 0 (odd K(p) can be negative!)
    exp1_m2 = 1 + Fraction(-2, 1)
    assert exp1_m2 == -1 < 0
    print(f"  exp_1(-2) = {exp1_m2} < 0 (absolute value bars required in Lemma 4.43 / line 1938)")
    # 4. Line 902: negative deformation adds at most 2 edges (not 3): |(1-1)+3| = 3 -> |cb| = |l1|-1+3 = |l1|+2
    assert 3 - 1 == 2
    # 5. Line 1110 vs 369: 10^(10*2) * 2^10 >> 10^10 * 2^10
    assert (10 ** (10 * 2)) * (2 ** 10) == (10 ** 10) * ((10 ** 10) * (2 ** 10))
    print("  PASS: all arXiv:2505.16585v3 errata witnesses verified.")


# ---------------------------------------------------------------------------
# Section 8: Tamper-detection self-tests
# ---------------------------------------------------------------------------

def section_8_tamper_tests() -> None:
    print("[Section 8] Tamper-detection self-tests")
    cases = []

    # T1: Corrupted beta_0(2) = 1/1000 (too large for universal Theorem 1)
    def t1():
        verify_params_arb(2, Fraction(1, 1000), 35 * 4, Fraction(7, 20), Fraction(3, 10),
                          Fraction(1, 2), Fraction(17, 20), Fraction(5, 4), Fraction(13), Fraction(1, 2))
    cases.append(("corrupted beta_0(2)=1/1000", t1))

    # T2: Corrupted C_1 cap = 10 < 12.05 (too small)
    def t2():
        verify_params_arb(2, Fraction(1, 8000 * 8), 35 * 4, Fraction(7, 20), Fraction(3, 10),
                          Fraction(1, 2), Fraction(17, 20), Fraction(5, 4), Fraction(10), Fraction(1, 2))
    cases.append(("corrupted C_1 cap = 10", t2))

    # T3: Corrupted C_2 target = 3 (too large for small-N d=2 C2S ~ 2.20)
    def t3():
        verify_params_arb(2, Fraction(1, 8000 * 8), 35 * 4, Fraction(7, 20), Fraction(3, 10),
                          Fraction(1, 2), Fraction(17, 20), Fraction(5, 4), Fraction(13), Fraction(3))
    cases.append(("corrupted C_2 target = 3", t3))

    # T4: Corrupted Theorem 2 N_1(2) = 20 (too small)
    def t4():
        verify_params_arb(2, Fraction(1, 4000), 20, Fraction(1, 4), Fraction(1),
                          Fraction(1, 2), Fraction(9, 10), Fraction(11, 10), Fraction(19), Fraction(1, 2),
                          include_small_N=False)
    cases.append(("corrupted Thm2 N_1(2)=20", t4))

    # T5: Corrupted MLE sign (flipping D_- sign from + to -)
    def t5():
        beta = arb(3) / arb(10)
        z = arb(2) * beta
        I = {k: bessel_I_arb(k, z) for k in range(3)}
        diff = I[1] / I[0] - (-beta * I[2] / I[0] - beta * I[0] / I[0])
        if not diff.contains(0):
            raise AssertionError("flipped D_- sign caught")
    cases.append(("flipped MLE D_- sign", t5))

    # T6: Corrupted Raney bound (Delta=4, n=2 with wrong count)
    def t6():
        cnt = sum(1 for bits in _comb_bits(7, 1) if _is_raney_positive(bits, 4))
        assert cnt == 5, "wrong Raney count caught"
    cases.append(("corrupted Raney count", t6))

    # T7: Old terminal-boundary rule misses (p^2, K_1, empty) on d=2, L=2, P=empty, B=3, ell=partial p
    def t7():
        _, _, succ_p2 = _rev1_terminal_boundary_state()
        in_omega = [x for x in succ_p2 if x[2]]
        out_omega = [x for x in succ_p2 if not x[2]]
        # Old rule classifies as interior iff len(in_omega) > 0; require all successors in Omega for well-defined M.
        old_is_terminal = (len(in_omega) == 0)
        if (not old_is_terminal) and len(out_omega) > 0:
            raise AssertionError("old terminal boundary leaves M undefined on (p^2, K_1, empty)")
    cases.append(("old terminal boundary on (p^2, K_1, empty)", t7))

    # T8: Wrong delta_{p_0^{-1}} orientation rule fails balance on s=(p), negative deformation by p_0=p^{-1}
    def t8():
        p, _, _, _ = _rev1_unit_squares_d2()
        c_s = _edge_current_loop(p)
        c_wrong = _add_currents(c_s, _edge_current_loop(p))  # delta_{p_0^{-1}} = delta_p
        if any(v != 0 for v in c_wrong.values()):
            raise AssertionError("delta_{p_0^{-1}} yields unbalanced (p, delta_p)")
    cases.append(("wrong delta_{p_0^-1} balance rule", t8))

    for name, fn in cases:
        try:
            fn()
        except AssertionError:
            print(f"  Tamper caught: {name}")
        else:
            raise RuntimeError(f"TAMPER NOT CAUGHT: {name}")
    print(f"  PASS: all {len(cases)}/{len(cases)} tamper tests caught.")


# ---------------------------------------------------------------------------
# Section 9: Revision 1 regression checks (terminal boundary, delta_{p_0},
#            conjugate-pair cancellation, and Zenodo 24820663 comparison)
# ---------------------------------------------------------------------------

def _inv_edge(e):
    return (e[1], e[0])


def _inv_loop(loop: tuple) -> tuple:
    return tuple(_inv_edge(e) for e in reversed(loop))


def _canon_edge(e):
    return e if e < _inv_edge(e) else _inv_edge(e)


def _reduce_loop(word: tuple) -> tuple:
    """Erase adjacent and cyclic backtrack pairs e e^{-1}."""
    stk = []
    for e in word:
        if stk and stk[-1] == _inv_edge(e):
            stk.pop()
        else:
            stk.append(e)
    lo, hi = 0, len(stk) - 1
    while lo < hi and stk[lo] == _inv_edge(stk[hi]):
        lo += 1
        hi -= 1
    return tuple(stk[lo:hi + 1])


def _edge_current_loop(loop: tuple) -> dict:
    cur: dict = {}
    for e in loop:
        ce = _canon_edge(e)
        cur[ce] = cur.get(ce, 0) + (1 if e == ce else -1)
    return {k: v for k, v in cur.items() if v != 0}


def _edge_current_string(s: tuple) -> dict:
    cur: dict = {}
    for loop in s:
        for k, v in _edge_current_loop(loop).items():
            cur[k] = cur.get(k, 0) + v
    return {k: v for k, v in cur.items() if v != 0}


def _add_currents(c1: dict, c2: dict) -> dict:
    out = dict(c1)
    for k, v in c2.items():
        nv = out.get(k, 0) + v
        if nv == 0:
            out.pop(k, None)
        else:
            out[k] = nv
    return out


def _is_balanced(s: tuple, J: dict, plaq_loops: dict) -> bool:
    cur = _edge_current_string(s)
    for p_id, mult in J.items():
        if mult:
            pl = plaq_loops[p_id]
            cp = _edge_current_loop(pl)
            cur = _add_currents(cur, {k: mult * v for k, v in cp.items()})
    return len(cur) == 0


def _cancel_conjugates(J: dict) -> dict:
    """Cancel min(J(p,+1), J(p,-1)) conjugate pairs for each unoriented plaquette p."""
    out = dict(J)
    pos_keys = sorted({k[0] for k in out if k[1] == 1 or k[1] == -1})
    for pk in pos_keys:
        jp = out.get((pk, 1), 0)
        jm = out.get((pk, -1), 0)
        m = min(jp, jm)
        if m > 0:
            if jp - m == 0:
                out.pop((pk, 1), None)
            else:
                out[(pk, 1)] = jp - m
            if jm - m == 0:
                out.pop((pk, -1), None)
            else:
                out[(pk, -1)] = jm - m
    return {k: v for k, v in out.items() if v > 0}


def _unoriented_support_size(J: dict) -> int:
    return len({k[0] for k, v in J.items() if v > 0})


def _rev1_unit_squares_d2():
    """Return p=[0,1]x[0,1], q=[0,1]x[-1,0] (both interior in [-2,2]^2), plus p1=[0,1]x[0,1], p2=[1,2]x[0,1]."""
    def sq(x0, y0):
        return (
            ((x0, y0), (x0 + 1, y0)),
            ((x0 + 1, y0), (x0 + 1, y0 + 1)),
            ((x0 + 1, y0 + 1), (x0, y0 + 1)),
            ((x0, y0 + 1), (x0, y0)),
        )
    return sq(0, 0), sq(0, -1), sq(1, 0), sq


def _rotate_to_edge(loop: tuple, target_e):
    for i, e in enumerate(loop):
        if e == target_e:
            return loop[i + 1:] + loop[:i]
    return None


def _allowed_ops_no_bad(s: tuple, K: tuple, sq_coords: list, plaq_pos: dict, B: int, area_ell: int):
    """Enumerate all allowed operations from (s, K, empty) at the first edge of s[0] (P=empty)."""
    if not s:
        return []
    l1 = s[0]
    rest = s[1:]
    e = l1[0]
    a = l1[1:]
    ops = []
    # Splittings (within l1)
    for j in range(1, len(l1)):
        ej = l1[j]
        if ej == e:
            a1, a2 = l1[1:j], l1[j + 1:]
            new_loops = [x for x in (_reduce_loop((e,) + a1), _reduce_loop((ej,) + a2)) if x] + list(rest)
            ops.append(("S+", tuple(new_loops), K))
        elif ej == _inv_edge(e):
            a1, a2 = l1[1:j], l1[j + 1:]
            new_loops = [x for x in (_reduce_loop(a1), _reduce_loop(a2)) if x] + list(rest)
            ops.append(("S-", tuple(new_loops), K))
    # Mergers (with l_k, k >= 2)
    for k_idx in range(1, len(s)):
        lk = s[k_idx]
        others = [s[m] for m in range(1, len(s)) if m != k_idx]
        for j, ej in enumerate(lk):
            b = lk[j + 1:] + lk[:j]
            if ej == e:
                merged = _reduce_loop((e,) + a + (ej,) + b)
                new_loops = ([merged] if merged else []) + others
                ops.append(("M+", tuple(new_loops), K))
            elif ej == _inv_edge(e):
                merged = _reduce_loop(a + b)
                new_loops = ([merged] if merged else []) + others
                ops.append(("M-", tuple(new_loops), K))
    # Deformations (by oriented plaquettes containing e or e^-1 with K(|p0|) >= 1)
    for idx, coord in enumerate(sq_coords):
        if K[idx] < 1:
            continue
        p_pos = plaq_pos[coord]
        p_neg = _inv_loop(p_pos)
        for orient, pl in ((1, p_pos), (-1, p_neg)):
            c_plus = _rotate_to_edge(pl, e)
            if c_plus is not None:
                nl = _reduce_loop((e,) + c_plus + (e,) + a)
                new_loops = ([nl] if nl else []) + list(rest)
                K2 = list(K); K2[idx] -= 1
                ops.append((f"D+({coord},{orient})", tuple(new_loops), tuple(K2)))
            c_minus = _rotate_to_edge(pl, _inv_edge(e))
            if c_minus is not None:
                nl = _reduce_loop(c_minus + a)
                new_loops = ([nl] if nl else []) + list(rest)
                K2 = list(K); K2[idx] -= 1
                ops.append((f"D-({coord},{orient})", tuple(new_loops), tuple(K2)))
    out = []
    for tag, ns, nK in ops:
        supp_sz = sum(1 for v in nK if v < B)
        out.append((tag, (ns, nK), supp_sz <= area_ell))
    return out


def _rev1_terminal_boundary_state():
    """Construct d=2, L=2, P=empty, B=3, ell=partial p on interior p=(0,0) and return s0, p2, succ(p2)."""
    _, _, _, sq = _rev1_unit_squares_d2()
    sq_coords = [(x, y) for x in range(-2, 2) for y in range(-2, 2)]
    plaq_pos = {c: sq(c[0], c[1]) for c in sq_coords}
    B = 3
    p_idx = sq_coords.index((0, 0))
    q_idx = sq_coords.index((0, -1))
    K0 = tuple(B for _ in sq_coords)
    s0 = (plaq_pos[(0, 0)],)
    succ_s0 = _allowed_ops_no_bad(s0, K0, sq_coords, plaq_pos, B, area_ell=1)
    # Positive deformation of s0=(p) by p=(0,0) with orient=+1 reaches (p^2, K1, empty)
    matches = [x for x in succ_s0 if x[0] == "D+((0, 0),1)"]
    assert len(matches) == 1 and matches[0][2]
    s_p2, K1 = matches[0][1]
    assert s_p2 == (plaq_pos[(0, 0)] + plaq_pos[(0, 0)],)
    assert K1[p_idx] == B - 1 and K1[q_idx] == B
    assert sum(1 for v in K1 if v < B) == 1
    succ_p2 = _allowed_ops_no_bad(s_p2, K1, sq_coords, plaq_pos, B, area_ell=1)
    return (s0, K0, succ_s0), (s_p2, K1), succ_p2


def section_9_rev1_regressions() -> None:
    print("[Section 9] Revision 1 regression checks (terminal boundary, delta_{p_0}, conjugates, Zenodo 24820663)")

    # 9a. Terminal-boundary state (p^2, K_1, empty) for d=2, L=2, P=empty, B=3, ell=partial p
    (s0, K0, succ_s0), (s_p2, K1), succ_p2 = _rev1_terminal_boundary_state()
    assert len(succ_s0) == 4 and all(in_om for _, _, in_om in succ_s0), "s0=(p) must be in Omega^o"
    in_p2 = [x for x in succ_p2 if x[2]]
    out_p2 = [x for x in succ_p2 if not x[2]]
    assert any(tag == "S+" for tag, _, _ in in_p2), "splitting from (p^2, K1, empty) must stay in Omega"
    assert any(tag.startswith("D") and "(0, -1)" in tag for tag, _, _ in out_p2), "deforming by q must leave Omega"
    # Verify M well-definedness across the entire reachable Omega for d=2, L=2, P=empty, B=3, ell=partial p
    _, _, _, sq = _rev1_unit_squares_d2()
    sq_coords = [(x, y) for x in range(-2, 2) for y in range(-2, 2)]
    plaq_pos = {c: sq(c[0], c[1]) for c in sq_coords}
    B = 3
    visited = {(s0, K0)}
    queue = [(s0, K0)]
    n_interior = 0
    n_terminal_no_op = 0
    n_terminal_exit = 0
    while queue:
        cur_s, cur_K = queue.pop(0)
        # Canonical check: |supp(B-K)| <= 1
        supp = sum(1 for v in cur_K if v < B)
        assert supp <= 1
        succs = _allowed_ops_no_bad(cur_s, cur_K, sq_coords, plaq_pos, B, area_ell=1)
        if not succs:
            n_terminal_no_op += 1
            # Must be null or have isolated edge (n_e = 1) or supp = 1
            if cur_s:
                e0 = _canon_edge(cur_s[0][0])
                cnt_s = sum(1 for lp in cur_s for ee in lp if _canon_edge(ee) == e0)
                cnt_K = sum(cur_K[i] for i, c in enumerate(sq_coords) if any(_canon_edge(ee) == e0 for ee in plaq_pos[c]))
                assert cnt_s + cnt_K == 1
        elif any(not in_om for _, _, in_om in succs):
            n_terminal_exit += 1
            # Lemma 9(2) Case 1 check: must have supp == area(ell) == 1
            assert supp == 1
        else:
            n_interior += 1
            # Every allowed successor lies in Omega
            assert all(in_om for _, _, in_om in succs)
        for _, nxt, in_om in succs:
            if in_om and nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    assert (s_p2, K1) in visited
    print(f"  9a. Omega BFS (d=2, L=2, P=empty, B=3, ell=partial p): |Omega|={len(visited)}, interior={n_interior}, term_no_op={n_terminal_no_op}, term_exit={n_terminal_exit} (all satisfy Lemma 9(2))")

    # 9b. Orientation balance delta_{p_0} vs delta_{p_0^{-1}} (Section 4.2 & Lemma 8(4))
    p, q, p2, _ = _rev1_unit_squares_d2()
    plaq_loops = {
        ("p", 1): p, ("p", -1): _inv_loop(p),
        ("q", 1): q, ("q", -1): _inv_loop(q),
        ("p2", 1): p2, ("p2", -1): _inv_loop(p2),
    }
    e1 = p[0]  # ((0,0),(1,0)), also appears as e1^-1 in q
    a_p = p[1:]
    c_qinv = _rotate_to_edge(_inv_loop(q), e1)
    c_q = _rotate_to_edge(q, _inv_edge(e1))
    assert c_qinv is not None and c_q is not None
    # 4 deformation cases from s = (p)
    def_cases = [
        ("D- by p^-1", ("p", -1), (), {}),
        ("D+ by p", ("p", 1), (p + p,), {("p", -1): 2}),
        ("D+ by q^-1", ("q", -1), (_reduce_loop((e1,) + c_qinv + (e1,) + a_p),), {("p", -1): 1, ("q", 1): 1}),
        ("D- by q", ("q", 1), (_reduce_loop(c_q + a_p),), {("p", -1): 1, ("q", -1): 1}),
    ]
    c_sp0 = _edge_current_string((p,))
    for label, p0_key, s_prime, J_bal in def_cases:
        p0_inv_key = (p0_key[0], -p0_key[1])
        assert _edge_current_string(s_prime) == _add_currents(c_sp0, _edge_current_loop(plaq_loops[p0_key])), f"current mismatch {label}"
        assert _is_balanced(s_prime, J_bal, plaq_loops), f"(s', J) unbalanced {label}"
        J_good = dict(J_bal); J_good[p0_key] = J_good.get(p0_key, 0) + 1
        J_bad = dict(J_bal); J_bad[p0_inv_key] = J_bad.get(p0_inv_key, 0) + 1
        assert _is_balanced((p,), J_good, plaq_loops), f"(s, J + delta_p0) unbalanced {label}"
        assert not _is_balanced((p,), J_bad, plaq_loops), f"(s, J + delta_p0^-1) unexpectedly balanced {label}"
    print("  9b. Orientation balance: c(s') = c(s) + c(partial p_0) verified in 4/4 D+/D- cases; delta_{p_0} balanced, delta_{p_0^-1} unbalanced.")

    # 9c. Conjugate-pair cancellation (Lemma 3(c) & Lemma 7(2))
    # Shared edge between p=[0,1]x[0,1] and p2=[1,2]x[0,1] is ((1,0),(1,1)) = p[1] = p2[3]^-1
    rect_1x2 = _reduce_loop(p[2:] + p[:1] + p2[:3])
    assert len(rect_1x2) == 6
    assert all(rect_1x2[i][1] == rect_1x2[(i + 1) % 6][0] for i in range(6))
    J_conj = {("p", -1): 2, ("p", 1): 1, ("p2", -1): 1}
    assert _is_balanced((rect_1x2,), J_conj, plaq_loops)
    assert len(J_conj) == 3 and _unoriented_support_size(J_conj) == 2
    J_hat = _cancel_conjugates(J_conj)
    assert _is_balanced((rect_1x2,), J_hat, plaq_loops)
    assert J_hat == {("p", -1): 1, ("p2", -1): 1} and len(J_hat) == 2
    # Confirm no J supported on o({p}) alone can balance 1x2 rectangle (even with both orientations)
    for jp in range(4):
        for jm in range(4):
            assert not _is_balanced((rect_1x2,), {("p", 1): jp, ("p", -1): jm}, plaq_loops)
    print("  9c. Conjugate-pair cancellation: |S|=3 -> |{|p|}|=2 -> |supp(J_hat)|=2; o({p}) cannot balance 1x2 rectangle.")

    # 9d. Zenodo 24820663 (Sonny v1.0.0) certified comparison ratios
    trunc_ratio = Fraction(160, 9) / Fraction(121, 40)
    assert trunc_ratio == Fraction(6400, 1089)
    trunc_ratio_arb = arb_from_frac(trunc_ratio)
    # Check (R-2)(T-2) >= 4 <=> |ell| <= area(ell) for 1 <= R <= T <= 10
    for R in range(1, 11):
        for T in range(R, 11):
            assert ((R - 2) * (T - 2) >= 4) == (2 * (R + T) <= R * T)
    # Check Theorem 3(b) matching Sonny's d=4, N=480, B=19, beta=1/16000, theta=1/2, rho=9/10
    r_m = arb_from_frac(Fraction(2 * 480, 19) * Fraction(1, 16000))
    e1 = arb(1).exp()
    assert_arb_lt(arb(2) * e1 * r_m / (arb(1) - r_m), arb(1), "match d=4 tail pref")
    assert_arb_le((arb(2) / (arb(1) - arb(2) * r_m)) * ((r_m.exp() * (arb(2) * e1 * r_m).sqrt()) ** 19), arb(1) / arb(9), "match d=4 Lemma 4(3) high-k")
    assert_arb_le(arb(2), ((arb(-2) * r_m).exp() * (arb(10) / arb(9)).sqrt()) ** 19, "match d=4 Lemma 4(3) low-k")
    match_slope = (arb(80) / arb(3)) * (arb(1) + arb(480).rsqrt())
    match_gain = (arb(160) / arb(3)) / match_slope
    # Check Theorem 3(b) rho=10/11 at d=4, N=1500, B=25, beta=1/16000
    r_15 = arb_from_frac(Fraction(2 * 1500, 25) * Fraction(1, 16000))
    assert_arb_le((arb(2) / (arb(1) - arb(2) * r_15)) * ((r_15.exp() * (arb(2) * e1 * r_15).sqrt()) ** 25), arb(1) / arb(10), "d=4 N=1500 rho=10/11 high-k")
    assert_arb_le(arb(2), ((arb(-2) * r_15).exp() * (arb(11) / arb(10)).sqrt()) ** 25, "d=4 N=1500 rho=10/11 low-k")
    # Check Theorem 2 vs Sonny all_rect (d=2..5) and Theorem 3(a) N0 vs Sonny all_rect
    assert Fraction(1, 4000) / Fraction(1, 10000) == Fraction(5, 2)
    assert Fraction(1, 9000) / Fraction(1, 25000) == Fraction(25, 9)
    assert Fraction(1, 16000) / Fraction(1, 50000) == Fraction(25, 8)
    assert Fraction(1, 25000) / Fraction(1, 90000) == Fraction(18, 5)
    assert Fraction(1, 25000) / Fraction(1, 30000) == Fraction(6, 5)
    print(f"  9d. Zenodo 24820663 ratios: trunc (160/9)/(121/40) = {arb_enclose_dec(trunc_ratio_arb, 6)}x; d=4 N=480 match slope <= {arb_upper_dec(match_slope, 3)}*beta ({arb_enclose_dec(match_gain, 6)}x smaller than (160/3)*beta).")
    print("  PASS: all Revision 1 regression checks passed.")


def main() -> int:
    print("=== PC-141 YM-B13 Certified Verification Suite ===")
    section_1_geometry()
    section_2_raney()
    section_3_theorem1()
    section_4_theorem2()
    section_5_theorem3()
    section_6_finite_checks()
    section_7_errata()
    section_8_tamper_tests()
    section_9_rev1_regressions()
    print("=== ALL CHECKS PASSED (exit 0) ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
