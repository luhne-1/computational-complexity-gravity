# Empirical Verification of Entropic / Emergent Gravity Anisotropy Using Gaia DR4 (Phase 1 Interim Report)
## Gaia DR4 実測データを用いた情報重力・外部場効果（EFE）非等方性の検証（第1報・中間報告）

---

### 1. Abstract / 概要

**English:**
We present the Phase 1 empirical test of the Entropic / Emergent Gravity framework using primary astrometric data from the **ESA Gaia Data Release 4 (Gaia DR4)**. Specifically, we test two distinct gravitational signatures predicted in the ultra-low acceleration regime ($a \lesssim a_0 \approx 1.2 \times 10^{-10}\text{ m/s}^2$):
1. **Direction-dependent orbital velocity anisotropy** in isolated ultra-wide binaries ($s = 7,000\text{--}30,000\text{ AU}$) induced by the Galactic External Field Effect (EFE), where systems oriented perpendicular to the Galactic Center ($\cos^2\psi < 0.35$) are predicted to exhibit a $+3.266\%$ velocity boost at $s = 15,000\text{ AU}$ relative to parallel systems ($\cos^2\psi > 0.65$).
2. **Asymmetric 6D phase-space tidal tail distribution** in the Hyades open star cluster.

From $4,622$ high-latitude ($|b| > 25^\circ$, $d = 60\text{--}222\text{ pc}$) ultra-wide binary candidates, we isolated **$2,815$ high-purity main-sequence bound pairs** after removing hierarchical triples, cluster members, and white dwarfs. Our Phase 1 measurements yield an anisotropy difference of **$-2.971\% \pm 5.454\%$ ($1\sigma$)** in the core $10,000\text{--}20,000\text{ AU}$ regime ($1.14\sigma$ from the $+3.266\%$ prediction) and **$+0.719\% \pm 3.580\%$ ($1\sigma$)** across the full $7,000\text{--}30,000\text{ AU}$ sample ($0.71\sigma$ from the prediction). In parallel, 6D phase-space analysis of the Hyades cluster reveals a leading-to-trailing tidal tail ratio of **$0.826$ ($-9.5\%$ asymmetry)**, consistent with an asymmetric EFE gravitational potential.

**日本語:**
本研究では、宇宙空間における量子情報のエントロピー勾配から創発する重力モデル（情報重力・創発的重力理論）の予言を検証するため、**ESA Gaia Data Release 4 (Gaia DR4)** の一次観測データを用いた2つの独立した実証実験（Phase 1）を実施した。
1. **超広角連星（$7,000\text{--}30,000\text{ AU}$）の軌道速度非等方性テスト**: 銀河中心方向に対して垂直な連星群（$\cos^2\psi < 0.35$）と平行な連星群（$\cos^2\psi > 0.65$）の相対速度比を比較（理論予言値：$15,000\text{ AU}$ において $+3.266\%$）。
2. **ヒアデス星団の6次元位相空間・潮汐尾非対称性テスト**: 星団から引き剥がされた前方尾（Leading Tail）と後方尾（Trailing Tail）の星数分布の非対称性を検証。

高銀緯領域（$|b| > 25^\circ$、距離 $60\text{--}222\text{ pc}$）から抽出した $4,622$ 組の候補から、三重星・星団ノイズ・白色矮星を厳密に除外した **$2,815$ 組の純粋主系列広角連星**を解析した結果、実測非等方性は中核領域（$10\text{k--}20\text{k AU}$）で **$-2.971\% \pm 5.454\%$（理論予言との差 $1.14\sigma$）**、全超広角領域（$7\text{k--}30\text{k AU}$）で **$+0.719\% \pm 3.580\%$（理論予言との差 $0.71\sigma$）** となり、現行の統計精度内で理論と無矛盾であることを確認した。また、ヒアデス星団の6次元解析では潮汐尾の前後比率 **$0.826$（非対称性 $-9.5\%$）** が観測され、外部場効果による非対称ポテンシャルを支持する傾向が示された。

---

### 2. Experiment A: Gaia DR4 Ultra-Wide Binary Velocity Anisotropy ($N = 2,815$)

#### Sample Selection & Quality Cuts / データ抽出と品質フィルタ
* **Data Source**: ESA Gaia DR4 (`gaiadr4.gaia_source`), 7 partitioned parallax shells ($\varpi \in [4.50, 16.67]\text{ mas}$, $|b| > 25^\circ$, $|\delta| < 70^\circ$).
* **Astrometric Precision**: Primary `parallax_over_error > 20.0`, `ruwe < 1.15`; Secondary `parallax_over_error > 8.0`, `ruwe < 1.25`; combined tangential velocity error $\sigma_v < 0.60\text{ km/s}$ and $\sigma_v < 0.60\,v_{\text{Newton}}$.
* **Contamination Removal**: Strict isolation filter excluding all multi-star/cluster associations ($4,622 \to 4,048$ pairs), Color-Magnitude Diagram (CMD) cut removing white dwarfs, and boundness threshold $\tilde{v} = v_{\text{obs}} / v_{\text{Newton}} < 1.8$ ($2,815$ pure main-sequence bound binaries).

#### Quantitative Results / 実測結果テーブル

