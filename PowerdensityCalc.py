import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# ── Polarisation data read from Figure 13 ─────────────────────────
# Format: (Current mA, Voltage V)
# Negative current = discharge direction
pol_data = [
    (-0.2,  -0.200),
    (-0.4,  -0.450),
    (-0.6,  -0.620),
    (-0.8,  -0.750),
    (-1.0,  -0.900),
    (-1.5,  -1.010),
    (-2.0,  -1.020),
    (-2.5,  -1.030),
    (-3.0,  -1.040),
    (-3.5,  -1.050),
    (-4.0,  -1.060),
    (-4.5,  -1.062),
    (-5.0,  -1.065),
    (-5.5,  -1.068),
    (-6.0,  -1.075),
    (-6.5,  -1.078),
    (-7.0,  -1.080),
    (-7.5,  -1.080),
    (-8.0,  -1.080),
    (-8.5,  -1.081),
    (-9.0,  -1.082),
]

# ── Electrode area ─────────────────────────────────────────────────
A_cm2 = 100.0  # 100mm x 100mm graphite electrode

# ── Calculate current density, power, power density ───────────────
I_mA   = np.array([d[0] for d in pol_data])
V      = np.array([d[1] for d in pol_data])
j      = I_mA / A_cm2                        # mA/cm²
P_mW   = np.abs(I_mA * V)                    # mW
P_den  = P_mW / A_cm2                        # mW/cm²

# ── Print summary table ────────────────────────────────────────────
print(f"\n{'I (mA)':>8} {'j (mA/cm²)':>12} {'V (V)':>8} {'P (mW)':>8} {'P_den (mW/cm²)':>16}")
print("-" * 56)
for i in range(len(I_mA)):
    print(f"{I_mA[i]:>8.1f} {j[i]:>12.4f} {V[i]:>8.3f} {P_mW[i]:>8.3f} {P_den[i]:>16.5f}")

P_max     = np.max(P_den)
I_at_Pmax = I_mA[np.argmax(P_den)]
j_at_Pmax = j[np.argmax(P_den)]
print(f"\nP_max (lower bound) = {P_max:.5f} mW/cm² at I = {I_at_Pmax:.1f} mA (j = {j_at_Pmax:.4f} mA/cm²)")
print("NOTE: Curve had not peaked — true P_max lies beyond tested range")

# ── Plot ───────────────────────────────────────────────────────────
fig, ax1 = plt.subplots(figsize=(9, 5.5))

# Primary axis — Polarisation curve (V vs j)
color_pol = '#1a5276'
ax1.plot(np.abs(j), np.abs(V), 'o-', color=color_pol,
         linewidth=2, markersize=5, label='Cell Voltage (V)')
ax1.set_xlabel('Current Density  |j|  (mA cm⁻²)', fontsize=12)
ax1.set_ylabel('Cell Voltage  |V|  (V)', fontsize=12, color=color_pol)
ax1.tick_params(axis='y', labelcolor=color_pol)
ax1.set_xlim(left=0)
ax1.set_ylim(0, 1.3)
ax1.yaxis.set_minor_locator(ticker.AutoMinorLocator())
ax1.xaxis.set_minor_locator(ticker.AutoMinorLocator())
ax1.grid(True, which='major', linestyle='--', alpha=0.4)

# Annotate loss regions
ax1.axvspan(0,       0.010, alpha=0.08, color='green',  label='Activation loss region')
ax1.axvspan(0.010,   0.040, alpha=0.08, color='orange', label='Ohmic loss region')
ax1.axvspan(0.040,   0.095, alpha=0.08, color='red',    label='Concentration loss region')

ax1.text(0.003,  0.15, 'Activation\nloss',     fontsize=7.5, color='green',  ha='center')
ax1.text(0.025,  0.15, 'Ohmic\nloss',          fontsize=7.5, color='darkorange', ha='center')
ax1.text(0.065,  0.15, 'Concentration\nloss',  fontsize=7.5, color='red',    ha='center')

# Secondary axis — Power density
ax2 = ax1.twinx()
color_pwr = '#c0392b'
ax2.plot(np.abs(j), P_den, 's--', color=color_pwr,
         linewidth=2, markersize=5, label='Power Density (mW cm⁻²)')
ax2.set_ylabel('Power Density  P  (mW cm⁻²)', fontsize=12, color=color_pwr)
ax2.tick_params(axis='y', labelcolor=color_pwr)
ax2.set_ylim(0, 0.15)

# Annotate P_max
ax2.annotate(f'  P > {P_max:.4f} mW cm⁻²\n  (lower bound)',
             xy=(np.abs(j_at_Pmax), P_max),
             xytext=(np.abs(j_at_Pmax) - 0.025, P_max + 0.015),
             fontsize=8.5, color=color_pwr,
             arrowprops=dict(arrowstyle='->', color=color_pwr, lw=1.2))

# Combined legend
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2,
           loc='upper right', fontsize=8.5, framealpha=0.9)

plt.title('Figure 14: Polarisation and Power Density Curve\n'
          '1.0 M ZnSO₄ / 1.0 M FeSO₄ / 1.0 M MSA — Static H-cell',
          fontsize=11)

plt.tight_layout()
plt.savefig('Figure_14_Power_Density.png',
            dpi=300, bbox_inches='tight')
plt.savefig('Figure_14_Power_Density.pdf',
            bbox_inches='tight')