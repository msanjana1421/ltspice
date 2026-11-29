import pandas as pd
import matplotlib.pyplot as plt

file_path = 'S5_idvd_ngate.csv'                # <-- CHANGE THIS

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns)
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

data = df[df['Parameter'] == 'NGATE']
values = sorted(data['Value'].unique())
labels = ['NGATE = 1e19 cm$^{-3}$ (Low)', 'NGATE = 2e20 cm$^{-3}$ (Nominal)',
          'NGATE = 1e21 cm$^{-3}$ (High)']

plt.figure(figsize=(10, 6))
for value, label in zip(values, labels):
    g = data[data['Value'] == value].sort_values('V_DS (V)')
    plt.plot(g['V_DS (V)'], g['I_D (mA)'].abs(), linewidth=2, label=label)

plt.title('S5 Experiment 11: $I_D$-$V_{DS}$ at $V_{GS}$ = 1.1 V (NGATE Sweep)',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(loc='lower right')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('S5_idvd_11_NGATE.png', dpi=300)
plt.show()