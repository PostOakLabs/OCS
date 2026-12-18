"""Valency D W2 and D W3 (2026-12-18): arithmetic behind two wording fixes in
the campaign paper.  No forecast input changes; all inputs are numbers the
paper already prints.

D W2: the third form of Eq. (astromchain) uses equal-weight uniform sampling,
sigma_a / sigma_mu = sqrt(60) / T.  An end-weighted cadence does better
(three equal-weight epochs at -T/2, 0, +T/2: sqrt(48) / T), so the uniform
form is an estimate, not a bound on what a real cadence can deliver.  Checked
here by direct least squares on a quadratic, not by quoting the closed forms.

D W3: a star at 0.01 pc has the Eq. (accel) signal scaled by (0.08/0.01)^2 = 64
from the 5.3e-4 mas/yr^2 nominal at 0.08 pc.  Against the paper's four-year
MICADO sigma_a (3.0-5.9e-2, 4.2e-2 fiducial, at N = 2T) and sigma_a ~ T^-2.5,
the time to 3 and 5 sigma and the matching epoch count follow.

Output: paper/figs/fC_valency_dw23_checks.json
"""
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def ratio_sigma_a_over_mu(t_epochs):
    """sigma_a / sigma_mu (units 1/T) for equal-weight epochs, fit
    x = x0 + mu t + (a/2) t^2; a is the acceleration."""
    t = np.asarray(t_epochs, float)
    X = np.column_stack([np.ones_like(t), t, 0.5 * t * t])
    C = np.linalg.inv(X.T @ X)
    return math.sqrt(C[2, 2] / C[1, 1])


T = 1.0
uniform = ratio_sigma_a_over_mu(np.linspace(-T / 2, T / 2, 20001))
three = ratio_sigma_a_over_mu([-T / 2, 0.0, T / 2])

SIG_NOM_008 = 5.3e-4            # mas/yr^2, Eq. (accel) nominal at 0.08 pc
SCALE = (0.08 / 0.01) ** 2      # 64
signal = SIG_NOM_008 * SCALE
SIGMA_A_4YR = {"fiducial_70uas": 4.2e-2, "best_50uas": 3.0e-2, "worst_100uas": 5.9e-2}
FIRST_EPOCH = (2030, 2031)


def t_for(nsig, s4):
    return 4.0 * (nsig * s4 / signal) ** 0.4


micado = {}
for k, s4 in SIGMA_A_4YR.items():
    t3, t5 = t_for(3, s4), t_for(5, s4)
    micado[k] = {"sigma_a_4yr": s4, "snr_at_4yr": signal / s4,
                 "T_3sigma_yr": t3, "T_5sigma_yr": t5,
                 "epochs_3sigma": 2 * t3, "epochs_5sigma": 2 * t5,
                 "year_3sigma": [y + t3 for y in FIRST_EPOCH],
                 "year_5sigma": [y + t5 for y in FIRST_EPOCH]}

out = {"_meta": {"script": "paper/figs/fC_valency_dw23_checks.py",
                 "items": "Valency D W2, D W3 (VALENCY-RECHECK_2026-12-18.md)"},
       "d_w2": {"uniform_sigma_a_over_sigma_mu_times_T": uniform,
                "sqrt60": math.sqrt(60), "three_epoch_times_T": three,
                "sqrt48": math.sqrt(48),
                "three_epoch_gain_fraction": 1 - three / uniform},
       "d_w3": {"signal_0.01pc_mas_yr2": signal, "scale": SCALE,
                "micado": micado}}
with open(os.path.join(HERE, "fC_valency_dw23_checks.json"), "w", newline="\n") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
