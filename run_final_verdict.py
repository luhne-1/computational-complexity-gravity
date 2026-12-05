import glob
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("=== Loading Verified Gaia DR4 Ultra-Wide Binary Shells ===")
shell_files = sorted(glob.glob("gaia_dr4_shell_*.csv"))
if not shell_files:
    raise FileNotFoundError("gaia_dr4_shell_*.csv が見つかりません。")

df_list = []
for f in shell_files:
    temp = pd.read_csv(f)
    temp.columns = [c.lower() for c in temp.columns]
    print(f"Loaded {f}: {len(temp)} pairs")
    df_list.append(temp)

df = pd.concat(df_list, ignore_index=True)
df = df.drop_duplicates(subset=['source_id_1', 'source_id_2']).dropna(
    subset=['ra_1', 'dec_1', 'parallax_1', 'pmra_1', 'pmdec_1',
            'ra_2', 'dec_2', 'parallax_2', 'pmra_2', 'pmdec_2',
            'g_mag_1', 'g_mag_2']
).reset_index(drop=True)
print(f"Total unique ultra-wide candidate pairs merged: {len(df)}")

# 1. 三重星・星団コンタミネーション除去（同一の星が複数ペアに重複出現する多重星系を排除）
counts_1 = df['source_id_1'].value_counts()
counts_2 = df['source_id_2'].value_counts()
all_counts = counts_1.add(counts_2, fill_value=0)
clean_ids = set(all_counts[all_counts == 1].index)
df = df[df['source_id_1'].isin(clean_ids) & df['source_id_2'].isin(clean_ids)].reset_index(drop=True)
print(f"After strict isolated-binary filter (no triples/clusters): {len(df)}")

# 物理定数
G = 6.67430e-11
M_SUN = 1.98847e30
AU_M = 1.495978707e11
PC_TO_AU = 206264.806247
KMS_PER_MAS_YR = 0.0047404704635

# 2. ハバーサイン厳密角距離と逆分散加重距離
ra1, dec1 = np.radians(df.ra_1.values), np.radians(df.dec_1.values)
ra2, dec2 = np.radians(df.ra_2.values), np.radians(df.dec_2.values)

dra = ra1 - ra2
ddec = dec1 - dec2
a_hav = np.sin(ddec / 2.0)**2 + np.cos(dec1) * np.cos(dec2) * np.sin(dra / 2.0)**2
theta_rad = 2.0 * np.arcsin(np.sqrt(np.clip(a_hav, 0.0, 1.0)))

w1 = 1.0 / (df.parallax_err_1.values ** 2)
w2 = 1.0 / (df.parallax_err_2.values ** 2)
plx_w = (df.parallax_1.values * w1 + df.parallax_2.values * w2) / (w1 + w2)
dist_pc = 1000.0 / plx_w
sep_au = dist_pc * theta_rad * PC_TO_AU

# 3. 白色矮星（White Dwarf）除外フィルタ（主系列星のみを精密質量推定）
abs_mag1 = df.g_mag_1.values - 5.0 * np.log10(dist_pc) + 5.0
abs_mag2 = df.g_mag_2.values - 5.0 * np.log10(dist_pc) + 5.0
if 'bp_rp_1' in df.columns and 'bp_rp_2' in df.columns:
    is_ms1 = (abs_mag1 < (3.2 * df.bp_rp_1.values + 7.5)) | df.bp_rp_1.isna()
    is_ms2 = (abs_mag2 < (3.2 * df.bp_rp_2.values + 7.5)) | df.bp_rp_2.isna()
    ms_mask = is_ms1 & is_ms2
else:
    ms_mask = np.ones(len(df), dtype=bool)

# 4. 相対速度 v_rel と正規化速度 v_tilde
d_pmra = df.pmra_1.values - df.pmra_2.values
d_pmdec = df.pmdec_1.values - df.pmdec_2.values
d_pm = np.sqrt(d_pmra**2 + d_pmdec**2)
v_rel_kms = d_pm * dist_pc * KMS_PER_MAS_YR

sigma_dpm = np.sqrt(df.pmra_err_1.values**2 + df.pmra_err_2.values**2 +
                    df.pmdec_err_1.values**2 + df.pmdec_err_2.values**2)
sigma_v_kms = sigma_dpm * dist_pc * KMS_PER_MAS_YR

def estimate_mass(mg):
    m = np.where(mg < 8.5,
                 10.0 ** (0.075 * (4.67 - mg)),
                 10.0 ** (0.095 * (4.67 - mg) + 0.076))
    return np.clip(m, 0.08, 2.5)

m_tot_kg = (estimate_mass(abs_mag1) + estimate_mass(abs_mag2)) * M_SUN
s_m = sep_au * AU_M
v_newton_kms = np.where(s_m > 0, np.sqrt(G * m_tot_kg / np.where(s_m == 0, 1.0, s_m)) / 1000.0, 0.0)
v_tilde = np.where(v_newton_kms > 0, v_rel_kms / v_newton_kms, 999.0)

# 5. 銀河中心ベクトル投影 cos^2(psi)
gc_ra, gc_dec = np.radians(266.4051), np.radians(-28.9362)
gc_vec = np.array([np.cos(gc_dec)*np.cos(gc_ra), np.cos(gc_dec)*np.sin(gc_ra), np.sin(gc_dec)])

