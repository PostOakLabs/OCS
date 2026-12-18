# Paper M: JWST/NIRCam limits on the companions of three omega Centauri millisecond pulsars

Tim Swanson, Post Oak Labs / The Omega Centauri Society, orcid.org/0009-0003-6176-5840

DOI: https://doi.org/10.5281/zenodo.25385981

## Abstract

Three millisecond pulsars in omega Centauri, PSR J1326-4728B, H and K, have timing-derived minimum companion masses of 0.010 to 0.042 Msun, where black-widow companions and low-mass white dwarfs both fall. Public NIRCam imaging covers all three positions. PSF-fitting photometry on the combined products gives 50 per cent completeness limits of 22.27 AB at B in F200W, 21.99 at H and 23.36 at K in F115W, with no counterpart at any of the three. The white-dwarf band lies 2.6 to 4.4 mag below the bright edge of these limits. A pre-registered DOLPHOT reduction of the native frames failed its gate against the published depth by 0.94 mag, and the band remains untested.

## 1. Question

The timing solutions of PSR J1326-4728B, H and K give minimum companion masses of 0.013, 0.010 and 0.042 Msun (Colom i Bernadich et al. 2026), in the range occupied by black-widow companions. Two model grids bracket the companion magnitudes these systems could present in the NIRCam filters. A log g 7 pure-hydrogen proxy for the irradiated band, 0.01 to 0.043 Msun, spans F200W 20.59 to 24.21 and F115W 21.08 to 24.74. A white-dwarf grid, 0.15 to 0.6 Msun at 4000 to 8000 K, computed from pure-hydrogen DA cooling models of the Montreal grid (Bergeron, Wesemael & Beauchamp 1995), spans F200W 24.94 to 28.51 and F115W 25.15 to 28.41. Table 1 limits are AB; grids are Vega. The question is whether imaging already in the public JWST archive constrains either band at the three positions.

## 2. Data and reduction

Public NIRCam imaging covers all three. B lies in GO-4343 (PI Kargaltsev), F200W, four dithers totalling 601.3 s on NRCB3, with 1.000 coverage inside 3 arcsec. H and K lie in GO-8322 (PI Haeberle), F115W: four dithers totalling 1632.0 s on NRCA1 to NRCA4 at H, with 0.9988 coverage, and two dithers totalling 816.0 s on NRCA1 and NRCA3 at K, with 0.7453 coverage, both K dithers truncated by the detector edge. K is the weakest position and its limits carry that qualification. Products came from MAST anonymously, the level-3 `i2d` science and error planes, with level-2 `cal` frames used only to check photometric keywords and data-quality flags. Each stack is 512 by 512 pixels at 0.020 arcsec, on a tangent plane centred on the pulsar position propagated from the timing ephemeris and registered to Gaia DR3 with an offset measured on each frame.

Photometry is PSF-fitting. The kernel is empirical, built from 38 to 40 isolated stars per stack at an isolation radius of 0.35 arcsec; a model PSF from STPSF was rejected at all three positions under a pre-registered 10 per cent agreement rule, being 14 to 27 per cent narrower in FWHM than the data. Detection uses `DAOStarFinder` and fitting uses `photutils.psf.PSFPhotometry` with local background. A second measurement fits one PSF amplitude at the predicted position with every neighbour within 0.30 arcsec solved simultaneously; it carries no verdict, since it cannot separate a companion from a neighbour a few pixels away. Completeness comes from artificial stars injected into the real field, 200 per 0.5 mag bin inside 3 arcsec, recovered through the same chain and counted only if found within 0.5 pixel and 0.5 mag of the injection.

A second reduction was pre-registered and run on the native frames: DOLPHOT 3.1 (Dolphin 2016) with the NIRCam module, the level-2 `cal` frames of the same exposures, 512 by 512 pixel cutouts, the M92 parameter set, and 2600 injected stars inside the Chen et al. 2 by 2 arcsec box at the cluster centre. It is gated on reproducing the published F200W depth, defined as 68 per cent completeness within 0.3 mag of 23.2 Vega, or 24.9 AB. It reaches 22.26 +/- 0.05 Vega, 23.96 AB, which is 0.94 mag short. The gate fails, and the white-dwarf test was not run.

## 3. Result

| Pulsar | Band | Exposure (s) | 50 per cent completeness (AB) | DA grid (Vega) | Irradiated grid (Vega) | Verdict with this reduction |
|---|---|---|---|---|---|---|
| B | F200W | 601.3 | 22.27 | 24.94 to 28.51 | 20.59 to 24.21 | no counterpart, ceiling 0.855 |
| H | F115W | 1632.0 | 21.99 | 25.15 to 28.41 | 21.08 to 24.74 | no counterpart, ceiling 0.705 |
| K | F115W | 816.0 | 23.36 | 25.15 to 28.41 | 21.08 to 24.74 | no counterpart, ceiling 0.895 |

