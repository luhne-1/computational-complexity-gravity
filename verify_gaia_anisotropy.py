"""
Verification Pipeline for Phenomenological Emergent Gravity
Tests the +3.27% orbital orientation velocity anisotropy in Gaia DR4/DR3 wide binaries.
"""

import numpy as np
import pandas as pd

# ==============================================================================
# 1. ESA GAIA ARCHIVE ADQL QUERY & THEORETICAL ENGINE
# ==============================================================================
GAIA_ADQL_QUERY = """
SELECT TOP 100000
    a.source_id AS source_id_1, b.source_id AS source_id_2,
    a.ra AS ra_1, a.dec AS dec_1, a.parallax AS parallax_1, a.parallax_error AS parallax_err_1,
    a.pmra AS pmra_1, a.pmra_error AS pmra_err_1,
    a.pmdec AS pmdec_1, a.pmdec_error AS pmdec_err_1,
    a.phot_g_mean_mag AS g_mag_1, a.ruwe AS ruwe_1,
    b.ra AS ra_2, b.dec AS dec_2, b.parallax AS parallax_2, b.parallax_error AS parallax_err_2,
    b.pmra AS pmra_2, b.pmra_error AS pmra_err_2,
    b.pmdec AS pmdec_2, b.pmdec_error AS pmdec_err_2,
    b.phot_g_mean_mag AS g_mag_2, b.ruwe AS ruwe_2
FROM gaiadr4.gaia_source AS a
JOIN gaiadr4.gaia_source AS b
    ON 1 = CONTAINS(POINT('ICRS', a.ra, a.dec), CIRCLE('ICRS', b.ra, b.dec, 0.05))
WHERE a.source_id < b.source_id
    AND a.parallax > 5.0 AND b.parallax > 5.0
    AND a.parallax_over_error > 20.0 AND b.parallax_over_error > 20.0
    AND ABS(a.parallax - b.parallax) < 2.0 * SQRT(POWER(a.parallax_error, 2) + POWER(b.parallax_error, 2))
    AND SQRT(POWER(a.pmra - b.pmra, 2) + POWER(a.pmdec - b.pmdec, 2)) < 5.0
    AND a.ruwe < 1.2 AND b.ruwe < 1.2
"""

def theoretical_prediction(sep_au, m_tot_msun=2.0):
    G, M_sun, AU, c = 6.67430e-11, 1.98847e30, 1.495978707e11, 299792458.0
    H0 = 67.4 * 1000.0 / 3.085677581e22
    a0 = c * H0 / (2.0 * np.pi)
    g_ext = (220000.0 ** 2) / (8.1 * 3.085677581e19)
    s_m, m_kg = sep_au * AU, m_tot_msun * M_sun
    g_N = G * m_kg / (s_m ** 2)
    v_N = np.sqrt(g_N * s_m) / 1000.0
    y = np.sqrt(g_N**2 + g_ext**2) / a0
    nu = np.sqrt(0.5 + 0.5 * np.sqrt(1.0 + 4.0 / (y**2)))
    g_perp = g_N * (1.0 + (nu - 1.0) * 1.0)
    g_para = g_N * (1.0 + (nu - 1.0) * 0.5)
    v_perp = np.sqrt(g_perp * s_m) / 1000.0
    v_para = np.sqrt(g_para * s_m) / 1000.0
    return v_N, v_perp, v_para, ((v_perp - v_para) / v_N) * 100.0


# ==============================================================================
# 2. GAIA ASTROMETRIC PREPROCESSING & STATISTICAL TESTING
# ==============================================================================
def estimate_stellar_mass(g_mag, parallax_mas):
    dist_pc = 1000.0 / parallax_mas
    M_G = g_mag - 5.0 * np.log10(dist_pc) + 5.0
    mass = np.zeros_like(M_G, dtype=float)
    mass[M_G < 4.5] = 10.0 ** (0.085 * (4.83 - M_G[M_G < 4.5]))
    mass[(M_G >= 4.5) & (M_G < 8.5)] = 10.0 ** (0.068 * (4.83 - M_G[(M_G >= 4.5) & (M_G < 8.5)]))
    mass[M_G >= 8.5] = 10.0 ** (0.095 * (4.83 - M_G[M_G >= 8.5]) - 0.10)
    return np.clip(mass, 0.1, 3.0)

