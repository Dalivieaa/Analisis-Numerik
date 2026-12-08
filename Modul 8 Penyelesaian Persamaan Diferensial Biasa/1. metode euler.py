# PRAKTIKUM TANGGAL 27 NOVEMBER 2026
# mendefinisikan fungsi turunan
def f(x,y):
    return x + y - x * y

# mendefinisikan parameter awal
x0 = 0.0
y0 = 1.0
h = 0.1
nilai_acuan = 1.104817

# menghitung nilai y1 menggunakan metode Euler
y1 = y0 + h * f(x0, y0)

# menghitung galat absolut
galat_absolut = abs(nilai_acuan - y1)

# menampilkan nilai y1
print("Hasil Estimasi Menggunakan Metode Euler")
print(f"Nilai y1 = {y1:.6f}")
print(f"Nilai Galat Absolut = {galat_absolut:.6f}")