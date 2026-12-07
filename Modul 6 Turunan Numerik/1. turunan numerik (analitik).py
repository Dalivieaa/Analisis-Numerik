# PRAKTIKUM TANGGAL 13 NOVEMBER 2026 (DEADLINE 27 NOVEMBER 2026)

import math

def f(x):
    return 2 * x * math.cos(2 * x)

x = 2.0
h = 0.1
x_analitik = 4.7

# metode beda maju (forward difference)
# rumus f'(x) = (f(x + h) - f(x)) / h
turunan_maju = (f(x + h) - f (x)) / h

# metode beda mundur (backward difference)
# rumus f'(x) = (f)(x) - f(x-h)) / h
turunan_mundur = (f(x) - f(x - h)) / h

# metode beda selisih (central difference)
# rumus f'(x) = (f(x + h) - f(x - h)) / (2 * h)
turunan_selisih = (f(x + h) - f(x - h)) / (2 * h)

print(f" Nilai x = {x}")
print(f" Nilai h = {h}")
print("="* 60)
print(f" Nilai x analitik = {x_analitik}")
print(f" Beda turunan maju = {turunan_maju}")
print(f" Beda turunan mundur = {turunan_mundur}")
print(f" Beda turunan selisih = {turunan_selisih}")



