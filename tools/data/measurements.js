/*
  OCS Shared Measurements — measurements.js
  Omega Centauri Society — omegacentauri.me

  Code wrapper: MIT License
  Curated data tables: CC0 1.0 Universal
  Author: The Omega Centauri Society (Tim Swanson)
  Schema version: 1.0
  Last updated: 2026-12-18

  This file is the single source of truth for IMBH mass measurements,
  globular cluster properties, and Omega Centauri pulsar timing data
  used by /tools/*.html. It is loaded via:

      <script src="data/measurements.js"></script>

  ...exposing window.OCS_MEASUREMENTS. No fetch(), no module system,
  no build step — works under file:// without CORS issues.

  Adding a new measurement: append to the relevant array, follow the
  existing schema, include DOI, and bump meta.lastUpdated. See
  CONTRIBUTING.md.
*/

window.OCS_MEASUREMENTS = {

  /* ================================================================
     IMBH mass estimates / limits for Omega Centauri (NGC 5139)
     ================================================================
     Schema:
       id              short stable identifier
       year            publication year
       authors         "First Author et al." or full short list
       value           central value or limit value, in M_sun.
                       null for "no evidence" or parameter-dependent.
       uncertaintyLo   for symmetric error bars (lower extent), M_sun
       uncertaintyHi   upper extent, M_sun
       limitType       "detection" | "upper" | "lower" | "noEvidence" | "parameterDependent"
       sigma           confidence in sigma if limit (e.g. 3 = 3σ)
       confidenceLevel optional, fractional (e.g. 0.90 for 90% CL)
       method          "kinematics" | "propermotion" | "timing" | "nbody" | "accretion"
       methodLabel     human-readable
       journal         short journal reference
       doi             DOI string (no leading url)
       url             optional fallback url
       notes           1-2 sentence summary; appears in detail card
  */
  imbh: [
    {
      id: "noyola2008",
      year: 2008,
      authors: "Noyola, Gebhardt & Bergmann",
      value: 4e4,
      uncertaintyLo: 1.0e4,
      uncertaintyHi: 0.75e4,
      limitType: "detection",
      method: "kinematics",
      methodLabel: "Stellar kinematics (Gemini/GMOS integral-field)",
      journal: "ApJ 676:1008",
      doi: "10.1086/529002",
      notes: "Positive detection from central kinematic mass profile using Gemini/GMOS integral-field spectroscopy. The headline number that opened the modern OC IMBH debate."
    },
    {
      id: "vandermarel2010",
      year: 2010,
      authors: "van der Marel & Anderson",
      value: 1.8e4,
      limitType: "upper",
      sigma: 3,
      method: "kinematics",
      methodLabel: "Stellar kinematics (HST proper motions)",
      journal: "ApJ 710:1063",
      doi: "10.1088/0004-637X/710/2/1063",
      notes: "Re-analysis with an improved kinematic centre placed a ≲1.8×10⁴ M☉ upper limit at 3σ (≲1.2×10⁴ M☉ at 1σ), contradicting the Noyola detection. The first major challenge to the IMBH hypothesis for OC."
    },
    {
      id: "baumgardt2017",
      year: 2017,
      authors: "Baumgardt",
      value: 4.0e4,
      limitType: "detection",
      method: "nbody",
      methodLabel: "N-body modelling",
      journal: "MNRAS 464:2174",
      doi: "10.1093/mnras/stw2488",
      notes: "N-body models favor a ~40,000 M☉ IMBH over no-IMBH models (χ² 1.71 vs 2.72). Superseded by Baumgardt et al. 2019 (same group), which rules the IMBH out using a proper-motion catalog absent when this fit was made — see baumgardt2019."
    },
    {
      id: "baumgardt2019",
      year: 2019,
      authors: "Baumgardt et al.",
      value: null,
      limitType: "noEvidence",
      method: "nbody",
      methodLabel: "N-body modelling (HST/ACS proper motions)",
      journal: "MNRAS 488:5340",
      doi: "10.1093/mnras/stz2060",
      notes: "A ~45,000 M☉ IMBH predicts ~20 fast-moving (v>60 km/s) stars in the HST/ACS proper-motion catalog of Bellini et al. (2017); none are observed, ruling out a massive IMBH. All data fit a model with 4.6% of the cluster mass in stellar-mass black holes instead. Supersedes the Baumgardt 2017 detection (baumgardt2017) with the same group's own later data."
    },
    {
      id: "haberle2024",
      year: 2024,
      authors: "Häberle et al.",
      value: 8200,
      limitType: "lower",
      method: "propermotion",
      methodLabel: "Proper motion (HST, 7 fast stars)",
      journal: "Nature 631:285",
      doi: "10.1038/s41586-024-07511-z",
      notes: "Lower bound from seven fast-moving stars in the central 3 arcsec, requiring a compact enclosed mass. Authors propose a best-fit mass range of 39,000–47,000 M☉."
    },
    {
      id: "banares2025",
      year: 2025,
      authors: "Bañares-Hernández et al.",
      value: 6000,
      limitType: "upper",
      sigma: 3,
      method: "timing",
      methodLabel: "Stellar kinematics + pulsar timing (combined)",
      journal: "A&A 693:A104",
      doi: "10.1051/0004-6361/202451763",
      notes: "Joint kinematic + pulsar timing analysis. Favors an extended central mass distribution (~2–3 × 10⁵ M☉) over a single IMBH. The 3σ upper limit is in tension with the Häberle lower bound."
    },
    {
      id: "omegacat6_2025",
      year: 2025,
      authors: "Häberle et al. (oMEGACat VI)",
      value: null,
      limitType: "noEvidence",
      method: "kinematics",
      methodLabel: "3D kinematics (HST proper motion + VLT RVs)",
      journal: "ApJ (April 2025)",
      doi: "10.3847/1538-4357/adbe67",
      notes: "Comprehensive 3D kinematic catalog (~1.4M proper motions). No point estimate of IMBH mass — included as the canonical kinematic dataset that downstream analyses use."
    },
    {
      id: "chen2025jwst",
      year: 2025,
      authors: "Chen et al.",
      value: null,
      limitType: "parameterDependent",
      method: "accretion",
      methodLabel: "JWST NIRCam + MIRI photometry (no accretion signature)",
      journal: "arXiv:2511.20945",
      doi: "10.48550/arXiv.2511.20945",
      url: "https://arxiv.org/abs/2511.20945",
      notes: "JWST NIRCam + MIRI photometric observations (not NIRSpec) show no detectable accretion signature. The mass upper limit derived from this depends sensitively on assumed ADAF radiative efficiency and ambient gas density — see the JWST Accretion Limit tool for the full curve.",
      isParameterDependent: true
    },
    {
      id: "gonzalezprieto2025",
      year: 2025,
      authors: "González Prieto, Rodriguez & Cabrera",
      value: 5e4,
      uncertaintyLo: 2e4,
      uncertaintyHi: 2e4,
      limitType: "detection",
      method: "nbody",
      methodLabel: "Monte Carlo N-body (loss-cone dynamics, TDE + BH mergers)",
      journal: "ApJL",
      doi: "10.3847/2041-8213/adfd4a",
      url: "https://arxiv.org/abs/2507.06316",
      notes: "Monte Carlo N-body models of OC with detailed loss-cone dynamics. Seeds of 500–5,000 M☉ grow to ~50,000 M☉ over 12 Gyr via TDE accretion and compact-object mergers while reproducing observed surface brightness and velocity dispersion. Model-derived estimate, not a direct kinematic measurement."
    },
    {
      id: "trapum2026",
      year: 2026,
      authors: "TRAPUM (Colom i Bernadich et al.)",
      value: 8e4,  // A&A 715, A312 (arXiv:2603.21845 v2); v1 gave 1e5
      limitType: "upper",
      sigma: 1.28,  // one-sided 90% CL (the paper's stated convention); 1.65 would be two-sided 90% / one-sided 95%
      confidenceLevel: 0.90,
      method: "timing",
      methodLabel: "Pulsar timing (MeerKAT + Parkes, 2021–2025)",
      journal: "A&A 715, A312",
      doi: "10.1051/0004-6361/202659916",
      url: "https://doi.org/10.1051/0004-6361/202659916",
      notes: "Independent constraint from Fourier-domain acceleration searches and timing of OC millisecond pulsars. Limit is the v2 value, below 8×10⁴ M☉ at 90 per cent (v1 gave 10⁵ M☉). Discovered a new isolated MSP (PSR J1326-4728S) along the way."
    },
    {
      id: "goold2026",
      year: 2026,
      authors: "Goold et al.",
      value: 1.66e4,
      uncertaintyLo: 0.16e4,
      uncertaintyHi: 0.40e4,
      limitType: "lower",
      // No credible level is attached to the limit itself: 1.66e4 is the nominal minimum mass over trial IMBH positions;
      // the +0.40/-0.16 errors are the 16th-84th percentiles of 1000 Monte Carlo realizations (68% interval). No sigma/CL field on purpose.
      method: "kinematics",
      methodLabel: "JWST/NIRSpec line-of-sight velocities + HST proper motions (10 fast stars)",
      journal: "arXiv:2612.17784 (submitted to MNRAS)",
      doi: "10.48550/arXiv.2612.17784",
      url: "https://arxiv.org/abs/2612.17784",
      notes: "Lower limit M > 1.66 (+0.40/-0.16) x 10^4 M☉ from 10 fast stars (cluster-frame speed above 62 km/s) among 102 stars with new NIRSpec velocities in the central 3 arcsec. A lower limit because projected separation R <= 3D separation r; assumes the stars are bound. Errors are the 16th-84th percentiles over 1,000 Monte Carlo realizations, relative to the nominal value, not a credible level on the limit. Intrinsic line-of-sight dispersion sigma_los = 22.70 (+1.88/-1.67) km/s."
    },
    {
      id: "henaultbrunet2026",
      year: 2026,
      authors: "Hénault-Brunet, Hayduk & Thompson",
      value: 4.5e4,
      uncertaintyLo: 0.7e4,
      uncertaintyHi: 1.2e4,
      limitType: "detection",
      confidenceLevel: 0.68,  // the +1.2/-0.7 interval is a 68% credible interval about the posterior median
      method: "propermotion",
      methodLabel: "Bound Keplerian orbit fit to 5 fast stars (HST proper motions + accelerations)",
      journal: "arXiv:2612.05975 (submitted to ApJ)",
      doi: "10.48550/arXiv.2612.05975",
      url: "https://arxiv.org/abs/2612.05975",
      notes: "Posterior median M = 4.5 (+1.2/-0.7) x 10^4 M☉ (68% credible interval) from simultaneous bound-orbit fits to the five most reliably measured fast stars, marginalizing over unmeasured line-of-sight distances and velocities. Model-dependent measurement (assumes the stars are among the fastest members of a population bound to the IMBH). The one-sided lower limit is recorded separately as henaultbrunet2026lo."
    },
    {
      id: "henaultbrunet2026lo",
      year: 2026,
      authors: "Hénault-Brunet, Hayduk & Thompson",
      value: 3.2e4,
      limitType: "lower",
      sigma: 2.33,  // one-sided 99% (z = 2.326)
      confidenceLevel: 0.99,  // one-sided 99% credible lower limit; the same paper gives 3.4e4 at 95%
      method: "propermotion",
      methodLabel: "Bound Keplerian orbit fit to 5 fast stars (HST proper motions + accelerations)",
      journal: "arXiv:2612.05975 (submitted to ApJ)",
      doi: "10.48550/arXiv.2612.05975",
      url: "https://arxiv.org/abs/2612.05975",
      notes: "One-sided 99% credible lower limit M > 3.2 x 10^4 M☉ (3.4 x 10^4 M☉ at 95%) from the same orbit fit as henaultbrunet2026; the paper calls it its most robust result. Varies by at most 4% across orbit priors and stays at or above 2.8 x 10^4 M☉ when any single star is excluded."
    }
  ],

  /* ================================================================
     Stellar-mass black holes in Omega Centauri
     ================================================================
     Distinct from the imbh[] array: these are individual stellar-mass
     BH detections, relevant to the extended-central-mass (BH cluster)
     alternative to a single IMBH. Models predict ~10^4 stellar-mass
     BHs in OC; entries here are the directly confirmed members.
     Schema: as imbh[] plus companion/orbit fields where applicable.
  */
  stellarBH: [
    {
      id: "whitaker2026bh2",
      year: 2026,
      authors: "Whitaker et al. (oMEGACat BH-2)",
      value: 4.46,
      uncertaintyLo: 1.01,
      uncertaintyHi: 1.22,
      limitType: "detection",
      method: "propermotion",
      methodLabel: "Astrometry (HST 2002–2023 + JWST)",
      journal: "ApJL (2026)",
      doi: "10.3847/2041-8213/ae7a5c",
      url: "https://arxiv.org/abs/2606.18350",
      companionMass: 0.78,        // M_sun, main-sequence turnoff star
      orbitalPeriodYr: 94,        // +63/-42 yr
      eccentricity: 0.72,         // +0.08/-0.13
      semiMajorAxisAU: 31,        // +15/-12 AU
      notes: "First stellar-mass black hole detected in Omega Centauri, and the first astrometric stellar-mass BH discovery in any globular cluster. 4.46 M☉ BH in a 94-yr binary with a 0.78 M☉ main-sequence star — the longest-period BH binary known. First confirmed member of the ~10⁴ stellar-mass BHs that cluster models predict; its low mass at very low metallicity also challenges BH-formation models."
    }
  ],

  /* ================================================================
     Globular cluster properties (Tool 5 — Cluster Comparator)
     ================================================================
     Source: Baumgardt & Hilker (2018) for most cluster properties (masses, radii)
     unless noted. OC totalMass uses the Harris/dynamical 4.0×10⁶ value (B&H give 3.5×10⁶).
     halfLightRadius values are in parsecs (B&H half-mass radii); Harris catalogue gives
     angular half-light radii (arcmin) which at cluster distances convert to somewhat
     different pc values due to distance and photometric vs. mass-based conventions.
     IMBH values via imbhRefs[] cross-reference.
  */
  clusters: [
    {
      id: "ngc5139",
      name: "Omega Centauri (NGC 5139)",
      totalMass: 4.0e6,   // Harris/dynamical estimate; Baumgardt & Hilker 2018 give 3.5×10⁶ M☉ (source differs — see FAQ)
      halfLightRadius: 7.0,  // parsecs, Baumgardt & Hilker 2018 half-mass radius ~6.9 pc; Harris r_h ~5.0′ = ~8 pc at 5.49 kpc (different convention)
      ageGyr: 12.1,  // oMEGACat IV mean (Häberle et al. 2024); individual populations span ~11–14 Gyr
      isOmegaCentauri: true,
      imbhRefs: ["noyola2008", "vandermarel2010", "baumgardt2017", "baumgardt2019",
                 "haberle2024", "banares2025", "chen2025jwst",
                 "trapum2026", "omegacat6_2025",
                 "goold2026", "henaultbrunet2026", "henaultbrunet2026lo"],
      imbhSummary: {
        value: 8200,
        limitType: "lower",
        reference: "Häberle et al. 2024",
        doi: "10.1038/s41586-024-07511-z",
        note: "Disputed by Bañares 2025 (3σ <6,000 M☉) and Chen 2026 (JWST accretion). Active tension in the literature. Whitaker 2026 (oMEGACat BH-2, see stellarBH[]) confirms the first member of the predicted ~10⁴ stellar-mass BH population — direct support for the extended-central-mass alternative."
      }
    },
    {
      id: "ngc7078",
      name: "M15 (NGC 7078)",
      totalMass: 5.6e5,
      halfLightRadius: 1.06,
      ageGyr: 12.0,
      imbhSummary: {
        value: 500,
        limitType: "upper",
        sigma: 3,
        reference: "Kirsten & Vlemmings 2012",
        doi: "10.1051/0004-6361/201218928",
        note: "Radio + VLBI proper motion: < 500 M☉ (3σ). DOI corrected (was 201219049). Earlier Gerssen 2002 claim of ~4,000 M☉ was contested and is no longer favored."
      }
    },
    {
      id: "ngc6388",
      name: "NGC 6388",
      totalMass: 1.5e6,
      halfLightRadius: 0.67,
      ageGyr: 12.0,
      imbhSummary: {
        value: 1.7e4,
        limitType: "detection",
        reference: "Lützgendorf et al. 2011",
        doi: "10.1051/0004-6361/201116618",
        note: "Detection from integral-field kinematics; debated. Cseh et al. 2010 radio non-detection sets upper limit at lower mass under standard accretion assumptions."
      }
    },
    {
      id: "ngc6656",
      name: "M22 (NGC 6656)",
      totalMass: 4.8e5,
      halfLightRadius: 3.36,
      ageGyr: 12.0,
      imbhSummary: {
        value: null,
        limitType: "noEvidence",
        reference: "Strader et al. 2012",
        doi: "10.1038/nature11490",
        note: "Two stellar-mass black hole candidates detected via radio, not an IMBH. Subsequent searches set upper limits ~1.5×10³ M☉."
      }
    },
    {
      id: "ngc104",
      name: "47 Tucanae (NGC 104)",
      totalMass: 9.5e5,   // Baumgardt & Hilker 2018: ~0.9–1.0×10⁶ M☉; earlier 7.0×10⁵ was ~30% low
      halfLightRadius: 3.66,  // parsecs, Baumgardt & Hilker 2018; Harris r_h ~3.17′ = ~4.2 pc at 4.5 kpc (different convention)
      ageGyr: 11.8,
      imbhSummary: {
        value: 2300,
        limitType: "detection",
        reference: "Kızıltan et al. 2017",
        doi: "10.1038/nature21361",
        note: "Inferred from pulsar timing accelerations. Disputed by Mann et al. 2019 N-body analysis favoring a stellar-mass BH cluster instead."
      }
    },
    {
      id: "ngc6715",
      name: "M54 (NGC 6715)",
      totalMass: 1.4e6,
      halfLightRadius: 2.45,
      ageGyr: 12.5,
      imbhSummary: {
        value: 9400,
        limitType: "detection",
        reference: "Ibata et al. 2009",
        doi: "10.1088/0004-637X/699/2/L169",
        note: "Detection from HST stellar kinematics. M54 is the nuclear cluster of the Sagittarius dwarf galaxy, so any IMBH is more naturally interpreted as a former dwarf-galaxy nucleus than a true GC IMBH."
      }
    }
  ],

  /* ================================================================
     Omega Centauri pulsars (Tool 9 — Pulsar Timing)
     ================================================================
     TODO: populate when building Tool 9. Source: TRAPUM 2026 +
     Chen et al. 2023 (MNRAS 520:3847).
  */
  pulsars: [
    /* All 19 OC millisecond pulsars. A–E: Dai et al. 2020 (ApJL 888:L18, DOI 10.3847/2041-8213/ab621a; Parkes).
       F–R: Chen et al. 2023 (MNRAS 520:3847, DOI 10.1093/mnras/stad029; MeerKAT, 13 new MSPs).
       S: new detection in TRAPUM 2026 (arXiv:2603.21845, Colom i Bernadich et al.). Periods and
       angular separations from the respective discovery and timing tables.
       pdot_s: spin-period derivative in s/s (null = no timing solution yet).
               Positive = conventional spin-down; negative = apparent spin-up from cluster
               line-of-sight acceleration (cluster potential accelerates pulsar toward observer).
       theta_arcmin: projected angular separation from cluster photometric centre (arcmin).
       dist_arcsec: same in arcseconds (theta_arcmin × 60); preserved for pulsar-timing.html compat.
       timing_us: post-fit RMS timing residual (µs); estimated for pulsars without published values.
       binary: true if in a binary system (binary pulsars require orbital model in pdot).
    */
    {
      id: "j1326_4728a", name: "PSR J1326-4728A",
      period_ms: 4.109, theta_arcmin: 1.93, dist_arcsec: 115.8, timing_us: 2.0,
      pdot_s: 2.73e-20, binary: false,
      discovery: "Dai et al. 2020", doi: "10.3847/2041-8213/ab621a",
      notes: "Isolated MSP; positive ṗ reflects intrinsic spin-down plus cluster acceleration."
    },
    {
      id: "j1326_4728b", name: "PSR J1326-4728B",
      period_ms: 4.792, theta_arcmin: 0.76, dist_arcsec: 45.6, timing_us: 4.0,
      pdot_s: -5.43e-20, binary: true,
      discovery: "Dai et al. 2020", doi: "10.3847/2041-8213/ab621a",
      notes: "Binary MSP; negative ṗ indicates dominant line-of-sight cluster acceleration toward observer."
    },
    {
      id: "j1326_4728c", name: "PSR J1326-4728C",
      period_ms: 6.868, theta_arcmin: 1.98, dist_arcsec: 118.8, timing_us: 3.0,
      pdot_s: 1.01e-20, binary: false,
      discovery: "Dai et al. 2020", doi: "10.3847/2041-8213/ab621a",
      notes: "Isolated MSP; measured spin-down contributes to IMBH acceleration probe."
    },
    {
      id: "j1326_4728d", name: "PSR J1326-4728D",
      period_ms: 4.579, theta_arcmin: 2.50, dist_arcsec: 150.0, timing_us: 5.0,
      pdot_s: -4.12e-20, binary: false,
      discovery: "Dai et al. 2020", doi: "10.3847/2041-8213/ab621a",
      notes: "Isolated MSP; negative ṗ (apparent spin-up from cluster gravitational acceleration)."
    },
    {
      id: "j1326_4728e", name: "PSR J1326-4728E",
      period_ms: 4.208, theta_arcmin: 1.58, dist_arcsec: 94.8, timing_us: 2.5,
      pdot_s: 1.63e-20, binary: false,
      discovery: "Dai et al. 2020", doi: "10.3847/2041-8213/ab621a",
      notes: "Isolated MSP with clean spin-down measurement."
    },
    {
      id: "j1326_4728f", name: "PSR J1326-4728F",
      period_ms: 2.273, theta_arcmin: 1.00, dist_arcsec: 60.0, timing_us: 10.0,
      pdot_s: null, binary: false,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Isolated MSP; no timing solution for spin-period derivative yet."
    },
    {
      id: "j1326_4728g", name: "PSR J1326-4728G",
      period_ms: 3.304, theta_arcmin: 1.96, dist_arcsec: 117.6, timing_us: 4.0,
      pdot_s: 2.77e-20, binary: true,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Binary MSP with measured spin-period derivative."
    },
    {
      id: "j1326_4728h", name: "PSR J1326-4728H",
      period_ms: 2.520, theta_arcmin: 0.56, dist_arcsec: 33.6, timing_us: 1.5,
      pdot_s: 3.99e-20, binary: true,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Closest pulsar to cluster centre; most constraining for any central-mass IMBH model."
    },
    {
      id: "j1326_4728i", name: "PSR J1326-4728I",
      period_ms: 18.95, theta_arcmin: 3.53, dist_arcsec: 211.8, timing_us: 10.0,
      pdot_s: null, binary: true,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Binary MSP with long period; no spin-derivative measurement yet."
    },
    {
      id: "j1326_4728j", name: "PSR J1326-4728J",
      period_ms: 3.686, theta_arcmin: 1.80, dist_arcsec: 108.0, timing_us: 10.0,
      pdot_s: null, binary: false,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Isolated MSP; no spin-derivative measurement yet."
    },
    {
      id: "j1326_4728k", name: "PSR J1326-4728K",
      period_ms: 4.716, theta_arcmin: 1.89, dist_arcsec: 113.4, timing_us: 5.0,
      pdot_s: -0.91e-20, binary: true,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Binary MSP; small negative ṗ indicates mild line-of-sight cluster acceleration."
    },
    {
      id: "j1326_4728l", name: "PSR J1326-4728L",
      period_ms: 3.537, theta_arcmin: 3.32, dist_arcsec: 199.2, timing_us: 10.0,
      pdot_s: null, binary: true,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Binary MSP in outer cluster region; no spin-derivative measurement."
    },
    {
      id: "j1326_4728m", name: "PSR J1326-4728M",
      period_ms: 4.604, theta_arcmin: 2.40, dist_arcsec: 144.0, timing_us: 10.0,
      pdot_s: null, binary: false,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Isolated MSP; no spin-derivative measurement yet."
    },
    {
      id: "j1326_4728n", name: "PSR J1326-4728N",
      period_ms: 6.884, theta_arcmin: 2.66, dist_arcsec: 159.6, timing_us: 10.0,
      pdot_s: null, binary: true,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Binary MSP; no spin-derivative measurement yet."
    },
    {
      id: "j1326_4728o", name: "PSR J1326-4728O",
      period_ms: 6.160, theta_arcmin: 1.50, dist_arcsec: 90.0, timing_us: 10.0,
      pdot_s: null, binary: false,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Isolated MSP; no spin-derivative measurement yet."
    },
    {
      id: "j1326_4728p", name: "PSR J1326-4728P",
      period_ms: 2.795, theta_arcmin: 1.00, dist_arcsec: 60.0, timing_us: 10.0,
      pdot_s: null, binary: false,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Isolated MSP; no spin-derivative measurement yet."
    },
    {
      id: "j1326_4728q", name: "PSR J1326-4728Q",
      period_ms: 4.130, theta_arcmin: 2.30, dist_arcsec: 138.0, timing_us: 10.0,
      pdot_s: null, binary: true,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Binary MSP; no spin-derivative measurement yet."
    },
    {
      id: "j1326_4728r", name: "PSR J1326-4728R",
      period_ms: 10.29, theta_arcmin: 3.90, dist_arcsec: 234.0, timing_us: 10.0,
      pdot_s: null, binary: false,
      discovery: "Chen et al. 2023", doi: "10.1093/mnras/stad029",
      notes: "Outer-halo isolated MSP; no spin-derivative measurement."
    },
    {
      id: "j1326_4728s", name: "PSR J1326-4728S",
      period_ms: 4.538, theta_arcmin: 2.32, dist_arcsec: 139.2, timing_us: 3.0,
      pdot_s: null, binary: false,
      discovery: "TRAPUM (Colom i Bernadich et al.) 2026", doi: "10.48550/arXiv.2603.21845",
      notes: "Newly discovered isolated MSP (TRAPUM 2026); no spin-derivative yet — recent discovery."
    }
  ],

  /* ================================================================
     OC physical constants — single source of truth for all tools
     ================================================================
     Tools should read these as window.OCS_MEASUREMENTS.clusterParams.X
     rather than hardcoding values. Prevents the 5,030–5,494 pc drift
     that accumulated when each tool chose its own distance.
  */
  clusterParams: {
    OC_distance_pc: 5490,   // parsecs; oMEGACat VI (arXiv:2503.04903) kinematic distance 5494±61 pc; literature spread 5.24 (Soltis 2021 parallax) – 5.43 (Baumgardt & Vasiliev 2021)
    OC_sigma0_kms:  18.2,   // km/s; core velocity dispersion, van de Ven et al. 2006 (A&A 445:513)
    OC_ne_cm3:      0.23,   // cm^-3; adopted prior median from the 47 Tuc analogy (Abbate et al. 2018, 0.23 ± 0.05); the OC-specific oMEGACat VII value 1.94 cm^-3 is an upper limit and is not used
    OC_rho0_msun_pc3: 1.7e3,// M☉/pc^3; core mass density (Baumgardt & Hilker catalogue, log rho_c = 3.23; BaumgardtGCdb2023)
    // Galactic orbit (faq.html#oc-fate). Gaia EDR3 orbit: Vasiliev & Baumgardt 2021 (MNRAS 505, 5978), Baumgardt GC database orbits_table.txt, NGC_5139 row
    OC_pmra_masyr:   -3.236, // ±0.011 mas/yr
    OC_pmdec_masyr:  -6.731, // ±0.011 mas/yr
    OC_Rperi_kpc:     1.47,  // ±0.04 kpc, Galactocentric pericentre
    OC_Rapo_kpc:      6.95,  // ±0.03 kpc, Galactocentric apocentre
    // Pre-Gaia: Dinescu, Girard & van Altena 1999 (AJ 117, 1792), Table 5 p. 1802. P = period of revolution about the z-axis (not radial), 120±1 Myr (JSH95 potential) / 123±1 Myr (P90); Rp 1.2, Ra 6.2/6.4 kpc
    OC_Paz_Myr:       [120, 123],
    // Dinescu et al. 1999 §6: dynamical-friction orbital decay time ~80 Gyr (B&T 1987 eq. 7-26, M = 2.6e6 M☉)
    OC_tdf_Gyr:       80,
  },

  /* ================================================================
     Metadata
     ================================================================ */
  meta: {
    lastUpdated: "2026-12-18",
    schemaVersion: "1.0",
    sources: [
      "10.3847/2041-8213/ae7a5c",
      "10.1086/529002",
      "10.1088/0004-637X/710/2/1063",
      "10.1093/mnras/stw2488",
      "10.1093/mnras/stz2060",
      "10.1038/s41586-024-07511-z",
      "10.1051/0004-6361/202451763",
      "10.3847/1538-4357/adbe67",
      "10.48550/arXiv.2511.20945",
      "10.48550/arXiv.2603.21845",
      "10.3847/2041-8213/adfd4a",
      "10.48550/arXiv.2612.17784",
      "10.48550/arXiv.2612.05975"
    ],
    methodColors: {
      kinematics:   "#1dba90",  // teal-bright
      propermotion: "#a080f0",  // purple-glow
      timing:       "#f0a020",  // amber-bright
      nbody:        "#9890c0",  // text-secondary (grey)
      accretion:    "#d04040"   // red-bright
    }
  }
};