Table 1. Limits measured here, at 50 per cent completeness, against the two companion grids. The grids are Vega and the limits AB; converting a grid bright edge with 1.70 mag in F200W and 0.80 in F115W puts it at 22.29, 21.88 and 21.88 AB at B, H and K. The ceiling is the maximum completeness reached by that stack's curve, and it bounds the confidence of any exclusion drawn from it. Exposure is the summed effective exposure time of the frames; the four F200W frames at B integrate 515.4 s.

No source lies inside the 3 sigma combined position error at any of the three: 39.5, 52.8 and 61.2 mas. The nearest sources are at 49.9, 118.6 and 262.3 mas, with chance-coincidence probabilities of 5.7, 27 and 67 per cent. The first is a near miss on both position and magnitude; the other two are cluster stars.

## 4. Interpretation

At K the limit reaches 1.5 mag of the irradiated grid and excludes companions there at 89.5 per cent confidence. H reaches 0.1 mag, too little to call an exclusion, and its completeness peaks at 70.5 per cent; at B the 22.27 limit falls just short of the 22.29 bright edge, so no part of the band is reached. The 90 per cent level is never reached at any magnitude at any position: even at 20th magnitude, 10 to 30 per cent of injected stars are blended or have their flux pulled outside the recovery window.

All of the irradiated grid stays untested at B and H, as does its faint part at K from 23.36 to 25.54; the white-dwarf grid stays untested throughout, missed by 4.4, 4.0 and 2.6 mag at its bright edge.

The published depth for the same program and filter is 24.9 AB. Chen et al. (2026) give 23.2 Vega at 68 per cent completeness in a 2 by 2 arcsec box at the cluster centre, measured with DOLPHOT, and their own flux-density limit converts independently to the same 24.9 AB. The B stack comes from that program and filter, and its measured 68 per cent limit is 21.75 AB, 3.15 mag shallower.

The DOLPHOT reduction gives that gap a measured intermediate point. At the same 68 per cent level it reaches 23.96 AB in the Chen box, 2.21 mag deeper than the B stack and 0.94 mag short of the published value. The two reductions sit on adjacent detectors of one visit, so the 2.21 mag carries the field difference as well as the resampled stack and the truncated PSF; this work does not separate them. The earlier reading of the 3.15 mag as 2.0 mag of field position plus 1.15 mag of pipeline is withdrawn, because neither term was measured.

The remaining 0.94 mag is unattributed. The DOLPHOT report divides it into 0.27 mag from its quality-cut chain, minus 0.09 mag from an aperture diagnostic, and 0.76 mag untraced. Neither term is a difference against Chen: Chen applied the same quality cuts to its injected stars, and Chen's NIRCam run used the M92 parameter set the DOLPHOT design used, so the aperture diagnostic applies Chen's MIRI settings to a NIRCam frame. The report lists two untested candidates, the simultaneous F444W band and its 512 pixel cutout.

Exposure-scaled values of 25.7 AB at H and 25.4 AB at K are unachieved estimates, obtained by scaling the published limit to 1632 and 816 s; the same stacks deliver 3.7 and 2.0 mag less. Depth here is set by confusion rather than exposure. At B the pixel scatter is twenty-two times the propagated photon noise, and H has 2.7 times B's exposure with a shallower limit because its field is noisier.

Chen, Kargaltsev, et al. (2026) report faint counterparts near B and K and a 19.7 mag F212N source near H's X-ray position, beyond these limits.

## 5. Future research

A native-frame DOLPHOT reduction that passes the pre-registered depth gate would give limits at the three positions from the same exposures and show whether the white-dwarf grid is within reach. It could also trace the unattributed 0.94 mag through the two untested candidates.

## Acknowledgements and disclosure

**AI assistance disclosure:** drafting, number tracing, citation verification, and table preparation for this note were performed with substantial assistance from a large language model (Claude, Anthropic), under the author's direction; the author reviewed and takes full responsibility for all claims, numbers, and references.

## References

Bergeron, P., Wesemael, F., & Beauchamp, A. 1995, PASP, 107, 1047, doi:10.1086/133661

Chen, S., Hare, J., Kargaltsev, O., et al. 2026, ApJ, 1001, 127, doi:10.3847/1538-4357/ae5242, arXiv:2511.20945

Chen, S., Kargaltsev, O., Hare, J., et al. 2026, arXiv:2610.30604

Colom i Bernadich, M., Dai, S., Abbate, F., et al. 2026, arXiv:2603.21845

Dolphin, A. 2016, DOLPHOT, ascl:1608.013
