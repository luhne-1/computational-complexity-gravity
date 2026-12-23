# Bounded Scalar Computational Complexity Gravity (CCG 2.0)

**Official Zenodo DOIs:**
* **Paper I (Sub-Parsec / Gaia DR4, v1.1.0):** [10.5281/zenodo.25240680](https://doi.org/10.5281/zenodo.25240680)
* **Paper II (High-z / JWST, v1.1.0):** [10.5281/zenodo.25129480](https://doi.org/10.5281/zenodo.25129480)
* **Paper III (Unified Action & SPARC Halos, v1.2.0):** [10.5281/zenodo.25446297](https://doi.org/10.5281/zenodo.25446297)
* **Paper IV (Statistical Mechanics & Data Collapse, v1.3.0):** [10.5281/zenodo.25332628](https://doi.org/10.5281/zenodo.25332628)
* **Paper V (CMB Boltzmann Verification, v1.1.0):** [10.5281/zenodo.25436594](https://doi.org/10.5281/zenodo.25436594)
  
Central portal for the **Bounded Scalar Computational Complexity Gravity (CCG 2.0)** research pentalogy—an open-science theoretical and empirical framework exploring how a single relativistic disformal scalar-tensor action accounts for gravitational anomalies across sub-parsec, galactic, cluster, and cosmological scales without invoking non-baryonic dark matter particles.

---

## Core Theoretical Architecture

In **CCG 2.0**, the kinetic invariant of a dimensionless complexity scalar field $\theta(x)$ is decomposed along an irrotational unit timelike khronon vector $u^\mu$, branching dynamically into two complementary regimes:

1. **Quasi-Static Spatial-Gradient Regime ($Y > 0$, $\Gamma_{\mathrm{th}} = 4/3$):**
   Governed by the parameter-free transition function $\mu(z) = \frac{3 + 4z}{4(1 + z)}$ with $z = g_{\mathrm{bar}} / a_0$ and $a_0 = cH_0/(2\pi)$, local gravitational coupling saturates at an upper bound of $\Gamma_{\mathrm{th}} = 4/3$ for $g_{\mathrm{bar}} \ll a_0$, while recovering Newtonian gravity during Big Bang Nucleosynthesis (BBN) and Solar System tests ($c_{\mathrm{GW}} = c$).
2. **Temporal Oscillation Regime ($X > X_0$, Emergent Cored $\theta$-Halos):**
   Temporal oscillations condense into an irrotational, pressureless dust fluid ($w_\theta \to 0$, $c_s^2 \to 0$, $\rho_\theta \propto a^{-3}$) free of ghost instabilities. A small non-zero sound speed sets a finite Jeans scale $\lambda_J$ that suppresses central cusps, forming cored galactic halos and driving collisionless cluster dynamics.

---

## The CCG 2.0 pentalogy (Papers, Code & Official DOIs)

| Paper & Scale | Key Phenomenology & Empirical Results | Official Zenodo DOI | GitHub Repository |
| :--- | :--- | :---: | :---: |
| **Paper I (v1.1.0)**<br>*Sub-Parsec Scale* | **Gaia DR4 Ultra-Wide Binaries:**<br>Reproduces the $+12.90% \pm 2.07%$ ($+6.24\sigma$) orbital velocity boost below $a_0$ consistent with the $\Gamma_{\mathrm{th}} = 4/3$ saturation floor while ruling out vector anisotropies. | [10.5281/zenodo.25240680](https://doi.org/10.5281/zenodo.25240680) | [gaia-dr4-wide-binaries-ccg](https://github.com/luhne-1/gaia-dr4-wide-binaries-ccg) |
| **Paper II (v1.1.0)**<br>*High-$z$ Cosmology* | **JWST Early Galaxy Maturation:**<br>Demonstrates how bounded $\Gamma_{\mathrm{th}} = 4/3$ gravitational enhancement accelerates early structure collapse without violating BBN or CMB constraints. | [10.5281/zenodo.25129480](https://doi.org/10.5281/zenodo.25129480) | [ccg-jwst-early-universe](https://github.com/luhne-1/ccg-jwst-early-universe) |
| **Paper III (v1.2.0)**<br>*Unified Action & Galactic Halos* | **SPARC 175 Galaxies & Bullet Cluster:**<br>Unifies spatial-gradient saturation and dust condensation. Evaluated across 3,389 SPARC points (with fixed $\Gamma_{\mathrm{th}}, a_0, \Upsilon_{\mathrm{disk}}, \Upsilon_{\mathrm{bul}}$ and 2 fitted halo params/galaxy): global velocity RMSE drops from $58.62 \to 11.05\text{ km/s}$ with RAR scatter $\sigma = 0.1002\text{ dex}$. | [10.5281/zenodo.25446297](https://doi.org/10.5281/zenodo.25446297) | [ccg-unified-sparc-halos](https://github.com/luhne-1/ccg-unified-sparc-halos) 
| **Paper IV (v1.3.0)**<br>*Statistical Mechanics & Universality* | **First-Principles Origin & Data Collapse:**<br>Formulates $\mu_d(z)$ and $\mathcal{F}_{\mathrm{dust}}(X)$ from QNEC entanglement equilibrium, maximum-entropy qubit allocation ($\mathcal{Z}_d(z) = d + (d+1)z$), and Krylov spread complexity quantum speed limits in $D=d+1$, collapsing Gaia DR4 and SPARC data onto $\tilde{\eta}(\tilde{z}) = (1+\tilde{z})^{-1}$. | [10.5281/zenodo.25332628](https://doi.org/10.5281/zenodo.25332628) | [ccg-statistical-mechanics-universality](https://github.com/luhne-1/ccg-statistical-mechanics-universality) |
| **Paper V (v1.1.0)**<br>*Full-Sky CMB & Cosmology* | **Relativistic Boltzmann Audit (`CLASS`)**<br>Implements the unified action with $\Omega_{\mathrm{cdm}} = 0$ against *Planck* 2018 ($2 \le \ell \le 2508$). Reproduces full multi-peak $TT$/$EE$ spectra ($\chi^2/\mathrm{dof} = 0.975, \Delta\chi^2 = +1.14$ in 5-param MLE; $\Delta\chi^2 = -6.30$ zero-fit) and screens fifth forces ($< 10^{-26}$). | [10.5281/zenodo.25436594](https://doi.org/10.5281/zenodo.25436594) | [ccg2-cmb-boltzmann-paper5](https://github.com/luhne-1/ccg2-cmb-boltzmann-paper5) |
---

## Featured Empirical Verification (Paper III: SPARC 175 Galaxies)

![Unified CCG 2.0 SPARC 175-Galaxy Verification](https://raw.githubusercontent.com/luhne-1/ccg-unified-sparc-halos/main/paper3_sparc_unification.png)

* **Left:** Rotation curve decomposition of **NGC 3198** comparing pure Newtonian baryons ($\Gamma=1$), the bounded gradient boost alone ($\Gamma \le 4/3$), and the unified model combining local enhancement with the cored $\theta$-condensate halo.
* **Right:** Global **Radial Acceleration Relation (RAR)** across all **3,389 valid radial points** in the 175 SPARC galaxies (incorporating disk, gas, and 1,141 non-zero bulge measurements).

---

## Featured Universal Data Collapse (Paper IV: Theoretical & Empirical Master Curve)

![Full-Sky CMB Boltzmann Verification in CCG 2.0](https://raw.githubusercontent.com/luhne-1/ccg-statistical-mechanics-universality/main/paper4_universal_collapse.png)

* **Left (a):** Theoretical dimensional data collapse across $d = 1, 2, 3, 10, 100$ onto the single universal master curve $\tilde{\eta}(\tilde{z}) = (1+\tilde{z})^{-1}$.
* **Right (b):** Empirical data collapse in our $d = 3$ physical universe, showing both sub-parsec **Gaia DR4 ultra-wide binaries** (red square) and halo-subtracted **SPARC 175 galaxies** (navy circles, $N=3,389$) aligning along the exact same curve.

---

## Featured CMB Boltzmann Verification (Paper V: Planck 2018 Audit)

![Full-Sky CMB Boltzmann Verification in CCG 2.0](https://raw.githubusercontent.com/luhne-1/ccg2-cmb-boltzmann-paper5/main/paper5_cmb_mle_comparison_v1.1.0.png)

* **Top Panels:** Lensed CMB temperature ($\mathcal{D}_\ell^{TT}$) and $E$-mode polarization ($\mathcal{D}_\ell^{EE}$) spectra with $\Omega_{\mathrm{cdm}} = 0$ contrasted against *Planck* 2018 binned data ($N=83$), demonstrating full multi-peak acoustic alignment ($\chi^2 = 76.1, \Delta\chi^2 = +1.1$ vs. $\Lambda\mathrm{CDM}$).
* **Bottom Panels:** Temperature residuals ($\Delta\mathcal{D}_\ell^{TT}$) confirming zero low-$\ell$ ISW deficit under exact covariant gauge initialization, alongside the predicted linear matter power spectrum $P(k)$ at $z=0$.



---

## Quick Reproduction Guide

```bash
git clone https://github.com/luhne-1/ccg-unified-sparc-halos.git
cd ccg-unified-sparc-halos
pip install numpy pandas scipy matplotlib
python verify_paper3_sparc.py
```

## License

All code and documentation across this project are released under the **MIT License**.

## AI Assistance & Transparency Disclosure

This research series, including the theoretical formulations, LaTeX manuscripts, and Python/C verification pipelines, was developed through an iterative human–AI collaborative workflow using Large Language Models (LLMs). The human author conceived the core conceptual direction, guided the multi-scale verification strategy, and executed the data analysis pipelines, while AI tools assisted in mathematical derivation, CLASS Boltzmann code implementation, and manuscript drafting. All data, scripts, and reproduction pipelines are openly provided here for independent verification and exploration by the community.
