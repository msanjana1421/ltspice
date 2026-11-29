import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data_50mV = pd.read_csv("S2 0.05.txt", sep="\t")
data_1p1V = pd.read_csv("S2 1.1.txt", sep="\t")

VG1 = data_50mV["Vg"]
ID1 = data_50mV["Id(M1)"].abs()

VG2 = data_1p1V["Vg"]
ID2 = data_1p1V["Id(M1)"].abs()

# Linear plot
plt.figure()
plt.plot(VG1, ID1, label="VDS = 50 mV")
plt.plot(VG2, ID2, label="VDS = 1.1 V")
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("Drain Current ID (A)")
plt.title("Transfer Characteristics - Linear Scale")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# Logarithmic plot
plt.figure()
plt.semilogy(VG1, ID1.clip(lower=1e-30),
             label="VDS = 50 mV")
plt.semilogy(VG2, ID2.clip(lower=1e-30),
             label="VDS = 1.1 V")
plt.xlabel("Gate Voltage VG (V)")
plt.ylabel("|Drain Current ID| (A)")
plt.title("Transfer Characteristics - Log Scale")
plt.grid(True, which="both")
plt.legend()
plt.tight_layout()
plt.show()

# Extract parameters from the VDS = 1.1 V curve
# Constant-current threshold criterion: ID = 1e-7 A
threshold_current = 1e-7

def interpolate_voltage(current, voltage, target):
    current = np.asarray(current, dtype=float)
    voltage = np.asarray(voltage, dtype=float)

    order = np.argsort(current)
    current = current[order]
    voltage = voltage[order]

    current, indices = np.unique(current, return_index=True)
    voltage = voltage[indices]

    if target < current.min() or target > current.max():
        return np.nan

    return np.interp(target, current, voltage)

VTH = interpolate_voltage(ID1, VG1, threshold_current)
ION = ID2.iloc[-1]
IOFF = ID2.iloc[0]

print("VTH =", VTH, "V")
print("ION =", ION, "A")
print("IOFF =", IOFF, "A")