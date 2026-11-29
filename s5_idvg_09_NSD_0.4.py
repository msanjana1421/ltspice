import pandas as pd
import matplotlib.pyplot as plt

file_path = 'S5_idvg_nsd.csv'                # <-- CHANGE THIS

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns)
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

data = df[df['Parameter'] == 'NSD']
values = sorted(data['Value'].unique())
labels = ['NSD = 5e19 cm$^{-3}$ (Low)', 'NSD = 2e20 cm$^{-3}$ (Nominal)',
          'NSD = 5e20 cm$^{-3}$ (High)']

plt.figure(figsize=(10, 6))
for value, label in zip(values, labels):
    g = data[data['Value'] == value].sort_values('V_GS (V)')
    plt.plot(g['V_GS (V)'], g['I_D (mA)'].abs(), linewidth=2, label=label)

plt.title('S5 Experiment 9: $I_D$-$V_{GS}$ at $V_{DS}$ = 0.4 V (NSD Sweep)',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Gate Voltage, $V_{GS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('S5_idvg_09_NSD.png', dpi=300)
plt.show()