import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the CSV file
file_path = 'S4_Vd=0.05.csv'                # <-- CHANGE THIS

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns)
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

# 2. Keep only the V_DS = 0.05 V rows
data = df[df['V_DS (V)'] == 0.05]

# 3. One curve per case (Normal, UA=UB=0, VSAT x 100)
plt.figure(figsize=(10, 6))

for case, g in data.groupby('Case', sort=False):     # keep file order
    g = g.sort_values('V_GS (V)')
    plt.plot(g['V_GS (V)'], g['I_D (mA)'].abs(), linewidth=2, label=case)

plt.title('S4: $I_D$-$V_{GS}$ Curves at $V_{DS}$ = 0.05 V',
          fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Gate Voltage, $V_{GS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('S4_0p05V.png', dpi=300)     # save BEFORE plt.show()
plt.show()