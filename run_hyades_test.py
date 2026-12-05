import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

print("Loading Gaia DR4 Hyades 6D phase-space catalog...")
df = pd.read_csv("hyades_dr4.csv")
df.columns = [c.lower() for c in df.columns]
df = df.dropna(subset=['ra', 'dec', 'parallax', 'pmra', 'pmdec', 'radial_velocity']).reset_index(drop=True)
print(f"Total 6D stars loaded: {len(df)}")

ra = np.radians(df.ra.values)
dec = np.radians(df.dec.values)
dist_pc = 1000.0 / df.parallax.values
pmra = df.pmra.values
pmdec = df.pmdec.values
rv = df.radial_velocity.values

# ★修正: pc と mas/yr を使う場合の正しい換算定数は 0.00474047
K = 0.0047404704635

l_rad = np.radians(df.l.values)
b_rad = np.radians(df.b.values)

X = dist_pc * np.cos(b_rad) * np.cos(l_rad)
Y = dist_pc * np.cos(b_rad) * np.sin(l_rad)
Z = dist_pc * np.sin(b_rad)

A_G = np.array([
    [-0.0548755604, -0.8734370902, -0.4838350155],
    [ 0.4941094279, -0.4448296300,  0.7469822445],
    [-0.8676661490, -0.1980763734,  0.4559837762]
])

v_ra = K * pmra * dist_pc
v_dec = K * pmdec * dist_pc

vx = rv * np.cos(dec) * np.cos(ra) - v_ra * np.sin(ra) - v_dec * np.sin(dec) * np.cos(ra)
vy = rv * np.cos(dec) * np.sin(ra) + v_ra * np.cos(ra) - v_dec * np.sin(dec) * np.sin(ra)
vz = rv * np.sin(dec) + v_dec * np.cos(dec)

uvw = A_G @ np.vstack([vx, vy, vz])
U, V, W = uvw[0], uvw[1], uvw[2]

core_mask = (df.ra > 60) & (df.ra < 72) & (df.dec > 12) & (df.dec < 20) & (dist_pc > 40) & (dist_pc < 55)
u0, v0, w0 = np.median(U[core_mask]), np.median(V[core_mask]), np.median(W[core_mask])
print(f"Detected Hyades Core Velocity (U0, V0, W0): ({u0:.2f}, {v0:.2f}, {w0:.2f}) km/s")

dv = np.sqrt((U - u0)**2 + (V - v0)**2 + (W - w0)**2)
members = df[dv < 4.0].copy()
members['X'] = X[dv < 4.0]
members['Y'] = Y[dv < 4.0]
members['Z'] = Z[dv < 4.0]
members['dv'] = dv[dv < 4.0]

print(f"Hyades cluster & tidal tail 6D members found (dv < 4 km/s): {len(members)}")

x0, y0, z0 = members['X'].median(), members['Y'].median(), members['Z'].median()
dx = members['X'] - x0
dy = members['Y'] - y0
dz = members['Z'] - z0
r_3d = np.sqrt(dx**2 + dy**2 + dz**2)

tail_mask = (r_3d > 9.0) & (r_3d < 35.0)
leading = members[tail_mask & (dy > 0)]
trailing = members[tail_mask & (dy < 0)]

print("\n==========================================================")
print("   GAIA DR4 HYADES TIDAL TAIL ASYMMETRY TEST RESULT")
print("==========================================================")
print(f"Cluster Center (X, Y, Z)  : ({x0:.2f}, {y0:.2f}, {z0:.2f}) pc")
print(f"Core Members (r <= 9 pc)  : {len(members[r_3d <= 9.0])}")
print(f"Leading Tail (Front, N1)  : {len(leading)} stars")
print(f"Trailing Tail (Rear, N2)  : {len(trailing)} stars")
if len(trailing) > 0:
    ratio = len(leading) / len(trailing)
    asym = ((len(leading) - len(trailing)) / (len(leading) + len(trailing))) * 100.0
    print(f"Leading / Trailing Ratio  : {ratio:.3f} (Asymmetry: {asym:+.1f}%)")
print("==========================================================\n")

plt.figure(figsize=(8, 7))
plt.scatter(dx, dy, c=members['dv'], cmap='viridis_r', s=30, alpha=0.85, label='Hyades 6D Members ($\\Delta v < 4$ km/s)')
circle = plt.Circle((0, 0), 9.0, color='crimson', fill=False, linestyle='--', linewidth=1.5, label='Tidal Radius (~9 pc)')
plt.gca().add_patch(circle)
plt.axhline(0, color='gray', linestyle=':', alpha=0.6)
plt.axvline(0, color='gray', linestyle=':', alpha=0.6)
plt.colorbar(label='3D Velocity Offset $\\Delta v$ [km/s]')
plt.xlabel('$\\Delta X$ (Toward Galactic Center) [pc]', fontsize=12)
plt.ylabel('$\\Delta Y$ (Galactic Rotation: +Leading / -Trailing) [pc]', fontsize=12)
plt.title('Gaia DR4 Hyades Cluster & Tidal Tails (6D Phase Space)', fontsize=13)
plt.xlim(-35, 35)
plt.ylim(-35, 35)
plt.legend(loc='upper right')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("gaia_dr4_hyades_tails.png", dpi=200)
print("Plot saved as 'gaia_dr4_hyades_tails.png'!")
