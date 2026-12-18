"""
Paper G v1.34 (Valency W10 + W11, board/notes/VALENCY-RECHECK_2026-12-18.md):
Appendix B epoch-comparison table recomputed from detected counts.

W11: fG_expand_v1.g6_variability fed exposure- and vignetting-corrected counts
(xray_counts_medium_corrected) into a Poisson variance. Poisson errors belong to
the detected counts (xray_counts_medium_detected), so the ladder is recomputed
here with those, same method otherwise: n_2000 = r n_2012 at constant flux,
r = 70 / 222.2, R_min = exp(3 sqrt(1/n_2012 + 1/n_2000)), Gaussian regime where
n_2000 >= 10.

W10: the constant-flux ladder is neither a floor nor a ceiling. A source whose
flux changed by R between epochs has n_2000 = r n_2012 / R (2012 the brighter
epoch) or r n_2012 R (2012 the fainter). Both directions are tallied, with the
same detection rule (exp(3 sigma) < R) and the same validity cut, for both
count columns, so the corrected-count rows reproduce the v1.33 table and the
recheck's direction counts.

Inputs: fG_expand_variability.json (the aperture source list, with the
MSP-like pool flag, as written by fG_expand_v1.py) and ../g/data/xray_census.json.
Output: fG_v11_variability.json. No random numbers.
Run:    python fG_v11_variability.py
"""

import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
T_2012_KS = 222.2
T_2000_KS = 70.0
RATIOS = (1.5, 2.0, 3.0, 5.0, 10.0)


def main():
    with open(os.path.join(HERE, "fG_expand_variability.json"),
              encoding="utf-8") as fh:
        prev = json.load(fh)
    with open(os.path.join(HERE, "..", "g", "data", "xray_census.json"),
              encoding="utf-8") as fh:
        raw = {s["name"]: s for s in json.load(fh)["sources"]}
    r = T_2000_KS / T_2012_KS
    srcs = [{"id": p["id"], "pool": p["in_msp_like_pool"],
             "corrected": raw[p["id"]]["xray_counts_medium_corrected"],
             "detected": raw[p["id"]]["xray_counts_medium_detected"]}
            for p in prev["per_source"]]

    def detectable(n12, R, mode, valid_only):
        if not n12 or n12 <= 0:
            return False
        n00 = {"constant": r * n12, "brighter_2012": r * n12 / R,
               "fainter_2012": r * n12 * R}[mode]
        if valid_only and n00 < 10.0:
            return False
        return math.exp(3.0 * math.sqrt(1.0 / n12 + 1.0 / n00)) < R

    def ladder(col, mode, valid_only):
        rows = []
        for R in RATIOS:
            ap = sum(1 for s in srcs if detectable(s[col], R, mode, valid_only))
            pl = sum(1 for s in srcs
                     if s["pool"] and detectable(s[col], R, mode, valid_only))
            rows.append({"flux_ratio": R, "n_aperture_sources": ap,
                         "n_msp_like_pool": pl})
        return rows

    out = {"item": "Valency G W10/W11", "exposure_ratio": r,
           "n_sources": len(srcs),
           "n_pool": sum(1 for s in srcs if s["pool"]),
           "method": ("R_min = exp(3 sqrt(1/n_2012 + 1/n_2000)); detectable if "
                      "R_min < R; Gaussian regime keeps n_2000 >= 10"),
           "ladders": {}}
    for col in ("detected", "corrected"):
        for mode in ("constant", "brighter_2012", "fainter_2012"):
            for valid_only in (True, False):
                key = "%s/%s/%s" % (col, mode,
                                    "gaussian" if valid_only else "no_cut")
                out["ladders"][key] = ladder(col, mode, valid_only)
    # best-placed pool members under constant flux, detected counts
    best = sorted(
        ((math.exp(3.0 * math.sqrt(1.0 / s["detected"] + 1.0 / (r * s["detected"]))),
          s["id"]) for s in srcs if s["pool"] and s["detected"] > 0))
    out["best_in_pool_detected"] = [{"id": i, "R_min": round(v, 2)}
                                    for v, i in best[:5]]
    n_valid = sum(1 for s in srcs if s["detected"] and r * s["detected"] >= 10)
    out["n_gaussian_valid_detected"] = n_valid
    out["validity_floor_n2012"] = 10.0 / r
    out["R_min_at_floor"] = math.exp(3 * math.sqrt(r / 10.0 + 1 / 10.0))
    with open(os.path.join(HERE, "fG_v11_variability.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1)
    for k, v in out["ladders"].items():
        print("%-34s ap %s  pool %s" % (k, [x["n_aperture_sources"] for x in v],
                                       [x["n_msp_like_pool"] for x in v]))
    print("best pool (detected):", out["best_in_pool_detected"])
    print("n valid detected", n_valid, "floor", out["validity_floor_n2012"],
          "Rmin@floor", out["R_min_at_floor"])


if __name__ == "__main__":
    main()