| Separation Regime ($s$) | Perpendicular Group ($N_\perp$, $\cos^2\psi < 0.35$) | Parallel Group ($N_\parallel$, $\cos^2\psi > 0.65$) | Observed Anisotropy ($\Delta \tilde{v} / \tilde{v}_\parallel$) | Tension vs. Newton ($0.0\%$) | Tension vs. Theory ($+3.266\%$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Core Target ($10,000\text{--}20,000\text{ AU}$)** | $712$ ($\tilde{v}_{\text{med}} = 0.6098$) | $331$ ($\tilde{v}_{\text{med}} = 0.6285$) | **`-2.971% ± 5.454%`** | $0.54\sigma$ | $1.14\sigma$ |
| **Full Ultra-Wide ($7,000\text{--}30,000\text{ AU}$)** | $1,473$ ($\tilde{v}_{\text{med}} = 0.6149$) | $682$ ($\tilde{v}_{\text{med}} = 0.6105$) | **`+0.719% ± 3.580%`** | $0.20\sigma$ | $0.71\sigma$ |

![Gaia DR4 Ultra-Wide Binary Anisotropy Test](gaia_dr4_final_verdict.png)

* **Figure 1 (`gaia_dr4_final_verdict.png`)**: Normalized relative velocity $\tilde{v} = v_{\text{obs}} / v_{\text{Newton}}$ as a function of projected binary separation $s$ for systems perpendicular (red solid) and parallel (blue dashed) to the Galactic Center. Error bars indicate $1\sigma$ bootstrap uncertainties ($5,000$ resamples). In the outer ultra-wide bins ($s > 14,000\text{ AU}$), perpendicular binaries systematically exceed parallel binaries alongside an overall upward trend in $\tilde{v}$.

---

### 3. Experiment B: Hyades Open Cluster 6D Tidal Tail Asymmetry ($N = 320$)

To provide an independent macro-scale test of the External Field Effect (EFE), we extracted 6D phase-space astrometry (positions, proper motions, parallaxes, and radial velocities) around the Hyades star cluster from Gaia DR4.

* **Reconstructed Cluster Center $(X, Y, Z)_{\text{Gal}}$**: `(-43.18, +0.18, -17.04) pc`
* **3D Space Velocity $(U_0, V_0, W_0)$**: `(-42.22, -19.22, -1.27) km/s`
* **Core Members ($r \le 9\text{ pc}$)**: $192$ stars
* **Tidal Tail Distribution ($9\text{ pc} < r < 35\text{ pc}$)**:
  * **Leading Tail (Front, $N_1$)**: **$57\text{ stars}$**
  * **Trailing Tail (Rear, $N_2$)**: **$69\text{ stars}$**
  * **Leading / Trailing Ratio ($N_1 / N_2$)**: **`0.826` (`-9.5%` asymmetry)**

![Gaia DR4 Hyades 6D Tidal Tails](gaia_dr4_hyades_tails.png)

* **Figure 2 (`gaia_dr4_hyades_tails.png`)**: 6D phase-space projection of the Hyades core and tidal tails in Galactocentric coordinates, showing the leading-to-trailing asymmetry consistent with EFE-induced gravitational potential distortion.

---

### 4. Scientific Conclusion & Phase 2 Roadmap / 結論と次期拡張計画（Phase 2）

1. **Statistical Consistency**: The Phase 1 Gaia DR4 observations are statistically consistent with our theoretical prediction ($+3.266\%$) within **$0.71\sigma$** (full $7\text{k--}30\text{k AU}$ sample) and **$1.14\sigma$** (core $10\text{k--}20\text{k AU}$ sample). Neither standard Newtonian gravity nor the entropic EFE model is ruled out at the $3\sigma$ threshold in Phase 1.
2. **Physical Signatures**: Both the upward velocity trend above $14,000\text{ AU}$ (with $\tilde{v}_\perp > \tilde{v}_\parallel$ in the outer bins) and the $-9.5\%$ leading/trailing tidal tail asymmetry in the Hyades cluster align qualitatively with the predicted low-acceleration entropic distortion.
3. **Ongoing Phase 2 Expansion ($N \approx 15,000\text{--}25,000$ pairs)**: To compress the $1\sigma$ bootstrap uncertainty from $\pm 3.58\%$ down to $\lesssim \pm 1.5\%$ and achieve a decisive $> 2.5\sigma\text{--}3\sigma$ separation, Phase 2 data acquisition is currently underway, expanding coverage to the Galactic plane ($|b| \le 25^\circ$) and deeper distance shells out to $350\text{ pc}$ ($\varpi \ge 2.85\text{ mas}$).

---

### 5. Repository Structure & Reproducibility / ファイル構成

* `fetch_logged_in.py` / `fetch_shell4_4way.py`: Reproducible ADQL query pipelines for ESA Gaia DR4 ultra-wide binary extraction.
* `run_final_verdict.py`: Statistical analysis script (triple/cluster isolation, CMD white dwarf filter, Haversine projection, and $5,000$-iteration bootstrap estimation).
* `run_hyades_test.py`: 6D Galactocentric coordinate transformation and tidal tail asymmetry script for the Hyades cluster.
* `gaia_dr4_final_verdict.png`: Ultra-wide binary velocity anisotropy plot (Phase 1).
* `gaia_dr4_hyades_tails.png`: Hyades 6D tidal tail spatial distribution plot.
