"""
Paper A v2.48 (Valency W12, board/notes/VALENCY-RECHECK_2026-12-18.md):
sink-depth advantage of one IMBH over a 10 Msun hole at the delivery level
(and over Paper E's 31 Msun mean remnant, for the Table 3 caption).

Sec. 4.6 claimed the 2000x horizon-temperature edge survives delivery-level
accounting because the vacuum carrier floors hc/r_g keep the same ratio.
Sec. 4.2 states the vacuum floor is unreachable through plasma: a carrier must
satisfy nu > nu_p = 8.98 kHz sqrt(n_e / cm^-3). The delivered carrier floor is
therefore h * max(c/r_g, nu_p) for each hole, and the advantage is the ratio
of those floors at a common plasma density.

Densities follow Sec. 4.2: ambient n_e = 0.23 cm^-3 (nu_p ~ 4.3 kHz) and a fed
inner flow n_e = 1e4 to 1e8 cm^-3 (nu_p ~ 1 to 90 MHz).
Output: fA_v11_sinkdepth.json. Run: python fA_v11_sinkdepth.py
"""

import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G = 6.674e-11
c = 2.998e8
h = 6.626e-34
Msun = 1.989e30
M_IMBH = 2e4
M_SMALL = 10.0


def nu_floor_vacuum(M):
    return c / (G * M * Msun / c ** 2)


def nu_p(ne):
    return 8.98e3 * math.sqrt(ne)


def main():
    out = {"item": "Valency A W12", "M_imbh_msun": M_IMBH,
           "M_small_msun": M_SMALL}
    vi, vs = nu_floor_vacuum(M_IMBH), nu_floor_vacuum(M_SMALL)
    out["vacuum"] = {"nu_imbh_hz": vi, "nu_small_hz": vs,
                     "E_imbh_J": h * vi, "E_small_J": h * vs,
                     "ratio": vs / vi,
                     "T_H_ratio": M_IMBH / M_SMALL}
    cases = {}
    for label, ne in (("ambient_0.23", 0.23), ("fed_1e4", 1e4), ("fed_1e8", 1e8)):
        p = nu_p(ne)
        fi, fs = max(vi, p), max(vs, p)
        cases[label] = {"n_e_cm3": ne, "nu_p_hz": p,
                        "E_floor_imbh_J": h * fi, "E_floor_small_J": h * fs,
                        "imbh_plasma_limited": p > vi,
                        "small_plasma_limited": p > vs,
                        "advantage": fs / fi}
    out["plasma_limited"] = cases
    # Table 3 caption variant: Paper E's 31 Msun mean remnant mass
    v31 = nu_floor_vacuum(31.0)
    out["variant_31msun"] = {
        "T_H_ratio": M_IMBH / 31.0,
        "advantage_ambient": max(v31, nu_p(0.23)) / max(vi, nu_p(0.23)),
        "advantage_fed_1e4": max(v31, nu_p(1e4)) / max(vi, nu_p(1e4)),
    }
    with open(os.path.join(HERE, "fA_v11_sinkdepth.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
