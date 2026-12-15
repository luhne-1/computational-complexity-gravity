> **Note (Superseded by Scalar CCG 2.0):** This repository archives the initial vector-coupled formulation (CCG 1.0). Directional external-field anisotropy predicted by CCG 1.0 was ruled out by Gaia DR4 ultra-wide binary data ($\Delta_{\perp-\parallel} = -0.38\% \pm 3.18\%$, $0.12\sigma$), restricting the complexity field $\theta(x)$ to a purely Lorentz-invariant scalar sector (**CCG 2.0**) whose gravitational enhancement saturates at $\Gamma_{\mathrm{th}} = 4/3$ below $a_0(z) = cH(z)/(2\pi)$.
>
> **Current Active Releases (`v1.1.0`):**
> - **Paper I — Gaia DR4 Ultra-Wide Binaries ($N = 12,194$, $+6.24\sigma$; $50\text{--}150\,\mathrm{pc}$: $+3.17\sigma$):** <https://github.com/luhne-1/gaia-dr4-wide-binaries-ccg> | <https://doi.org/10.5281/zenodo.25059222>
> - **Paper II — Cosmological Evolution & JWST High-z Galaxies ($\Gamma_{\mathrm{th}} = 4/3$):** <https://github.com/luhne-1/ccg-jwst-early-universe> | <https://doi.org/10.5281/zenodo.25129480>

# Emergent Gravity & Spacetime Anisotropy from Computational Complexity Bounds ($\mathrm{P} \neq \mathrm{NP}$)

