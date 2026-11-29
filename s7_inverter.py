import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the CSV file
file_path = 'S7_inverter.csv'            # <-- CHANGE THIS

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns)
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

df = df.sort_values('V_in (V)')

# 2. Plot Vout vs Vin
plt.figure(figsize=(8, 6))
plt.plot(df['V_in (V)'], df['V_out (V)'], linewidth=2)

plt.title('S7: CMOS Inverter')
plt.xlabel('Input Voltage Vin (V)')
plt.ylabel('Output Voltage Vout (V)')
plt.xlim(0, 1.1)
plt.ylim(0, 1.1)
plt.grid(True)
plt.tight_layout()
plt.savefig('S7_inverter.png', dpi=300)  # save BEFORE plt.show()
plt.show()