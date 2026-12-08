# PRAKTIKUM TANGGAL 27 NOVEMBER 2026
# mendefinisikan fungsi turunan
def f(x,y):
    return x + y - x * y

# mendefinisikan parameter awal
x0 = 0.0
y0 = 1.0
h = 0.1
nilai_acuan = 1.104817

# menentukan nilai k1, k2, k3, k4
k1 = h * f(x0, y0)
k2 = h * f(x0 + h / 2, y0 + k1 / 2)
k3 = h * f(x0 + h / 2, y0 + k2 / 2)
k4 = h * f(x0 + h, y0 + k3)

# menghitung nilai y1 menggunakan metode Runge-Kutta
y1 = y0 + 1/6 * (k1 + 2 * k2 + 2 * k3 + k4)

# menghitung galat absolut
galat_absolut = abs(nilai_acuan - y1)

# menampilkan hasil
print("Hasil Estimasi Menggunakan Metode Runge-Kutta Orde 4")
print(f"Nilai k1 = {k1:.6f}")
print(f"Nilai k2 = {k2:.6f}")
print(f"Nilai k3 = {k3:.6f}")
print(f"Nilai k4 = {k4:.6f}")
print(f"Nilai y1 = {y1:.6f}")
print(f"Nilai Galat Absolut = {galat_absolut:.6f}")