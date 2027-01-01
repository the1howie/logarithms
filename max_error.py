from decimal import Decimal, getcontext

# print(f"Maximum precision = {MAX_PREC}")
getcontext().prec = 100  # 1_000


b = Decimal("1.0000001")
E = (b + 1) / 2 - pow(b, Decimal("0.5"))
print(f"Max Interpolation Error = {E}\n")


N = 23_025_900
for i in range(N - 100, N):
    print(f"{i}: {pow(b, Decimal(str(i)))}")
print()
