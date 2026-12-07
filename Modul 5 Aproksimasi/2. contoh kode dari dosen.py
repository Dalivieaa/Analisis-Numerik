# CONTOH DARI DOSEN
import numpy as np
from scipy.interpolate import lagrange

x = np.array([2.0, 4.0, 6.0, 8.0], dtype=float)
y = np.array([1.5, 2.0, 3.0, 3.5], dtype=float)

a, b = np.polyfit(x, y, 1)
x_target = 5.0
y_pred = a * x_target + b

print("Estimasi Throughput pada x =", x_target, "adalah", y_pred)
print("Estimasi akurasi model =", y_pred,)