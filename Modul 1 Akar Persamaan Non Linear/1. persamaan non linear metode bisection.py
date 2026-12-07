# PRAKTIKUM TANGGAL 15 OKTOBER
a
import math

def f(x):
    return 2 * math.sin(x) - math.exp(x / 4) - 1  # ada math biar bisa langsung hitung sin

def bisection(f, a, b, tol=1e-06, max_iter=21):
    if f(a) * f(b) >= 0:
        print("gagal")
        return None
        
    header_fmt = "{:<8}{:<12}{:<12}{:<12}{:<12}{}"
    row_fmt = "{:<8}{:<12.6f}{:<12.6f}{:<12.6f}{:<12.6f}{}"
    
    print(header_fmt.format("Iterasi", "a", "b", "c", "f(c)", "interval baru"))
    print("_" * 70)
    
    for i in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        a_lama, b_lama = a, b
        
        if f(a) * f(c) < 0:
            interval_baru = "[{:.6f};{:.6f}]".format(a_lama, c) # dikoreksi dari b ke c agar sesuai interval baru
            b = c
        else:
            interval_baru = "[{:.6f};{:.6f}]".format(c, b_lama) # dikoreksi dari a ke c agar sesuai interval baru
            a = c
            
        print(row_fmt.format(i, a_lama, b_lama, c, fc, interval_baru))
        
    print("-" * 70)
    print("Mencapai iterasi maksimum {}. Akar hampiran terakhir: x = {:.6f}".format(max_iter, c))
    return c

a_awal = -5
b_awal = -3
bisection(f, a_awal, b_awal, tol=1e-06, max_iter=21)
