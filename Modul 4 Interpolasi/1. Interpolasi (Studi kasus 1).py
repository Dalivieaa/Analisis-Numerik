# PRAKTIKUM TANGGAL 11 NOVEMBER 2026

# STUDI KASUS 1 MODUL 4
import numpy as np
from scipy.interpolate import lagrange

print("=" * 60)
print("IMPLEMENTASI INTERPOLASI (LAGRANGE POLINOMIAL)")
print("=" * 60)

#Input Data Mentah
x = np.array([20.0, 50.0, 80.0], dtype=float)
y = np.array([45.0, 80.0, 95.0], dtype=float)

#Menghitung nilai interpolasi
poly_lagrange = lagrange(x, y)

#Menghitung nilai yang dicari
x_target = 60
y_pred = poly_lagrange(x_target)

#Menampilkan hasil
print(f"Nilai Data X (Bandwidth %): {x}")
print(f"Nilai Data Y (Mbps): {y}")
print(f"Estimasi throughput pada x = {x_target} % adalah {y_pred:.2f} Mbps")