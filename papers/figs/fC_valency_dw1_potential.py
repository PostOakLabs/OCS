"""Valency D W1 (2026-12-18): fast-star bound on an extended Plummer component,
evaluated on the potential rather than on the enclosed mass.

The 8,200 Msun velocity-only bound of Haberle et al. (2024) is an escape-speed
bound.  Their model (Methods, reproduced by paper/h/data/haberle_bound_recompute.py
to 1.4 per cent) is

    v_esc,total^2 = v_dark(r)^2 + v_cl^2,  v_cl = 62 km/s constant,

with v_dark^2 = 2GM/r for a point mass.  Binding star i requires
v_i^2 - v_cl^2 <= v_dark(r_i)^2 with r_i >= R_i, the projected separation from
the (unknown) centre.  For a Plummer component of total mass M and scale a,
v_dark^2 = 2GM/sqrt(r^2 + a^2), which is largest at r = R_i, so the model is
allowed iff there is a centre x_c with

    M >= S(a) = min_{x_c} max_i k_i sqrt(R_i(x_c)^2 + a^2),
    k_i = (v_i^2 - v_cl^2) / (2G).

At a = 0 this is the point-mass minimax (the published bound).  The campaign
paper (v3.38) compared the Plummer ENCLOSED mass at 0.03 and 0.08 pc with
8,200 Msun; the escape speed depends on the potential, so the comparison is
redone here as S(a)/M (shortfall factor; > 1 means excluded) and the least
concentrated Plummer of total 2.5e5 Msun the stars allow is re-solved from
S(a_max) = M.

Two normalisations are reported: "native" uses Haberle's model verbatim
(d = 5.43 kpc, v_cl = 62 km/s), whose point-mass minimax is 8,085 Msun; and
"calibrated" scales every k_i by 8200/8085 so that a = 0 returns the published
8,200 Msun exactly.  The paper quotes the calibrated set (it anchors on 8,200).
The v_cl = 61.1 and 64.8 km/s robustness range is carried as a bracket.

Inputs (read-only): paper/h/data/fast_stars.json (Haberle+24 Extended Data
Tables).  Output: paper/figs/fC_valency_dw1_potential.json.
"""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, os.pardir, "h", "data", "fast_stars.json")

G = 4.302e-3                         # (km/s)^2 pc / Msun, as in the recompute
DIST_KPC = 5.43                      # Haberle+24 adopted distance
ARCSEC_PC = DIST_KPC * 1000.0 / 206265.0
VCL = 62.0
VCL_RANGE = (61.1, 64.8)
ROBUST = ["A", "C", "D", "E", "F"]
M_PUBLISHED = 8200.0

M_EXT = 2.5e5                        # D2 extended truth
A_EXT = 2.0                          # pc, D2 forecast scale
M_MATCHED = 33402.99643976004        # fC_calc7b_d2forecast_v3.json mass-matched truth
A_OLD_FASTSTAR = 0.08878820364595656  # v3 enclosed-mass solve

# centre grid: 6" x 6" box about star A, 5 mas step (as the recompute)
N_GRID, SPAN = 1201, 6.0


def load_stars():
    with open(DATA, encoding="utf-8") as f:
        d = json.load(f)
    return {s["id"]: s for s in d["fast_stars"]}


def offsets_pc(stars, ids):
    ref = stars[ids[0]]
    cosd = math.cos(math.radians(-47.4796))
    out = []
    for i in ids:
        s = stars[i]
        dx = (s["ra_deg"]["value"] - ref["ra_deg"]["value"]) * cosd * 3600.0
        dy = (s["dec_deg"]["value"] - ref["dec_deg"]["value"]) * 3600.0
        out.append((dx * ARCSEC_PC, dy * ARCSEC_PC))
    return np.array(out)


def k_vec(stars, ids, vcl):
    return np.array([max(stars[i]["v2d_kms"]["value"] ** 2 - vcl ** 2, 0.0) / (2 * G)
                     for i in ids])


