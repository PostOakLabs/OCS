"""
Paper F v2.34 (Valency W10, board/notes/VALENCY-RECHECK_2026-12-18.md):
half-chord dispersion-measure regressor.

The v1.2 F-5 fit (fF_expand_v1.f5_dm) regressed the 19 published DMs on the
full chord 2*sqrt(R^2 - b^2) through a uniform core-filling sphere. A pulsar
inside the sphere sees, on average over its line-of-sight position, half of
that chord, so the expected per-pulsar excess is n_e * sqrt(R^2 - b^2).
This script refits with the half-chord regressor at the set distance
(5.49 kpc; the committed fF_expand_dm.json is the 5.43 kpc v1.2 export) and
reports the full-chord fit alongside as a reproduction check of the printed
v2.33 numbers (amplitude -0.33 +/- 0.23 cm^-3, factor 7, ~1e3 sight lines).

Inputs: ../h/data/pulsars.json with the TRAPUM v2 Table A.1-A.3 DM0 overrides
carried in fF_expand_v1.V2_TIMING_DM. No random numbers.
Output: fF_v11_halfchord.json
Run:    python fF_v11_halfchord.py
"""

import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D_KPC = 5.49
R_CORE_ARCMIN = 2.37          # Harris 1996 (2010 ed.) core radius
R_INFL_PC = 0.4
NE_TARGET = 0.1

# Same overrides as fF_expand_v1.V2_TIMING_DM (copied to avoid importing the
# posterior library that module loads at import time).
V2_TIMING_DM = {
    "A": 100.3267, "C": 100.6680, "D": 96.5467, "E": 94.3966,
    "B": 100.2859, "G": 99.7431, "H": 98.1715, "K": 94.7892,
}


def arcmin_to_pc(theta):
    return theta / 60.0 * np.pi / 180.0 * D_KPC * 1e3


def fit(dm, x):
    A = np.vstack([np.ones_like(x), x]).T
    coef, *_ = np.linalg.lstsq(A, dm, rcond=None)
    resid = dm - A @ coef
    s2 = float(resid @ resid / (len(dm) - 2))
    cov = s2 * np.linalg.inv(A.T @ A)
    ne_hat, ne_err = float(coef[1]), float(np.sqrt(cov[1, 1]))
    return {
        "ne_hat_cm3": ne_hat,
        "ne_err_cm3": ne_err,
        "residual_rms_pc_cm3": float(np.sqrt(s2)),
        "regressor_max_pc": float(x.max()),
        "regressor_sd_pc": float(np.std(x, ddof=1)),
        "scatter_reduction_needed_for_3sigma_at_0.1": ne_err / (NE_TARGET / 3),
        "n_sight_lines_needed_3sigma_at_0.1":
            19.0 * (ne_err / (NE_TARGET / 3)) ** 2,
    }


def main():
    with open(os.path.join(HERE, "..", "h", "data", "pulsars.json"),
              encoding="utf-8") as fh:
        pd = json.load(fh)
    R = arcmin_to_pc(R_CORE_ARCMIN)
    rows = []
    for p in pd["pulsars"]:
        dm = V2_TIMING_DM.get(p["letter"], p["DM"]["value"])
        b = arcmin_to_pc(p["theta"]["value"])
        half = float(np.sqrt(max(R ** 2 - b ** 2, 0.0)))
        rows.append({"letter": p["letter"], "theta_arcmin": p["theta"]["value"],
                     "b_pc": float(b), "DM": dm, "half_chord_pc": half,
                     "dDM_half_at_0.1": NE_TARGET * half,
                     "dDM_full_at_0.1": NE_TARGET * 2 * half})
    rows.sort(key=lambda r: r["b_pc"])
    dm = np.array([r["DM"] for r in rows])
    half = np.array([r["half_chord_pc"] for r in rows])
    out = {
        "item": "Valency F W10 (half-chord DM regressor)",
        "D_kpc": D_KPC, "R_core_pc": float(R), "R_infl_pc": R_INFL_PC,
        "n_pulsars": len(rows),
        "n_inside_core": int((half > 0).sum()),
        "DM_rms_pc_cm3": float(np.std(dm, ddof=1)),
        "centre_signal_at_0.1": {
            "core_full_chord": NE_TARGET * 2 * R,
            "core_half_chord": NE_TARGET * R,
            "infl_full_chord": NE_TARGET * 2 * R_INFL_PC,
            "infl_half_chord": NE_TARGET * R_INFL_PC,
        },
        "fit_full_chord_reproduction": fit(dm, 2 * half),
        "fit_half_chord": fit(dm, half),
        "pulsars": rows,
    }
    out["rms_over_half_chord_centre_signal"] = (
        out["DM_rms_pc_cm3"] / out["centre_signal_at_0.1"]["core_half_chord"])
    out["rms_over_full_chord_centre_signal"] = (
        out["DM_rms_pc_cm3"] / out["centre_signal_at_0.1"]["core_full_chord"])
    with open(os.path.join(HERE, "fF_v11_halfchord.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    for k in ("fit_full_chord_reproduction", "fit_half_chord"):
        f = out[k]
        print(k, "amp %.3f +/- %.3f  rms %.2f  factor %.2f  N %.0f  max %.2f sd %.2f"
              % (f["ne_hat_cm3"], f["ne_err_cm3"], f["residual_rms_pc_cm3"],
                 f["scatter_reduction_needed_for_3sigma_at_0.1"],
                 f["n_sight_lines_needed_3sigma_at_0.1"],
                 f["regressor_max_pc"], f["regressor_sd_pc"]))
    print("R %.3f" % out["R_core_pc"], "centre", out["centre_signal_at_0.1"])
    print("rms/half %.2f rms/full %.2f" % (out["rms_over_half_chord_centre_signal"],
                                         out["rms_over_full_chord_centre_signal"]))
    for r in rows:
        print(r["letter"], "%.2f %.2f %.2f" % (r["b_pc"], r["dDM_full_at_0.1"],
                                               r["dDM_half_at_0.1"]))


if __name__ == "__main__":
    main()
