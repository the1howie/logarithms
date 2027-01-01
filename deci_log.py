import math
from decimal import Decimal, getcontext  # , MAX_PREC

# print(f"Maximum precision = {MAX_PREC}")
getcontext().prec = 100

# choose your base
b = 1.01

# number of logarithms required
limit = 240


# setup
base = Decimal(str(b))
logarithm = 0
antilog = Decimal("1.0")
log_table = [(antilog, logarithm)]

print(f"ANITLOGARITHM\tLOGARITHM")
print(f"{antilog}\t{logarithm}")
logarithm += 1

while logarithm < limit:
    antilog *= base
    log_table.append((antilog, logarithm))
    print(f"{antilog}\t{logarithm}")
    logarithm += 1


i1, i2 = 231, 232
y = 10
Y = Decimal(str(y))

LY = Decimal(str(i1)) + (Y - log_table[i1][0]) / (log_table[i2][0] - log_table[i1][0])
print(f"\nLog_{base} ({y}) = {LY}\n\n")
print(f"\nLog_{base} ({y}) = {LY:.14f}")
print(f"math.log(y, {base}) = {math.log(Y, base):.14f}")
print(f"{base} ^ {LY:.14f} = {base ** LY:.14f}\n")