g1 = np.linspace(-SPAN / 2, SPAN / 2, N_GRID) * ARCSEC_PC
XC, YC = np.meshgrid(g1, g1, indexing="ij")


def S_of_a(a_pc, k, pos):
    """min over centre of max over stars of k_i sqrt(R_i^2 + a^2); Msun."""
    best = None
    worst = np.zeros_like(XC)
    for ki, (x, y) in zip(k, pos):
        R2 = (XC - x) ** 2 + (YC - y) ** 2
        worst = np.maximum(worst, ki * np.sqrt(R2 + a_pc * a_pc))
    idx = np.unravel_index(np.argmin(worst), worst.shape)
    return float(worst[idx]), (float(XC[idx]), float(YC[idx]))


def solve_amax(M, k, pos, lo=1e-4, hi=10.0):
    """largest a with S(a) <= M (S increases monotonically with a)."""
    if S_of_a(lo, k, pos)[0] > M:
        return float("nan")
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if S_of_a(mid, k, pos)[0] <= M:
            lo = mid
        else:
            hi = mid
    return lo


def m_enc(M, r, a):
    return M * r ** 3 / (r * r + a * a) ** 1.5


def m_pot_equiv(M, r, a):
    """point mass with the same potential at r: M r / sqrt(r^2 + a^2)."""
    return M * r / math.sqrt(r * r + a * a)


