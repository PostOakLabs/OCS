"""Valency D W1 / v4 (2026-12-18): D2 pulsar mock-population forecast.

v4 is v3 with ONE change: the fourth truth (extended_faststar_min) is re-solved
on the potential rather than on the enclosed mass.  The fast-star bound is an
escape-speed bound, so the least concentrated Plummer of total 2.5e5 Msun the
five robust stars allow is the one whose potential binds them
(fC_valency_dw1_potential.py, calibrated_8200: a = 0.2376 pc), not the one
whose enclosed mass at 0.03 pc equals 8,200 Msun (v3: a = 0.0888 pc).  Seeds,
grids, ladder, census and statistics are v3's.  Cells 1-60 (the three v2
truths) are code- and seed-identical to v3, so the v4 checkpoint is seeded with
v3's checkpoint lines for cells 1-60 and only cells 61-80 are recomputed.  The
v3 script, JSON and checkpoint are not written to.

v3 header follows.

R9-C-1 / C-CALC-5 v3: D2 pulsar mock-population forecast, joint likelihood.

v3 is v2 with ONE added truth and nothing else: same seeds (SEED0 + cell
index), same mass and scale grids, same five-node noise ladder, same four
census sizes, same 200 realizations per cell, same three statistics.  The
three v2 truths are untouched and their cells are numbered identically, so
cells 1-60 of v3 reproduce v2's cells 1-60 exactly and the fourth truth
occupies cells 61-80.  The v2 JSON and its checkpoint are not written to.

  C-R10-02  The v2 extended truth (2.5e5 Msun, a = 2 pc) encloses 16.0 Msun
            inside 0.08 pc and the mass-matched truth (3.34e4 Msun, a = 2 pc)
            2.1 Msun, against the >= 8200 Msun the fast stars require inside
            about 0.03 pc.  Both are therefore already excluded by the paper's
            own Table 2, and the routing power v2 reports is an upper bound on
            what D2 can do for any H1 that survives the fast-star data.  v3
            adds the surviving family's least concentrated member: same total
            mass as the extended truth, Plummer scale radius solved so that
            the enclosed mass at 0.03 pc is exactly the fast-star bound.

Original v2 header follows.

v2: D2 pulsar mock-population forecast, joint likelihood.

Supersedes fC_calc7b_d2forecast.py, which is retained unchanged so the v1
chain stays auditable.  Three defects are repaired here:

  C-R9-04 / C-B2   fit_family maximised and integrated the likelihood PER
                   PULSAR (sum_i log sum_k L_ki), which lets every pulsar
                   choose its own central mass.  The quantity D2 needs is the
                   common-potential one: max_k sum_i log L_ki for the profile
                   likelihood and logmean_k sum_i log L_ki for the evidence.
                   v1 also returned lmax and lnev differing only by a constant
                   for the extended family, so its "Delta chi^2" and its
                   "ln K" were the same number up to log(ngrid).
  C-R9-04 / C-R8-06  KMS2PC was 3.0857e11, its own comment said 3.086e-11,
                   and the correct conversion is 1 (km/s)^2/pc = 1e6/pc_in_m
                   = 3.2408e-11 m/s^2.  Gate G_A failed by ~22 dex and the
                   failure was never surfaced.  Cells are dimensionless in the
                   noise ladder, so the cell results are unaffected; the gate
                   is not.
  C-R9-03 / C-R8-05  only the truth-signed fixed-parameter statistic was
                   reported.  Both statistics are now written for both
                   truths, with the sign convention stated, and a third truth
                   is added whose extended component encloses the same mass as
                   the compact one at the median pulsar radius, so that cell
                   tests profile shape rather than enclosed mass.

The extended family (M, a) nests the compact family at a -> 0, so the
free-parameter comparison carries Delta dof = 1 at a parameter-space boundary.
The raw Delta chi^2 and an AIC-penalised version are both reported.

Read-only imports of the Paper H machinery, as in v1.
Output: paper/figs/fC_calc7b_d2forecast_v2.json
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
H_MOCK = os.path.join(HERE, os.pardir, "h", "mock")
H_FLAGD = os.path.join(HERE, os.pardir, "h", "flagd")
sys.path.insert(0, os.path.abspath(H_MOCK))
sys.path.insert(0, os.path.abspath(H_FLAGD))

import mock_cluster as mc          # read-only
import msp_density as md           # read-only

PC_M = 3.085677581e16
KMS2PC = 1.0e6 / PC_M              # 1 (km/s)^2/pc in m/s^2 = 3.2408e-11
DIST_KPC = 5.494
PC_PER_AMIN = DIST_KPC * 1000.0 * math.pi / (180.0 * 60.0)

SIGMA_LADDER = [3.09, 10.0, 31.6, 64.0, 200.0]      # (km/s)^2/pc
CENSUS = [19, 25, 40, 100]
N_REAL = 200
SEED0 = 20260824

# D239 (V: PASS): 301 nodes (dz = 0.2 pc) is under-resolved at sigma = 3.09; dz = 0.05 pc is converged.
Z_MAX, N_Z = 60.0, 1201
Z = np.linspace(0.0, Z_MAX, N_Z)

M_PM = np.logspace(3.0, math.log10(3.0e5), 36)      # compact family grid
M_EXT = np.logspace(3.0, math.log10(6.0e5), 30)     # extended family, mass
A_EXT = np.logspace(-1.0, 1.0, 9)                   # extended family, scale
N_EXT = len(M_EXT) * len(A_EXT)

M_COMPACT, A_COMPACT = 2.0e4, 1.0e-4
M_EXTENDED, A_EXTENDED = 2.5e5, 2.0

# --- fast-star-minimum extended truth (C-R10-02, new in v3) ---------------
# Plummer(M_EXTENDED, a) enclosing M_FASTSTAR inside R_FASTSTAR:
#   M_EXTENDED R^3/(R^2+a^2)^1.5 = M_FASTSTAR
#   => a = sqrt((M_EXTENDED R^3/M_FASTSTAR)^(2/3) - R^2).
# M_FASTSTAR is Table 2's velocity-only lower bound (>= 8200 Msun from five
# robust fast stars whose projected radii are 0.265-1.333 arcsec, i.e. a bound
# on the mass interior to about 0.03 pc).  Solving for a at fixed total mass
# gives the LEAST concentrated Plummer the fast-star data still allow; every
# larger a violates the bound.
M_FASTSTAR = 8.2e3
R_FASTSTAR = 0.03
A_FASTSTAR_V3 = math.sqrt(
    (M_EXTENDED * R_FASTSTAR ** 3 / M_FASTSTAR) ** (2.0 / 3.0)
    - R_FASTSTAR ** 2)
# v4: potential-based solve (Valency D W1), read from its committed output
with open(os.path.join(HERE, "fC_valency_dw1_potential.json"), encoding="utf-8") as _f:
    _pot = json.load(_f)
A_FASTSTAR = float(_pot["new_faststar_min_truth"]["a_pc"])


def m_enc_plummer(M, r, a_pc):
    """Plummer enclosed mass, the quantity the fast-star bound constrains."""
    return M * r ** 3 / (r * r + a_pc * a_pc) ** 1.5



def g_point(r, z):
    return mc.G_PC * z / r ** 3


def g_plummer(r, z, a_pc):
    return mc.G_PC * z / (r * r + a_pc * a_pc) ** 1.5


def dark_cell_path_gate(d, R_pc):
    """G_D: the dark acceleration on the cell path equals G*M*z/r^3 to 1e-12
    (point and Plummer closed forms), and the arrays the cells use agree with
    mc.accel_los on a dark-only cluster.  Raises on failure: the cells are
    meaningless if this fails."""
    M0, r0, z0, a0 = 4.0e4, 0.5, 0.3, 2.0
    ref_pt = mc.G_PC * M0 * z0 / r0 ** 3
    ref_pl = mc.G_PC * M0 * z0 / (r0 * r0 + a0 * a0) ** 1.5
    e_pt = abs(M0 * g_point(r0, z0) - ref_pt) / ref_pt
    e_pl = abs(M0 * g_plummer(r0, z0, a0) - ref_pl) / ref_pl
    worst, nchk = 0.0, 0
    pd_pt = mc.ClusterParams(M_vis=0.0, M_dark=M_COMPACT, a_dark=A_COMPACT)
    pd_ex = mc.ClusterParams(M_vis=0.0, M_dark=M_EXTENDED, a_dark=A_EXTENDED)
    for i in (0, len(R_pc) // 2, len(R_pc) - 1):
        pos = np.column_stack([R_pc[i] * np.ones(N_Z), np.zeros(N_Z), Z])
        for arr, p_d in ((d["simpleA"][i], pd_pt), (d["simpleB"][i], pd_ex)):
            ref = np.abs(mc.accel_los(pos[1:], p_d))     # skip z = 0 (a = 0)
            worst = max(worst, float(np.max(np.abs(arr[1:] - ref) / ref)))
            nchk += 1
    out = {"closed_form_rel_err_point": float(e_pt),
           "closed_form_rel_err_plummer": float(e_pl),
           "cell_path_vs_accel_los_max_rel_err": worst,
           "n_arrays_checked": nchk,
           "pass": bool(e_pt < 1e-12 and e_pl < 1e-12 and worst < 1e-6)}
    if not out["pass"]:
        raise SystemExit("GATE G_D FAILED: %r" % out)
    return out


def logmvexp(x, axis):
    m = x.max(axis=axis, keepdims=True)
    return (m + np.log(np.exp(x - m).sum(axis=axis, keepdims=True))).squeeze(axis)


def joint_stats(J):
    """J has shape (n_grid, n_pulsar) of per-pulsar log-marginals.
    Returns the common-potential profile maximum and the flat-prior
    log-evidence, both formed on the JOINT log-likelihood sum_i J[k, i]."""
    Jk = J.sum(axis=1)                       # joint log-likelihood per grid point
    return float(Jk.max()), float(logmvexp(Jk[None, :], 1)[0] - math.log(len(Jk)))


def main():
    with open(os.path.join(HERE, os.pardir, "h", "data", "pulsars.json"),
              encoding="utf-8") as f:
        psr = json.load(f)["pulsars"]
    R_real = np.array([p["theta"]["value"] * PC_PER_AMIN for p in psr])

    # --- gates -----------------------------------------------------------
    # G_A anchors the machinery to the number the paper prints at Section
    # sec:radio: "a 4e4 Msun point mass imposes a = 6e-8 m/s^2 at r = 0.3 pc".
    # v1 tested none of that: it used M = 2e4, put the test point at
    # (0.3, 0, 0.3) so |r| = 0.424 pc rather than 0.3, kept only the
    # z-projection, and left the visible mass in.  With the unit error fixed
    # but the construction left alone the gate still misses by 81 per cent, so
    # both defects have to be repaired for the gate to test anything.
    p_pm = mc.ClusterParams(M_dark=M_COMPACT, a_dark=A_COMPACT)
    p_gate = mc.ClusterParams(M_vis=0.0, M_dark=4.0e4, a_dark=A_COMPACT)
    a_g = mc.accel_los(np.array([[0.0, 0.0, 0.3]]), p_gate)
    a_m_s2 = float(abs(a_g[0]) * KMS2PC)
    gate_A = {"construction": "dark-only 4e4 Msun point mass, |a| at r = 0.3 pc",
              "a_0.3pc_m_s2": a_m_s2, "printed": 6e-8,
              "closed_form_m_s2": 6.674e-11 * 4.0e4 * 1.989e30 / (0.3 * PC_M) ** 2,
              "rel_err_vs_printed": abs(a_m_s2 - 6e-8) / 6e-8,
              "pass": bool(abs(a_m_s2 - 6e-8) / 6e-8 < 0.05),
              "v1_constant": 3.0857e11, "v1_comment_value": 3.086e-11,
              "v2_constant": KMS2PC}

    p_ext = mc.ClusterParams(M_dark=M_EXTENDED, a_dark=A_EXTENDED)
    rng0 = np.random.default_rng(1)
    r_draw = md.sample_r(2000, rng0, rc=md.RC_STAR_PC,
                         alpha=md.ALPHA_FIDUCIAL, r_max=8.0)
    nh = mc.random_directions(2000, rng0)
    a_ext = np.abs(mc.accel_los(r_draw[:, None] * nh, p_ext)) * KMS2PC
    # Two-sided now that the scale is right.  v1's version could only ever
    # fail if the maximum fell below 1e-9, which the 1e22 unit error made
    # impossible, so it was vacuous.  The printed 1e-9..4e-9 turns out to
    # bracket the MEDIAN, not the envelope, which spans nearly four decades.
    q = np.percentile(a_ext, [5, 50, 95])
    gate_B = {"envelope_min_m_s2": float(a_ext.min()),
              "envelope_max_m_s2": float(a_ext.max()),
              "p5_p50_p95_m_s2": [float(x) for x in q],
              "printed_bounds": [1e-9, 4e-9],
              "printed_brackets_median": bool(1e-9 < q[1] < 4e-9),
              "envelope_decades": float(math.log10(a_ext.max() / a_ext.min())),
              "pass": bool(1e-9 < q[1] < 4e-9)}

    # --- mass-matched extended truth -------------------------------------
    # Plummer(M, a = 2 pc) enclosing the same mass as the 2e4 point mass at
    # the median projected pulsar radius: M r^3/(r^2+a^2)^1.5 = M_compact.
    r_med = float(np.median(R_real))
    M_MATCHED = M_COMPACT * (r_med ** 2 + A_EXTENDED ** 2) ** 1.5 / r_med ** 3
    p_matched = mc.ClusterParams(M_dark=M_MATCHED, a_dark=A_EXTENDED)

    # --- fast-star-minimum extended truth (new in v3) --------------------
    p_faststar = mc.ClusterParams(M_dark=M_EXTENDED, a_dark=A_FASTSTAR)
    # Closed-form check on the solve: the whole point of this truth is the
    # enclosed mass at the bound radius, so it is asserted rather than trusted.
    # v4: the solve is the potential minimax of fC_valency_dw1_potential.py
    # (S(a) = M by bisection there); here only a range check on the value read.
    if not (0.2 < A_FASTSTAR < 0.3):
        raise SystemExit("A_FASTSTAR out of the expected range: %r" % A_FASTSTAR)
    enclosed = {
        "note": "Plummer enclosed mass M r^3/(r^2+a^2)^1.5, Msun; the "
                "fast-star bound is an escape-speed (potential) bound; v4 solves "
                "the fourth truth on the potential (fC_valency_dw1_potential.json)",
        "radii_pc": [0.03, 0.08],
        "extended": [m_enc_plummer(M_EXTENDED, r, A_EXTENDED)
                     for r in (0.03, 0.08)],
        "extended_massmatched": [m_enc_plummer(M_MATCHED, r, A_EXTENDED)
                                 for r in (0.03, 0.08)],
        "extended_faststar_min": [m_enc_plummer(M_EXTENDED, r, A_FASTSTAR)
                                  for r in (0.03, 0.08)],
        "extended_faststar_min_v3_enclosed_solve": [
            m_enc_plummer(M_EXTENDED, r, A_FASTSTAR_V3) for r in (0.03, 0.08)],
        "faststar_bound_M": M_FASTSTAR, "faststar_bound_r_pc": R_FASTSTAR,
    }

    def build_set(R_pc):
        n = len(R_pc)
        a_vis = np.zeros((n, N_Z))
        w = np.zeros((n, N_Z))
        cdf = np.zeros((n, N_Z))
        g_pm = np.zeros((n, N_Z))
        g_ext = np.zeros((n, N_Z, len(A_EXT)))
        for i, R in enumerate(R_pc):
            r = np.sqrt(R * R + Z * Z)
            p0 = mc.ClusterParams()
            a_vis[i] = np.abs(mc.accel_los(
                np.column_stack([R * np.ones(N_Z), np.zeros(N_Z), Z]), p0))
            rho = np.array([mc.rho_tracer_norm(math.hypot(R, zz), p0)
                            for zz in Z])
            cdf[i] = np.cumsum(rho)
            cdf[i] /= cdf[i][-1]
            w[i] = rho / rho.sum()
            g_pm[i] = g_point(r, Z)
            for j, a_pc in enumerate(A_EXT):
                g_ext[i, :, j] = g_plummer(r, Z, a_pc)
        # g has shape (N_Z, n_a); g.T is (n_a, N_Z), so the product below is
        # (n_M, n_a, N_Z) and flattens to the same (M outer, a inner) ordering
        # v1 built by its double loop (asserted against that loop in tests).
        ext_models = np.stack([(M_EXT[:, None, None] * g.T[None, :, :]
                                ).reshape(N_EXT, N_Z) for g in g_ext])
        R2 = np.asarray(R_pc)[:, None] ** 2
        return {"R": R_pc, "a_vis": a_vis, "w": w, "cdf": cdf,
                "g_pm": g_pm, "g_ext": g_ext,
                "logw": np.log(w),
                "ext_models": ext_models,                       # (n, N_EXT, N_Z)
                "pm_models": M_PM[None, :, None] * g_pm[:, None, :],
                "simpleA": M_COMPACT * g_pm,                    # (n, N_Z)
                "simpleB": mc.G_PC * M_EXTENDED * Z[None, :]
                           / (R2 + Z[None, :] ** 2 + A_EXTENDED ** 2) ** 1.5}

    sets = {19: build_set(R_real)}

    # G_D, cell-path units gate.  The dark terms the cells use (simpleA,
    # simpleB, pm_models, ext_models, and the truth draw via g_point and
    # g_plummer) must carry G.  Closed form first, then the machinery's own
    # accel_los on a dark-only cluster at the real pulsar radii.
    gate_D = dark_cell_path_gate(sets[19], R_real)
    rng_ext = np.random.default_rng(SEED0 - 1)
    for n in (25, 40, 100):
        r3 = md.sample_r(n - 19, rng_ext, rc=md.RC_STAR_PC,
                         alpha=md.ALPHA_FIDUCIAL, r_max=8.0)
        nh = mc.random_directions(n - 19, rng_ext)
        pos = r3[:, None] * nh
        R_add = np.hypot(pos[:, 0], pos[:, 1])
        sets[n] = build_set(np.concatenate([R_real, R_add]))

    def family_J(d, a_obs, sig, fam):
        """per-pulsar log-marginals over the line-of-sight position,
        shape (n_grid, n_pulsar).  Vectorised over pulsars: the residual is
        (n, n_grid, N_Z) and the z-marginal reduces the last axis, which is
        the same per-(pulsar, grid-point) reduction the per-pulsar loop did."""
        dd = a_obs[:, None] - d["a_vis"]                    # (n, N_Z)
        models = d["pm_models"] if fam == "pm" else d["ext_models"]
        res = dd[:, None, :] - models                       # (n, n_grid, N_Z)
        lp = -0.5 * (res / sig) ** 2 + d["logw"][:, None, :]
        return logmvexp(lp, 2).T                            # (n_grid, n)

    def dsimple_stat(d, a_obs, sig):
        """2(lnL_extended - lnL_compact) for the two NAMED potentials, no free
        parameters.  Signed positive toward EXTENDED for every truth; v1 signed
        it toward whichever family was true, which is why it always looked
        good regardless of what the data said."""
        dd = a_obs[:, None] - d["a_vis"]
        lA = logmvexp(-0.5 * ((dd - d["simpleA"]) / sig) ** 2 + d["logw"], 1)
        lB = logmvexp(-0.5 * ((dd - d["simpleB"]) / sig) ** 2 + d["logw"], 1)
        return 2.0 * (lB.sum() - lA.sum())

    # Per-cell checkpoint.  Each cell is seeded by its own index, so a resumed
    # run reproduces exactly what an uninterrupted one would have written.
    ckpt_path = os.path.join(HERE, "fC_calc7b_d2forecast_v4.ckpt.jsonl")
    done = {}
    if os.path.exists(ckpt_path):
        with open(ckpt_path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rec = json.loads(line)
                    done[rec["cell"]] = rec["res"]
        print("resuming: %d cells already on disk" % len(done), flush=True)

    results = []
    cell = 0
    truths = (("compact", p_pm), ("extended", p_ext),
              ("extended_massmatched", p_matched),
              ("extended_faststar_min", p_faststar))
    for truth_name, p_true in truths:
        M_true, a_true = p_true.M_dark, p_true.a_dark
        for sig in SIGMA_LADDER:
            for n in CENSUS:
                cell += 1
                if cell in done:
                    results.append(done[cell])
                    continue
                rng = np.random.default_rng(SEED0 + cell)
                d = sets[n]
                dchi, lnk, dsimple = [], [], []
                for _rep in range(N_REAL):
                    a_obs = np.zeros(n)
                    for i in range(n):
                        u = rng.uniform()
                        iz = min(int(np.searchsorted(d["cdf"][i], u)), N_Z - 1)
                        zz = Z[iz]
                        r = math.hypot(d["R"][i], zz)
                        g = (g_point(r, zz) if truth_name == "compact"
                             else g_plummer(r, zz, a_true))
                        a_obs[i] = (abs(d["a_vis"][i, iz]) + M_true * g
                                    + rng.normal(0.0, sig))
                    lpm_max, lpm_ev = joint_stats(family_J(d, a_obs, sig, "pm"))
                    lex_max, lex_ev = joint_stats(family_J(d, a_obs, sig, "ext"))
                    dchi.append(2.0 * (lex_max - lpm_max))
                    lnk.append(lex_ev - lpm_ev)
                    dsimple.append(dsimple_stat(d, a_obs, sig))
                dchi = np.array(dchi)
                lnk = np.array(lnk)
                dsimple = np.array(dsimple)
                ext_true = truth_name.startswith("extended")
                res = {
                    "truth": truth_name, "sigma": sig, "N": n,
                    "M_truth": M_true, "a_truth": a_true,
                    # sign convention: positive favours EXTENDED, all three
                    "median_dchi2_free": float(np.median(dchi)),
                    "median_dchi2_free_aic": float(np.median(dchi)) - 2.0,
                    "p_dchi2_free_sign_correct": float(
                        (dchi > 0).mean() if ext_true else (dchi < 0).mean()),
                    "median_lnK_free": float(np.median(lnk)),
                    "p_lnK_free_sign_correct": float(
                        (lnk > 0).mean() if ext_true else (lnk < 0).mean()),
                    "median_dsimple": float(np.median(dsimple)),
                    "p_dsimple_sign_correct": float(
                        (dsimple > 0).mean() if ext_true
                        else (dsimple < 0).mean()),
                    "p_dsimple_route_correct": float(
                        (dsimple >= 9.0).mean() if ext_true
                        else (dsimple <= -9.0).mean()),
                    "p_dsimple_inconclusive": float((np.abs(dsimple) < 9.0).mean()),
                }
                results.append(res)
                with open(ckpt_path, "a", encoding="utf-8", newline="\n") as f:
                    f.write(json.dumps({"cell": cell, "res": res}) + "\n")
                print("[%2d/%2d] %-21s sig=%6.1f N=%3d  dchi2_free=%10.2f "
                      "sign=%.2f  dsimple=%12.2f route=%.2f"
                      % (cell, len(truths) * len(SIGMA_LADDER) * len(CENSUS),
                         truth_name, sig, n, res["median_dchi2_free"],
                         res["p_dchi2_free_sign_correct"],
                         res["median_dsimple"], res["p_dsimple_route_correct"]),
                      flush=True)

    out = {"_meta": {"script": "paper/figs/fC_calc7b_d2forecast_v4.py",
                     "supersedes": "fC_calc7b_d2forecast_v3.py",
                     "changed_relative_to_v3": "extended_faststar_min a_pc "
                         "re-solved on the potential (Valency D W1); cells "
                         "1-60 carried from v3's checkpoint",
                     "N_REAL": N_REAL, "seed0": SEED0,
                     "sigma_ladder": SIGMA_LADDER, "census": CENSUS,
                     "truths": {"compact": {"M": M_COMPACT, "a_pc": A_COMPACT},
                                "extended": {"M": M_EXTENDED,
                                             "a_pc": A_EXTENDED},
                                "extended_massmatched": {
                                    "M": M_MATCHED, "a_pc": A_EXTENDED,
                                    "matched_at_r_pc": r_med},
                                "extended_faststar_min": {
                                    "M": M_EXTENDED, "a_pc": A_FASTSTAR,
                                    "solved_from": "potential minimax, "
                                        "fC_valency_dw1_potential.json "
                                        "(calibrated to 8200 Msun)",
                                    "v3_a_pc": A_FASTSTAR_V3,
                                    "bound_r_pc": R_FASTSTAR,
                                    "bound_M": M_FASTSTAR}},
                     "enclosed_mass": enclosed,
                     "sign_convention": "positive favours EXTENDED for all "
                                        "three statistics",
                     "delta_dof_free": 1,
                     "distance_kpc": DIST_KPC,
                     "KMS2PC": KMS2PC},
           "gates": {"G_A": gate_A, "G_B": gate_B},
           "cells": results}

    # G_C, provenance: the fixed-parameter statistic involves no fitting, so
    # if the rewrite left the data generation alone it must reproduce v1's
    # dsimple exactly, up to the sign convention v1 flipped by truth.  This is
    # what makes every v1 -> v2 change attributable to the likelihood repair.
    v1_path = os.path.join(HERE, "fC_calc7b_d2forecast.json")
    gate_C = {"checked": False}
    if os.path.exists(v1_path):
        with open(v1_path, encoding="utf-8") as f:
            v1 = json.load(f)["cells"]
        worst, npair = 0.0, 0
        for c1 in v1:
            for c2 in results:
                if (c1["truth"] == c2["truth"] and c1["sigma"] == c2["sigma"]
                        and c1["N"] == c2["N"]):
                    sgn = 1.0 if c1["truth"] == "extended" else -1.0
                    a, b = sgn * c1["median_dsimple"], c2["median_dsimple"]
                    worst = max(worst, abs(a - b) / max(abs(a), 1e-30))
                    npair += 1
        # 2026-10-22: v1 omits G on its dark terms (G_PC defined, never used),
        # as v2 did until this date.  With G now applied here, v1 and v2 no
        # longer agree, so this is informational and no longer a pass/fail gate.
        gate_C = {"checked": True, "n_cells_compared": npair,
                  "max_rel_diff": worst, "informational": True,
                  "note": "v1 dark terms lack G; difference expected"}
    out["gates"]["G_C_v1_draw_provenance"] = gate_C
    out["gates"]["G_D_cell_path_units"] = gate_D

    # newline="\n" keeps the artefact LF-only when the script runs on Windows;
    # v2's committed JSON is LF and this run must not differ from it in bytes
    # that no reader can see.
    with open(os.path.join(HERE, "fC_calc7b_d2forecast_v4.json"), "w",
              newline="\n") as f:
        json.dump(out, f, indent=1)
    print("written fC_calc7b_d2forecast_v4.json")
    print("A_FASTSTAR = %.9f pc" % A_FASTSTAR)
    print("enclosed:", enclosed)
    print("G_A", gate_A["pass"], "G_B", gate_B["pass"], "G_C", gate_C)
    for g, nm in ((gate_A, "G_A"), (gate_B, "G_B"), (gate_C, "G_C")):
        if not g.get("pass", True):
            raise SystemExit("GATE %s FAILED: %r" % (nm, g))


if __name__ == "__main__":
    main()
