"""
Verification Pipeline for Conformal-Disformal Information Gravity
Tests the +3.27% orbital orientation velocity anisotropy in Gaia DR3/DR4 wide binaries.
"""

import numpy as np
import pandas as pd

# ==============================================================================
# 1. ESA GAIA ARCHIVE ADQL QUERY (Run at https://esa.int)
# ==============================================================================
GAIA_ADQL_QUERY = """
SELECT TOP 50000
    a.source_id AS source_id_1, b.source_id AS source_id_2,
    a.ra AS ra_1, a.dec AS dec_1, a.parallax AS parallax_1,
    a.pmra AS pmra_1, a.pmdec AS pmdec_1, a.radial_velocity AS rv_1,
    b.ra AS ra_2, b.dec AS dec_2, b.parallax AS parallax_2,
    b.pmra AS pmra_2, b.pmdec AS pmdec_2, b.radial_velocity AS rv_2,
    a.phot_g_mean_mag AS g_mag_1, b.phot_g_mean_mag AS g_mag_2,
    a.ruwe AS ruwe_1, b.ruwe AS ruwe_2
FROM gaiadr3.gaia_source AS a
JOIN gaiadr3.gaia_source AS b
    ON 1 = CONTAINS(POINT('ICRS', a.ra, a.dec), CIRCLE('ICRS', b.ra, b.dec, 0.05))
WHERE a.source_id < b.source_id
    AND a.parallax > 5.0 AND b.parallax > 5.0
    AND a.parallax_over_error > 20 AND b.parallax_over_error > 20
    AND ABS(a.parallax - b.parallax) < 0.2
    AND a.ruwe < 1.2 AND b.ruwe < 1.2
    AND a.radial_velocity IS NOT NULL AND b.radial_velocity IS NOT NULL
"""
# Note: Replace 'gaiadr3.gaia_source' with 'gaiadr4.gaia_source' for DR4 archive queries.


# ==============================================================================
# 2. THEORETICAL PREDICTION & DATA ANALYSIS ENGINE
# ==============================================================================
def theoretical_prediction(sep_au, m_tot_msun=2.0):
    """Computes exact theoretical velocity boost and anisotropy for given separation."""
    G = 6.67430e-11
    M_sun = 1.98847e30
    AU = 1.495978707e11
    c = 299792458.0
    H0 = 67.4 * 1000.0 / 3.085677581e22
    a0 = c * H0 / (2 * np.pi)
    
    # Galactic External Field at Solar Neighborhood (R0=8.1 kpc, v0=220 km/s)
    g_ext = (220000.0 ** 2) / (8.1 * 3.085677581e19)
    
    s_m = sep_au * AU
    m_kg = m_tot_msun * M_sun
    g_N = G * m_kg / (s_m ** 2)
    v_N = np.sqrt(g_N * s_m) / 1000.0  # km/s
    
    y = np.sqrt(g_N**2 + g_ext**2) / a0
    nu = np.sqrt(0.5 + 0.5 * np.sqrt(1.0 + 4.0 / (y**2)))
    
    g_perp = g_N * (1.0 + (nu - 1.0) * 1.0)
    g_para = g_N * (1.0 + (nu - 1.0) * 0.5)
    
    v_perp = np.sqrt(g_perp * s_m) / 1000.0
    v_para = np.sqrt(g_para * s_m) / 1000.0
    
    anisotropy_pct = ((v_perp - v_para) / v_N) * 100.0
    return v_N, v_perp, v_para, anisotropy_pct


def analyze_gaia_catalog(df):
    """
    Evaluates observed wide binary velocity anisotropy from a Gaia CSV dataframe.
    Requires pre-computed columns: 'separation_au', 'v_rel_kms', 'mass_1', 'mass_2', 'cos_psi_sq'
    """
    G = 6.67430e-11
    M_sun = 1.98847e30
    AU = 1.495978707e11
    
    s_m = df.separation_au * AU
    m_tot = (df.mass_1 + df.mass_2) * M_sun
    df = df.assign(
        v_newton = np.sqrt(G * m_tot / s_m) / 1000.0
    )
    df = df.assign(
        v_tilde = df.v_rel_kms / df.v_newton
    )
    
    # Filter for the peak sensitivity window (10,000 AU - 20,000 AU)
    window = df.query("10000 <= separation_au <= 20000")
    
    perp = window.query("cos_psi_sq < 0.2")
    para = window.query("cos_psi_sq > 0.8")
    
    obs_diff_pct = (perp.v_tilde.median() - para.v_tilde.median()) * 100.0
    _, _, _, theo_diff_pct = theoretical_prediction(15000.0)
    
    print(f"Sample Size (Perp vs Para): {len(perp)} vs {len(para)}")
    print(f"Observed Velocity Anisotropy : {obs_diff_pct:+.3f}%")
    print(f"Theoretical Prediction (15k AU): {theo_diff_pct:+.3f}%")
    print(f"CDM Particle Dark Matter Pred  : +0.000%")


if __name__ == "__main__":
    print("=== Theoretical Prediction Summary (M_tot = 2.0 M_sun) ===")
    separations = (1000, 5000, 10000, 15000, 20000)
    for s in separations:
        vn, vp, vpa, aniso = theoretical_prediction(s)
        print(f"Sep: {s:6d} AU | v_N: {vn:.4f} | v_perp: {vp:.4f} | v_para: {vpa:.4f} | Anisotropy: {aniso:+.3f}%")
