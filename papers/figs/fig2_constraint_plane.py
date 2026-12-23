"""Fig 2: constraint planes for an omega Cen installation.

Panel (a): the (P_comp, 1 - f_sink) plane -- JWST waste-heat exclusion for a
warm (inner-envelope) swarm, absorption limit of the hole for thermal waste
heat, transport losses, ambient Bondi fuel ceiling, Eddington reference.  Matches sections 2.7 and 3.1 of the paper.

Panel (b): the (r, L_waste) plane.  A swarm of radius r
re-radiates its waste luminosity at T_eff = (L / 4 pi r^2 sigma_SB)^{1/4};
which instrument bounds it depends on where that blackbody peaks.  Wedges:
JWST/MIRI (warm, inner), WISE W3/W4 + Spitzer/MIPS 24 um (cool, mid), and
Spitzer/MIPS 70 um (cold, outer) with limits degraded for confusion/crowding
in the omega Cen core (limits from common.L_lim_mir).
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from common import GM, SIGMA_SB, LSUN, AU, C, mdot_bondi, L_EDD, t_eff, L_lim_mir, STYLE

plt.rcParams.update(STYLE)

L_LIM = 1.0 * LSUN          # JWST MIR point-source limit at the kinematic centre (Paper C)
LEAK_FLOOR = 1e-4           # transport losses alone, 1 - f_sink (Appendix A.3)
P_FUEL = mdot_bondi() * C**2 / LSUN     # ambient Bondi ceiling in Lsun, MAD efficiency ~ 1

fig, (ax, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.0))

# ---------------- panel (a): (P_comp, 1 - f_sink), warm swarm ----------------
P = np.logspace(-8, 10, 2000)           # P_comp in Lsun
P_FLOOR = 1e-6

def p_max(T):
    """Most thermal power of temperature T the hole accepts, in Lsun."""
    return 4 * np.pi * 27 * (GM / C**2) ** 2 * SIGMA_SB * T**4 / LSUN

def leak_min(T):
    return np.maximum(LEAK_FLOOR, 1.0 - np.minimum(1.0, p_max(T) / P))

ax.set_xscale("log"); ax.set_yscale("log")
ax.fill_between(P, np.clip((L_LIM / LSUN) / P, P_FLOOR, 1), 1, where=P >= L_LIM / LSUN,
                color="#c65b5b", alpha=0.35, lw=0)
ax.plot(P[P >= 1], (L_LIM / LSUN) / P[P >= 1], color="#c65b5b", lw=1.5)
ax.text(1.2e6, 1.2e-2, "excluded by JWST\nwaste heat (warm)",
        fontsize=7.2, color="#8a3030", ha="center")

ax.fill_between(P, P_FLOOR, leak_min(1000.0), facecolor="none", edgecolor="0.72",
                hatch="//", lw=0.0)
for T, ls in ((390.0, ":"), (1000.0, "-")):
    ax.plot(P, leak_min(T), color="0.15", lw=1.3, ls=ls)
for x, ha, T in ((7e-7, "right", 390), (7e-5, "left", 1000)):
    ax.text(x, 3e-3, f"{T} K", fontsize=7, ha=ha, color="0.15",
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.0))
ax.text(3e1, 6e-6, "unreachable for thermal waste heat\n($T\\leq1000$ K), any optics",
        fontsize=7, color="0.2", ha="center",
        bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))

ax.axvline(P_FUEL, color="#3b4d8f", lw=1.5, ls="--")
ax.text(P_FUEL * 0.5, 1.6e-4, "ambient Bondi\nceiling", fontsize=7,
        color="#2c3a6b", ha="right",
        bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.0))
ax.axvline(L_EDD / LSUN, color="0.5", lw=1, ls="-.")
ax.text(L_EDD / LSUN * 1.3, 1e-3, "$L_{\\rm Edd}$", fontsize=7.5, color="0.4")

ax.set_xlabel("processed power  $P_{\\rm comp}$  [$L_\\odot$]")
ax.set_ylabel("radiated fraction  $1-f_{\\rm sink}$")
ax.set_xlim(1e-8, 1e10); ax.set_ylim(P_FLOOR, 1.6)
ax.set_title("(a)  warm-swarm plane", fontsize=9)

# ---------------- panel (b): (r, L_waste) with temperature axis --------------
r_AU = np.logspace(np.log10(2e-2), np.log10(4e3), 400)
L_grid = np.logspace(-2, 7, 500)        # L_waste in Lsun
RR, LL = np.meshgrid(r_AU * AU, L_grid * LSUN)
TT = t_eff(LL, RR)
excluded = LL > L_lim_mir(TT)

ax2.set_xscale("log"); ax2.set_yscale("log")
ax2.contourf(RR / AU, LL / LSUN, excluded.astype(int),
             levels=[0.5, 1.5], colors=["#c65b5b"], alpha=0.35)

# instrument wedge boundaries: minimum excluded L at each r
L_bound = np.array([L_grid[np.argmax(excluded[:, i])] if excluded[:, i].any()
                    else np.nan for i in range(len(r_AU))])
ax2.plot(r_AU, L_bound, color="#c65b5b", lw=1.5)

# temperature contours
cs = ax2.contour(RR / AU, LL / LSUN, TT, levels=[50, 150, 300, 1000],
                 colors="0.45", linewidths=0.8, linestyles=":")
ax2.clabel(cs, fmt=lambda v: f"{v:.0f} K", fontsize=6.5)

ax2.axhline(P_FUEL, color="#3b4d8f", lw=1.2, ls="--")
ax2.text(3e-2, P_FUEL * 2, "fuel ceiling ($L_{\\rm waste}$ if fully radiated)",
         fontsize=6.8, color="#2c3a6b")

ax2.text(2e-1, 3e2, "JWST/MIRI\n(warm, inner)", fontsize=7, color="#8a3030", ha="center")
ax2.text(6e1, 2e4, "WISE W3/W4,\nSpitzer/MIPS 24 $\\mu$m\n(confusion-limited)",
         fontsize=6.6, color="#8a3030", ha="center")
ax2.text(1.5e3, 3e6, "MIPS 70 $\\mu$m\nonly", fontsize=6.6, color="#8a3030", ha="center")
ax2.text(2.5e2, 3e0, "allowed: cool outer swarms\nevade the MIR bound", fontsize=7,
         color="#1c4d2e", ha="center",
         bbox=dict(fc="#e4efe6", ec="#1c4d2e", lw=0.8, alpha=0.9))

ax2.set_xlabel("swarm radius  $r$  [AU]")
ax2.set_ylabel("radiated waste luminosity  $L_{\\rm waste}$  [$L_\\odot$]")
ax2.set_xlim(2e-2, 4e3); ax2.set_ylim(1e-2, 1e7)
ax2.set_title("(b)  temperature-resolved plane", fontsize=9)

fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig2_constraint_plane.pdf")); fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig2_constraint_plane.png"), dpi=110)
print("P_fuel_Lsun", P_FUEL, "L_edd_Lsun", L_EDD / LSUN)
