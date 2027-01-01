"""Residual mode occupation allowed by the erasure-gain figures of Paper A, Appendix B.

Solves the thermal-loss capacity (Eq. thermalloss) for the occupation at which the
gain falls to 90 and 50 per cent of its vacuum value (conservative budget, L = 100 km).
"""
import math
import mpmath as mp
mp.mp.dps = 60
h, k, T0 = 6.62607015e-34, 1.380649e-23, 2.7255
g = lambda x: (x + 1) * mp.log(x + 1, 2) - x * mp.log(x, 2) if x > 0 else mp.mpf(0)
def cap(M, n, T=mp.mpf('0.089')):
    return M * (g(T / M + (1 - T) * n) - g((1 - T) * n))
for name, nu, M in (('fed flow, 90 MHz', 9e7, 2.34e18), ('ambient, 4.3 kHz', 4.3e3, 2.6e5)):
    M = mp.mpf(M); pre = .5 * k * T0 * math.log(2) / (h * nu)
    print(name, 'vacuum gain', mp.nstr(pre * cap(M, mp.mpf(0)), 4), '; gain at N = 1e-3:', mp.nstr(pre * cap(M, mp.mpf('1e-3')), 4))
    for q in (.9, .5):
        lo, hi = mp.mpf('1e-30'), mp.mpf(1)
        for _ in range(200):
            m = mp.sqrt(lo * hi)
            if cap(M, m) > q * cap(M, mp.mpf(0)): lo = m
            else: hi = m
        print('  %.0f per cent: N_eff %s, T %.3g K' % (100 * q, mp.nstr(lo, 3), h * nu / k / float(mp.log(1 + 1 / lo))))
