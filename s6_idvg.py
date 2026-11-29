import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the two CSV files
spice_path = 'S6_spice_idvg.csv'         # <-- CHANGE THIS
tcad_path = 'S6_tcad_idvg.csv'           # <-- CHANGE THIS

try:
    spice = pd.read_csv(spice_path)
    tcad = pd.read_csv(tcad_path)
    print("CSV files successfully loaded!")
    print(spice.columns)
    print(tcad.columns)
except FileNotFoundError:
    print("Error: Could not find one of the CSV files. Check the paths and try again.")
    exit()

spice = spice.sort_values('V_GS (V)')
tcad = tcad.sort_values('V_GS (V)')

# 2. Plot: SPICE as a blue line, TCAD as red dots
plt.figure(figsize=(10, 6))
plt.plot(spice['V_GS (V)'], spice['I_D (mA)'].abs(), color='blue',
         linewidth=2, label='SPICE')
plt.plot(tcad['V_GS (V)'], tcad['I_D (mA)'].abs(), color='red', marker='o',
         linestyle='None', markersize=4, label='TCAD')

plt.title('S6: ID–VGS at VDS = 0.4 V')
plt.xlabel('Gate Voltage VGS (V)')
plt.ylabel('Drain Current ID (mA)')
plt.legend(loc='upper left')
plt.grid(True, alpha=0.4)
plt.tight_layout()
plt.savefig('S6_idvg.png', dpi=300)      # save BEFORE plt.show()
plt.show()