def icrs_to_galactic_vector(ra_deg, dec_deg):
    ra, dec = np.radians(ra_deg), np.radians(dec_deg)
    vec_eq = np.vstack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])
    R_gal = np.array([
        [-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
        [ 0.4941094278755837, -0.4448296299600112,  0.7469822444972189],
        [-0.8676661490190047, -0.1980763734312015,  0.4559837761750669]
    ])
    vec_gal = R_gal @ vec_eq
    return vec_gal[0], vec_gal[1], vec_gal[2]

def preprocess_gaia_raw_data(df):
    df = df.copy()
    dist_pc = 1000.0 / (0.5 * (df['parallax_1'] + df['parallax_2']))
    ra1, dec1, ra2, dec2 = np.radians(df['ra_1']), np.radians(df['dec_1']), np.radians(df['ra_2']), np.radians(df['dec_2'])
    sep_arcsec = np.degrees(np.sqrt(((ra2 - ra1) * np.cos(0.5 * (dec1 + dec2)))**2 + (dec2 - dec1)**2)) * 3600.0
    df['separation_au'] = sep_arcsec * dist_pc * (4.0 / np.pi)
    dpm_tot = np.sqrt((df['pmra_2'] - df['pmra_1'])**2 + (df['pmdec_2'] - df['pmdec_1'])**2)
    df['v_rel_kms'] = 4.74047 * dpm_tot * dist_pc / 1000.0 * np.sqrt(1.5)
    df['mass_1'] = estimate_stellar_mass(df['g_mag_1'].values, df['parallax_1'].values)
    df['mass_2'] = estimate_stellar_mass(df['g_mag_2'].values, df['parallax_2'].values)
    
    gx, gy, gz = icrs_to_galactic_vector((df['ra_1'] + df['ra_2']) * 0.5, (df['dec_1'] + df['dec_2']) * 0.5)
    gc_norm = np.sqrt((8100.0 - dist_pc * gx)**2 + (-dist_pc * gy)**2 + (-dist_pc * gz)**2)
    u_gc = np.vstack([(8100.0 - dist_pc * gx)/gc_norm, (-dist_pc * gy)/gc_norm, (-dist_pc * gz)/gc_norm])
    
    gx1, gy1, gz1 = icrs_to_galactic_vector(df['ra_1'].values, df['dec_1'].values)
    gx2, gy2, gz2 = icrs_to_galactic_vector(df['ra_2'].values, df['dec_2'].values)
    sep_vec = np.vstack([gx2 - gx1, gy2 - gy1, gz2 - gz1])
    u_sep = sep_vec / np.where(np.linalg.norm(sep_vec, axis=0) == 0, 1.0, np.linalg.norm(sep_vec, axis=0))
    df['cos_psi_sq'] = np.sum(u_gc * u_sep, axis=0) ** 2
    
    v_esc_kms = np.sqrt(2.0 * 6.67430e-11 * (df['mass_1'] + df['mass_2']) * 1.98847e30 / (df['separation_au'] * 1.495978707e11)) / 1000.0
    return df[df['v_rel_kms'] < 1.5 * v_esc_kms].copy()

def analyze_gaia_catalog(df_raw, n_bootstrap=2000):
    df = preprocess_gaia_raw_data(df_raw)
    df['v_newton'] = np.sqrt(6.67430e-11 * (df['mass_1'] + df['mass_2']) * 1.98847e30 / (df['separation_au'] * 1.495978707e11)) / 1000.0
    df['v_tilde'] = df['v_rel_kms'] / df['v_newton']
    window = df[(df['separation_au'] >= 10000.0) & (df['separation_au'] <= 20000.0)]
    perp = window[window['cos_psi_sq'] < 0.2]['v_tilde'].values
    para = window[window['cos_psi_sq'] > 0.8]['v_tilde'].values
    
    if len(perp) < 10 or len(para) < 10:
        return
    obs_diff_pct = (np.median(perp) - np.median(para)) * 100.0
    rng = np.random.default_rng(42)
    boot_diffs = [(np.median(rng.choice(perp, size=len(perp), replace=True)) - np.median(rng.choice(para, size=len(para), replace=True))) * 100.0 for _ in range(n_bootstrap)]
    err_pct = np.std(boot_diffs)
    sigma_from_cdm = obs_diff_pct / err_pct if err_pct > 0 else 0.0
    _, _, _, theo_diff_pct = theoretical_prediction(15000.0)
    
    print("\n=== Gaia Wide Binary Anisotropy Test Results (10,000 - 20,000 AU) ===")
    print(f"Observed Velocity Anisotropy   : {obs_diff_pct:+.3f}% +/- {err_pct:.3f}%")
    print(f"Deviation from CDM (0.000%)    : {sigma_from_cdm:+.2f} sigma")
    print(f"Theoretical Prediction (15k AU): {theo_diff_pct:+.3f}%")

if __name__ == "__main__":
    for s in (1000, 5000, 10000, 15000, 20000):
        vn, vp, vpa, aniso = theoretical_prediction(s)
        print(f"Sep: {s:6d} AU | v_N: {vn:.4f} | v_perp: {vp:.4f} | v_para: {vpa:.4f} | Anisotropy: {aniso:+.3f}%")
