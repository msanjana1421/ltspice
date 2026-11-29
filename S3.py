import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Load the CSV file
file_path = 'S3.csv'          

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns)
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

# 2. Plot I_D vs V_DS, one curve per gate voltage
plt.figure(figsize=(10, 6))

for v_gs, group in df.groupby('V_GS (V)'):
    group = group.sort_values('V_DS (V)')
    plt.plot(group['V_DS (V)'], group['I_D (mA)'].abs(),
             linewidth=2, label=f'$V_{{GS}}$ = {v_gs} V')

plt.title('Id_Vd characteristics', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain Voltage Vd(V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current Id(mA)', fontsize=12, labelpad=10)
plt.legend(loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('S3_output.png', dpi=300)    # save BEFORE plt.show()

# 3. gds and ro at the highest V_GS and V_DS = 1.1 V
W_um = 1.0                               # width in um

top = df[df['V_GS (V)'] == df['V_GS (V)'].max()].sort_values('V_DS (V)')
v_ds = top['V_DS (V)']
i_d = top['I_D (mA)'].abs() * 1e-3       # amperes

gds_all = np.gradient(i_d, v_ds)         # S, BOTH arguments passed
gds = np.interp(1.1, v_ds, gds_all)      # gds at V_DS = 1.1 V
i_at = np.interp(1.1, v_ds, i_d)
ro = 1 / gds                             # ohm

print("========== S3 RESULTS ==========")
print(f"Highest VGS = {df['V_GS (V)'].max()} V")
print("VD used = 1.10 V")
print(f"ID = {i_at:.6e} A")
print(f"gds = {gds:.6e} S")
print(f"ro = {ro:.2f} ohm")
print(f"ro = {ro * W_um / 1000:.3f} kOhm.um")

plt.show()