def main():
    stars = load_stars()
    pos = offsets_pc(stars, ROBUST)
    out = {"_meta": {"script": "paper/figs/fC_valency_dw1_potential.py",
                     "item": "Valency D W1 (VALENCY-RECHECK_2026-12-18.md)",
                     "model": "Haberle+24 escape-speed model with the point-mass "
                              "term replaced by a Plummer potential; minimax over "
                              "the centre on a 5 mas grid",
                     "distance_kpc": DIST_KPC, "v_cl_kms": VCL,
                     "robust_stars": ROBUST, "G": G}}
    sets = {}
    for vcl in (VCL,) + VCL_RANGE:
        k = k_vec(stars, ROBUST, vcl)
        s0, c0 = S_of_a(0.0, k, pos)
        sets[vcl] = (k, s0)
    k_nat, s0_nat = sets[VCL]
    cal = M_PUBLISHED / s0_nat
    variants = {"native": k_nat, "calibrated_8200": k_nat * cal}

    for name, k in variants.items():
        s0, c0 = S_of_a(0.0, k, pos)
        rec = {"point_mass_minimax_Msun": s0,
               "minimax_centre_offset_from_A_arcsec": [c0[0] / ARCSEC_PC,
                                                        c0[1] / ARCSEC_PC]}
        for label, M, a in (("extended_2.5e5_a2", M_EXT, A_EXT),
                            ("massmatched_3.34e4_a2", M_MATCHED, A_EXT),
                            ("v3_faststar_min_2.5e5_a0.0888", M_EXT, A_OLD_FASTSTAR)):
            S, c = S_of_a(a, k, pos)
            rec[label] = {"S_required_Msun": S, "shortfall_factor": S / M,
                          "excluded": bool(S > M)}
        rec["a_max_pc_at_2.5e5"] = solve_amax(M_EXT, k, pos)
        rec["a_max_pc_at_3.34e4"] = solve_amax(M_MATCHED, k, pos)
        out[name] = rec

    # v_cl robustness bracket, calibrated by the same factor
    brk = {}
    for vcl in VCL_RANGE:
        k = sets[vcl][0] * cal
        brk[str(vcl)] = {"point_mass_minimax_Msun": S_of_a(0.0, k, pos)[0],
                         "shortfall_2.5e5_a2": S_of_a(A_EXT, k, pos)[0] / M_EXT,
                         "a_max_pc_at_2.5e5": solve_amax(M_EXT, k, pos)}
    out["v_cl_bracket_calibrated"] = brk
    out["calibration_factor"] = cal

    # per-star single-star view at the AvdM10-relative projected radius, for
    # comparison with the v3.38 enclosed-mass figures (no minimax)
    per_star = {}
    for i in ROBUST:
        s = stars[i]
        R = s["r_proj_arcsec"]["value"] * ARCSEC_PC
        kreq = cal * max(s["v2d_kms"]["value"] ** 2 - VCL ** 2, 0.0) / (2 * G)
        per_star[i] = {"R_pc": R, "point_mass_req_Msun": kreq * R,
                       "Plummer_2.5e5_a2_pot_equiv_Msun": m_pot_equiv(M_EXT, R, A_EXT),
                       "shortfall_2.5e5_a2": kreq * math.sqrt(R * R + A_EXT ** 2) / M_EXT}
    out["per_star_calibrated_at_AvdM10_radius"] = per_star
    out["v3.38_enclosed_mass_comparison"] = {
        "radii_pc": [0.03, 0.08],
        "enclosed_2.5e5_a2_Msun": [m_enc(M_EXT, r, A_EXT) for r in (0.03, 0.08)],
        "pot_equiv_2.5e5_a2_Msun": [m_pot_equiv(M_EXT, r, A_EXT) for r in (0.03, 0.08)],
        "enclosed_shortfall_8200": [M_PUBLISHED / m_enc(M_EXT, r, A_EXT) for r in (0.03, 0.08)],
        "pot_shortfall_8200": [M_PUBLISHED / m_pot_equiv(M_EXT, r, A_EXT) for r in (0.03, 0.08)],
        "note": "the v3.38 text printed 9,700 (0.03 pc) / 73,000 and 500-4,000 "
                "(0.08 pc) from enclosed mass; the potential comparison is the "
                "S_required / M rows above"}
    a_new = out["calibrated_8200"]["a_max_pc_at_2.5e5"]
    out["new_faststar_min_truth"] = {
        "M": M_EXT, "a_pc": a_new,
        "solved_from": "S(a) = M: least concentrated Plummer of total 2.5e5 Msun "
                       "whose potential binds the five robust stars at the "
                       "calibrated 8,200 Msun normalisation",
        "enclosed_Msun_at_0.03_0.08pc": [m_enc(M_EXT, r, a_new) for r in (0.03, 0.08)]}
    # D W4 check: every Plummer that binds the stars, across total mass, and the
    # mass it places inside the innermost pulsar's projected radius (0.895 pc,
    # fC_calc7b_d2forecast_v3), where the pulsar point-mass limit reads it as
    # central mass.
    k_cal = variants["calibrated_8200"]
    R_PSR_IN = 0.895
    fam = []
    for M in (8.2e3 * 1.001, 1.0e4, 3.0e4, 1.0e5, 2.5e5, 1.0e6):
        a_m = solve_amax(M, k_cal, pos)
        fam.append({"M_total": M, "a_max_pc": a_m,
                    "M_enc_at_innermost_pulsar_Msun": m_enc(M, R_PSR_IN, a_m),
                    "M_enc_at_0.03pc_Msun": m_enc(M, 0.03, a_m)})
    out["d_w4_plummer_family"] = {"innermost_pulsar_R_pc": R_PSR_IN, "rows": fam}
    # acceleration of the fourth truth relative to a point mass of the same
    # total at the innermost pulsar's projected radius (campaign paper Sec. D2)
    out["accel_deficit_vs_point_mass_at_innermost_pulsar"] = {
        "new_a": 1.0 - m_enc(1.0, R_PSR_IN, a_new) ,
        "v3_a_0.0888": 1.0 - m_enc(1.0, R_PSR_IN, A_OLD_FASTSTAR)}
    path = os.path.join(HERE, "fC_valency_dw1_potential.json")
    with open(path, "w", newline="\n") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