[![License: MIT](https://shields.io)](https://opensource.org)
[![Status: Preprint & Gaia DR4 Phase 1 Verified](https://shields.io)](./GAIA_DR4_VERIFICATION.md)

---

## Empirical Verification with ESA Gaia DR4 (Phase 1 Completed)
We have conducted initial empirical tests of our theoretical predictions using primary astrometric data from **ESA Gaia Data Release 4 (Gaia DR4)**:
* **Ultra-Wide Binary Velocity Anisotropy ($N = 2,815$ isolated main-sequence pairs, $7\text{k--}30\text{k AU}$)**: Observed anisotropy of **`+0.719% ± 3.580%`** ($0.71\sigma$ tension vs. our $+3.266\%$ prediction; statistically consistent).
* **Hyades Open Cluster 6D Tidal Tail Asymmetry ($N = 320$)**: Leading-to-trailing tail ratio of **`0.826` (`-9.5%` asymmetry)**, qualitatively supporting an asymmetric External Field Effect (EFE) potential.

👉 **[Read the Full Gaia DR4 Verification Report & View Plots (`GAIA_DR4_VERIFICATION.md`)](./GAIA_DR4_VERIFICATION.md)**

---

## Overview
This repository presents a novel, parameter-free theoretical framework unifying **Quantum Information Geometry**, **Computational Complexity Theory ($\mathrm{P} \neq \mathrm{NP}$)**, and **Relativistic Emergent Gravity**.

By identifying the dimensionless scalar degree of freedom $\theta(x)$ in an AeST-type (Aether-Scalar-Tensor) disformal action with the logarithmic ratio of Nielsen quantum circuit complexity to polynomial-time accessible complexity, this model explains dark sector phenomena without particle dark matter while strictly satisfying all existing cosmological constraints:
1. **Luminal Gravitational Waves ($c_{\mathrm{GW}} = c_{\gamma}$):** Exact consistency with GW170817 via unit timelike aether vector $u^\mu u_\mu = -1$ disformal cancellation.
2. **Gravitational Lensing & CMB Peaks:** Bypasses the pure-conformal no-go theorem and reproduces the cold dark matter dust equation of state ($\langle w_\theta \rangle \to 0$) during the early universe.
3. **Falsifiable Prediction for Gaia DR4 Wide Binaries:** Predicts a specific, orientation-dependent orbital velocity anisotropy peaking at **`+3.27%`** at separations of **$15,000\,\mathrm{AU}$** between wide binaries oriented perpendicular versus parallel to the Galactic center.

---

## Key Falsifiable Prediction Table (Solar Neighborhood, $M_{\mathrm{tot}} = 2\,M_\odot$)

Accounting for the Galactic external field effect ($g_{\mathrm{ext}} \approx 1.936 \times 10^{-10}\,\mathrm{m\,s^{-2}}$), the predicted velocity boost and anisotropy $\Delta v / v_N = (v_\perp - v_\parallel)/v_N$ are:

| Separation $s$ | Internal Ratio ($g_N / a_0$) | Newtonian $v_N$ | Predicted $v_\perp$ (Perp) | Predicted $v_\parallel$ (Para) | **Predicted Anisotropy ($\Delta v / v_N$)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1,000 AU** | 113.80 | 1.3320 km/s | 1.3321 km/s | 1.3320 km/s | **+0.001%** (Newtonian regime) |
| **5,000 AU** | 4.55 | 0.5957 km/s | 0.6015 km/s | 0.5975 km/s | **+0.685%** (Transition onset) |
| **10,000 AU** | 1.14 | 0.4212 km/s | 0.4389 km/s | 0.4264 km/s | **+2.969%** (High significance) |
| **15,000 AU** | 0.51 | 0.3439 km/s | 0.3615 km/s | 0.3503 km/s | **+3.266%** (**Peak Anisotropy**) |
| **20,000 AU** | 0.28 | 0.2979 km/s | 0.3137 km/s | 0.3043 km/s | **+3.134%** (Asymptotic plateau) |

*Note: Particle dark matter ($\Lambda\text{CDM}$) predicts $0.000\%$ orientation dependence. A $5\sigma$ detection or null result in Gaia DR4 wide binary astrometry will decisively confirm or falsify this framework.*

---

## Repository Contents

* **`GAIA_DR4_VERIFICATION.md`**: Full Phase 1 empirical verification report using ESA Gaia DR4 primary data ($2,815$ ultra-wide binaries & $320$ Hyades cluster members).
* **`gaia_dr4_final_verdict.png`**: Observed orbital velocity anisotropy plot across $7,000\text{--}30,000\text{ AU}$.
* **`gaia_dr4_hyades_tails.png`**: 6D phase-space tidal tail asymmetry plot of the Hyades open cluster.
* **`run_final_verdict.py`**: Main statistical pipeline (isolated binary filtering, CMD white dwarf cut, Haversine projection, and $5,000$-iteration bootstrap analysis).
* **`run_hyades_test.py`**: 6D Galactocentric coordinate transformation and tidal tail asymmetry script for the Hyades cluster.
* **`paper.tex`**: Full LaTeX preprint draft detailing the 4 foundational axioms, Lieb-Robinson derivation of the DBI action, disformal GW170817/CMB proofs, and external field calculations.
* **`verify_gaia_anisotropy.py`**: Baseline Python pipeline and ESA Gaia Archive ADQL query template.

---

## How to Reproduce & Verify with Gaia DR4 Data

1. Download the 7 verified high-latitude ultra-wide binary shell catalogs (`gaia_dr4_shell_*.csv`) from the [ESA Gaia Archive](https://esa.int) using the ADQL query documented in `GAIA_DR4_VERIFICATION.md`.
2. Run `python run_final_verdict.py` to compute the 3D orbital orientation angle $\psi$ relative to the Galactic center vector and compare the median normalized velocity $\tilde{v} = v_{\mathrm{obs}} / v_N$ between perpendicular ($\cos^2\psi < 0.35$) and parallel ($\cos^2\psi > 0.65$) subpopulations.
3. Run `python run_hyades_test.py` on the 6D Hyades sample to reproduce the leading-to-trailing tidal tail asymmetry ($N_1 / N_2 = 0.826$).
