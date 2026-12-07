# PRAKTIKUM TANGGAN 11 NOVEMBER 2026
# STUDI KASUS 2 MODUL 5
import numpy as np

print("=" * 60)
print("IMPLEMENTASI REGRESI LINEAR (LEAST SQUARES)")
print("=" * 60)

#Input Data Mentah
x = np.array([10.0, 20.0, 30.0, 40.0], dtype=float)
y = np.array([82.0, 85.0, 88.0, 92.0], dtype=float)

#Menghitung nilai aprokasimasi
a, b = np.polyfit(x, y, 1)

#Menghitung nilai estimasi
x_target = 25.0
y_pred = a * x_target + b

#Menampilkan hasil
print(f"Nilai Data X (Ribu User): {x}")
print(f"Nilai Data Y (ms): {y}")
print(f"Persamaan garis: y = {a:.2f} + {b:.2f}")
print(f"Estimasi akurasi pada x = {x_target} MB adalah {y_pred:.2f} %")