"""Waste-heat ceilings and active-prior exclusion for different MIRI filter sets.

Used by Papers A, C and E. Single-temperature blackbody swarm at 5.49 kpc; same
priors as Paper E Section 7. Also the spin-up duration on a
delivered-rest-mass clock and the first-passage scatter of a 2-D random walk.
Run from any directory: python fE_band_limits.py   (under a minute, < 1 GB)
"""
import json, math, os
import numpy as np

h, k, c, G, Ms, L, s = 6.62607015e-34, 1.380649e-23, 2.99792458e8, 6.6743e-11, 1.98847e30, 3.828e26, 5.670374e-8
AU, pc = 1.495978707e11, 3.0856776e16
D = 5490 * pc
HERE = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(HERE, 'miri_sensitivity.json')))['filters']

nine = [(f['pivot_wavelength_um'], 3 * f['sensitivity_ujy']) for f in F]     # ETC 10 sigma 10 ks, x3 crowding
pair = [x for x in nine if 7 < x[0] < 8 or 9 < x[0] < 11]
camp = [(pair[0][0], 0.20), (pair[1][0], 0.50)]                              # Paper C adopted depths, uJy
long = [(x[0], 12.0) for x in nine if x[0] > 25]                             # F2550W, 15 ks: 3 sigma 4.0 uJy x3 assumed crowding
def ujy(f19, lam_um):                                                        # 1e-19 erg/s/cm2/A -> uJy
    return f19 * 1e-19 * (lam_um * 1e4) ** 2 / 2.99792458e18 * 1e29
# Chen et al. 2025 (arXiv:2511.20945v2) Table 1, F770W and F1500W
obs = {q: [(7.7, ujy(a, 7.7)), (15.0, ujy(b, 15.0))]
       for q, a, b in (('68%', .09, .12), ('95%', .36, .51), ('99.7%', .82, 1.17))}
sets = {'nine, ETC': nine, 'F770W+F1000W, Paper C depths': camp, 'F770W+F1000W, ETC depths': pair,
        'F770W+F1000W+F2550W, Paper C': camp + long}
sets.update({'Chen+2025 ' + q: v for q, v in obs.items()})

def flux(lam, Lw, r):
    T = (Lw * L / (4 * np.pi * (r * AU) ** 2 * s)) ** .25
    nu = c / lam / 1e-6
    return np.pi * (r * AU / D) ** 2 * 2 * h * nu ** 3 / c ** 2 / np.expm1(np.minimum(h * nu / k / T, 700)) / 1e-32, T

def ceiling(bands, r):
    lo, hi = -8., 6.
    for _ in range(80):
        m = (lo + hi) / 2
        if any(flux(l, 10 ** m, r)[0] > lim for l, lim in bands): hi = m
        else: lo = m
    return 10 ** lo

print('Ceilings, Lsun (temperature)')
for n, b in sets.items():
    print('  %-30s' % n, '; '.join('%g AU %.3g (%.0f K)' % (r, ceiling(b, r), flux(8, ceiling(b, r), r)[1]) for r in (1, 100, 1000, 4000)))

N = 2_000_000
rng = np.random.default_rng(11)
rg = G * 2e4 * Ms / c ** 2
P = 10 ** rng.uniform(0, np.log10(6.86e5), N) * L
leak = 10 ** rng.uniform(-4, 0, N)
r = 10 ** rng.uniform(np.log10(.02), np.log10(4e3), N)
fw = 10 ** rng.uniform(-3, np.log10(.999), N)
W = np.maximum(leak, 1 - np.minimum(1, 108 * np.pi * rg ** 2 * s * 1e12 / P)) * P / L
print('Excluded active-prior fraction xi, lnK at f_d = 0.5')
for n, b in sets.items():
    det = np.zeros(N, bool)
    for lam, lim in b:
        det |= flux(lam, fw * W, r)[0] + flux(lam, (1 - fw) * W, r)[0] > lim
    xi = det.mean()
    print('  %-30s xi %.3f lnK %.3f   limits uJy: %s' % (n, xi, math.log(1 - .5 * xi), ', '.join('%.3g' % v[1] for v in b)))

# spin-up clock: dM = E(a) dM0, so t = t_S * int dM0/M
def isco(a):
    z1 = 1 + (1 - a * a) ** (1 / 3) * ((1 + a) ** (1 / 3) + (1 - a) ** (1 / 3))
    z2 = math.sqrt(3 * a * a + z1 * z1)
    x = 3 + z2 - math.sqrt((3 - z1) * (3 + z1 + 2 * z2))
    q = math.sqrt(x ** 3 - 3 * x * x + 2 * a * x ** 1.5)
    return (x ** 1.5 - 2 * x ** .5 + a) / (x ** .75 * math.sqrt(x ** 1.5 - 3 * x ** .5 + 2 * a)), \
           (x * x - 2 * a * x ** .5 + a * a) / (x ** .75 * math.sqrt(x ** 1.5 - 3 * x ** .5 + 2 * a))
def spinup(a1, n=200000):
    a = np.linspace(0, a1, n + 1); lnM = 0.; m0 = 0.; t = 0.
    for i in range(n):
        am = .5 * (a[i] + a[i + 1]); E, l = isco(am)
        dl = (a[i + 1] - a[i]) / (l / E - 2 * am)
        m0 += math.exp(lnM + dl / 2) * dl / E; t += dl / E; lnM += dl
    return math.exp(lnM), m0, t
tS = 45.05  # Myr, eta = 0.1
for a1 in (.035, .07, .998):
    z, m0, t = spinup(a1)
    print('spin-up to a=%.3f: Mf/Mi %.4f, delivered %.0f Msun, growth %.0f Msun, %.2f Myr' % (a1, z, 2e4 * m0, 2e4 * (z - 1), t * tS))

n, dt = 40000, 2e-4
x = np.zeros((n, 2)); hit = np.full(n, np.nan); al = np.ones(n, bool); i = 0
while al.any():
    i += 1; x[al] += math.sqrt(dt) * rng.standard_normal((al.sum(), 2))
    hh = al & ((x ** 2).sum(1) >= 1); hit[hh] = i * dt; al &= ~hh
print('first passage / mean, 16-50-84 per cent:', np.round(np.nanpercentile(hit, [16, 50, 84]) / hit.mean(), 2))