u1 = np.vstack([np.cos(dec1)*np.cos(ra1), np.cos(dec1)*np.sin(ra1), np.sin(dec1)]).T
u2 = np.vstack([np.cos(dec2)*np.cos(ra2), np.cos(dec2)*np.sin(ra2), np.sin(dec2)]).T
sep_vec = u1 - u2
sep_norm = np.linalg.norm(sep_vec, axis=1)
sep_unit = sep_vec / np.where(sep_norm[:, None] == 0, 1.0, sep_norm[:, None])
cos_psi_sq = (sep_unit @ gc_vec) ** 2

# 6. 最終純粋束縛フィルタ (v_tilde < 1.8 かつ 速度誤差が理論速度の 60% 未満)
is_bound = (
    ms_mask &
    (sep_au >= 7000.0) &
    (sep_au <= 30000.0) &
    (v_tilde < 1.8) &
    (sigma_v_kms < 0.60 * v_newton_kms)
)

clean_df = pd.DataFrame({
    'sep_au': sep_au[is_bound],
    'v_tilde': v_tilde[is_bound],
    'cos_psi_sq': cos_psi_sq[is_bound]
})
print(f"Final high-purity main-sequence bound ultra-wide binaries: {len(clean_df)}")

# 7. ターゲット領域 (10,000 - 20,000 AU) および全超広角領域 (7,000 - 30,000 AU) の最終統計検定
for label, s_min, s_max in [("Target Regime (10k - 20k AU)", 10000.0, 20000.0),
                            ("Full Ultra-Wide (7k - 30k AU)", 7000.0, 30000.0)]:
    sub = clean_df[(clean_df.sep_au >= s_min) & (clean_df.sep_au <= s_max)]
    perp = sub[sub.cos_psi_sq < 0.35].v_tilde.values
    para = sub[sub.cos_psi_sq > 0.65].v_tilde.values

    print("\n==========================================================")
    print(f"   FINAL VERDICT: {label}")
    print("==========================================================")
    if len(perp) >= 5 and len(para) >= 5:
        rng = np.random.default_rng(42)
        boot_diffs = [
            ((np.median(rng.choice(perp, len(perp), True)) - np.median(rng.choice(para, len(para), True)))
             / np.median(rng.choice(para, len(para), True))) * 100.0
            for _ in range(5000)
        ]
        obs_diff = ((np.median(perp) - np.median(para)) / np.median(para)) * 100.0
        err_diff = np.std(boot_diffs)
        z_newton = obs_diff / err_diff
        z_theory = (obs_diff - 3.266) / err_diff

        print(f"Perpendicular Group (N)   : {len(perp)} (Median v/v_N = {np.median(perp):.4f})")
        print(f"Parallel Group (N)        : {len(para)} (Median v/v_N = {np.median(para):.4f})")
        print(f"Observed Anisotropy Diff  : {obs_diff:+.3f}% +/- {err_diff:.3f}% (1-sigma)")
        print(f"Theory Prediction (15k AU): +3.266%")
        print(f"Tension vs Newton (0.0%)  : {abs(z_newton):.2f} sigma")
        print(f"Tension vs Theory (+3.27%): {abs(z_theory):.2f} sigma")
    else:
        print(f"Insufficient samples: Perp={len(perp)}, Para={len(para)}")
print("==========================================================\n")

# 8. 最終決定グラフの出力
bins = [7000, 10000, 14000, 20000, 30000]
bin_centers, perp_med, perp_err, para_med, para_err = [], [], [], [], []
rng = np.random.default_rng(42)

for i in range(len(bins)-1):
    sub = clean_df[(clean_df.sep_au >= bins[i]) & (clean_df.sep_au < bins[i+1])]
    p1 = sub[sub.cos_psi_sq < 0.35].v_tilde.values
    p2 = sub[sub.cos_psi_sq > 0.65].v_tilde.values
    if len(p1) >= 5 and len(p2) >= 5:
        bin_centers.append(np.sqrt(bins[i]*bins[i+1]))
        perp_med.append(np.median(p1))
        para_med.append(np.median(p2))
        perp_err.append(np.std([np.median(rng.choice(p1, len(p1), True)) for _ in range(1000)]))
        para_err.append(np.std([np.median(rng.choice(p2, len(p2), True)) for _ in range(1000)]))

if len(bin_centers) > 0:
    plt.figure(figsize=(9.5, 5.5))
    plt.errorbar(bin_centers, perp_med, yerr=perp_err, fmt='o-', color='crimson', capsize=5, linewidth=2.2,
                 label='Perpendicular to Galactic Center ($\\cos^2\\psi < 0.35$)')
    plt.errorbar(bin_centers, para_med, yerr=para_err, fmt='s--', color='royalblue', capsize=5, linewidth=2.2,
                 label='Parallel to Galactic Center ($\\cos^2\\psi > 0.65$)')
    plt.axhline(0.7854, color='gray', linestyle=':', linewidth=1.5, label='2D Projected Newtonian Baseline ($\\pi/4 \\approx 0.785$)')
    plt.axvspan(10000, 20000, color='gold', alpha=0.15, label='Core Prediction Zone (10k - 20k AU: +3.27%)')
    plt.xscale('log')
    plt.xlabel('Projected Binary Separation $s$ [AU]', fontsize=12)
    plt.ylabel('Normalized Relative Velocity $\\tilde{v} = v_{\\mathrm{obs}} / v_{\\mathrm{Newton}}$', fontsize=12)
    plt.title('Gaia DR4 Ultra-Wide Binary Anisotropy Test (Final Combined Sample)', fontsize=13)
    plt.legend(loc='best', fontsize=9.5)
    plt.grid(True, which="both", ls="-", alpha=0.3)
    plt.tight_layout()
    plt.savefig("gaia_dr4_final_verdict.png", dpi=200)
    print("Final verdict plot saved as 'gaia_dr4_final_verdict.png'!")
