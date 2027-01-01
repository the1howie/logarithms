from mpmath import *

mp.dps = 1000
N = 40

log_table = []
base = mp.mpmathify(1.1)
logarithm = 0
antilog = mp.power(base, logarithm)
log_table.append((antilog, logarithm))

print(f"ANITLOGARITHM\tLOGARITHM")
print(f"{nstr(antilog, N)}\t{logarithm}")

limit = 26
logarithm += 1

while logarithm < limit:
    antilog = fmul(antilog, base)
    log_table.append((antilog, logarithm))
    print(f"{nstr(antilog, N)}\t{logarithm}")
    logarithm += 1
