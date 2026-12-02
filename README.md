# Emergent Gravity & Spacetime Anisotropy from Computational Complexity Bounds ($\mathrm{P} \neq \mathrm{NP}$)

[![License: MIT](https://shields.io)](https://opensource.org)
[![Status: Preprint / Falsifiable Prediction](https://shields.io)]()

## Overview
This repository presents a novel, parameter-free theoretical framework unifying **Quantum Information Geometry**, **Computational Complexity Theory ($\mathrm{P} \neq \mathrm{NP}$)**, and **Relativistic Emergent Gravity**. 

By identifying the dimensionless scalar degree of freedom $\theta(x)$ in an AeST-type (Aether-Scalar-Tensor) disformal action with the logarithmic ratio of Nielsen quantum circuit complexity to polynomial-time accessible complexity, this model explains dark sector phenomena without particle dark matter while strictly satisfying all existing cosmological constraints:
1. **Luminal Gravitational Waves ($c_{\mathrm{GW}} = c_\gamma$):** Exact consistency with GW170817 via unit timelike aether vector $u^\mu$ disformal cancellation.
2. **Gravitational Lensing & CMB Peaks:** Bypasses the pure-conformal no-go theorem and reproduces the cold dark matter dust equation of state ($\langle w_\theta \rangle \to 0$) during the early universe.
3. **Falsifiable Prediction for Gaia DR4 Wide Binaries:** Predicts a specific, orientation-dependent orbital velocity anisotropy peaking at **$+3.27\%$** at separations of **$15,000\,\mathrm{AU}$** between wide binaries oriented perpendicular versus parallel to the Galactic Center.

---

## Key Falsifiable Prediction Table (Solar Neighborhood, $M_{\mathrm{tot}} = 2 M_\odot$)

Accounting for the Galactic external field effect ($g_{\mathrm{ext}} \approx 1.936 \times 10^{-10}\,\mathrm{m\,s^{-2}}$), the predicted velocity boost and anisotropy $\Delta v / v_N = (v_\perp - v_\parallel)/v_N$ are:

| Separation $s$ | Internal Ratio ($g_N / a_0$) | Newtonian $v_N$ | Predicted $v_\perp$ (Perp) | Predicted $v_\parallel$ (Para) | **Predicted Anisotropy ($\Delta v / v_N$)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1,000 AU** | 113.80 | 1.3320 km/s | 1.3321 km/s | 1.3320 km/s | **+0.001%** (Newtonian regime) |
| **5,000 AU** | 4.55 | 0.5957 km/s | 0.6015 km/s | 0.5975 km/s | **+0.685%** (Transition onset) |
| **10,000 AU** | 1.14 | 0.4212 km/s | 0.4389 km/s | 0.4264 km/s | **+2.969%** (High significance) |
| **15,000 AU** | 0.51 | 0.3439 km/s | 0.3615 km/s | 0.3503 km/s | **+3.266%** (**Peak Anisotropy**) |
| **20,000 AU** | 0.28 | 0.2979 km/s | 0.3137 km/s | 0.3043 km/s | **+3.134%** (Asymptotic plateau) |

*Note: Particle dark matter (CDM) predicts $0.000\%$ orientation dependence. A $\ge 5\sigma$ detection or null result in Gaia DR4 wide binary astrometry will decisively confirm or falsify this framework.*

---

## Repository Contents
* `paper.tex`: Full LaTeX preprint draft detailing the 4 foundational axioms, Lieb-Robinson derivation of the DBI action, disformal GW170817/CMB proofs, and external field calculations.
* `verify_gaia_anisotropy.py`: Ready-to-run Python pipeline and ESA Gaia Archive ADQL query to test the $+3.27\%$ anisotropy prediction against Gaia DR3/DR4 wide binary catalogs.

## How to Verify with Gaia DR4 Data
1. Query the [ESA Gaia Archive](https://esa.int) using the ADQL query provided in `verify_gaia_anisotropy.py`.
2. Run the Python analysis script to compute the 3D orbital orientation angle $\psi$ relative to the Galactic Center vector and compare the median normalized velocity $\tilde{v} = v_{\mathrm{rel}} / v_N$ between perpendicular ($\cos^2\psi < 0.2$) and parallel ($\cos^2\psi > 0.8$) subpopulations.

---

## 概要（日本語）
本リポジトリは、「時間と空間は量子もつれ情報ネットワークから創発するインターフェースである」という視点から、計算機科学の限界（$\mathrm{P} \neq \mathrm{NP}$）と一般相対性理論の修正（AeST型ディスフォーマル重力）を統合した理論モデルおよび検証用コードを公開するものです。
2026年12月公開の **Gaia DR4** 広角連星データを用いることで、ダークマター粒子仮説では説明できない「銀河中心に対する軌道傾斜角による **+3.27% の公転速度非等方性**」を即座に検証（または反証）することが可能です。
