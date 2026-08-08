import math
print("GCD/HCF and LCM Calculator")
print("=" * 35)

a = int(input("Enter First Number :"))
b = int(input("Enter Second Number :"))

gcd = math.gcd(a, b)
lcm = math.lcm(a, b)

print("\nResults")
print("=" * 35)
print("First Number:", a)
print("Second Number:", b)
print("GCD / HCF:", gcd)
print("LCM:, lcm")

print("\nFactors")
print("=" * 35)

factors_a = []
factors_b = []

for i in range(1, a + 1):
    if a % i == 0:
        factors_a.append(i)

for i in range(1, b + 1):
    if b % i == 0:
        factors_b.append(i)

print(f"Factors of {a}:", factors_a)
print(f"Factors of {b}:", factors_b)

common_factors = []

for factor in factors_a:
    if factor in factors_b:
        common_factors.append(factor)

print("Common Factors:", common_factors)
print("Greatest Common Factor:" , max(common_factors))

print("\nFirst 10 Multiples")
print("=" * 35)

multiples_a = [a * i for i in range(1,11)]
multiples_b = [b * i for i in range(1,11)]

print(f"Multiples of {a}:", multiples_a)
print(f"Multiples of {b}:", multiples_b)

common_multiples = []

for multiple in multiples_a:
    if multiple in multiples_b:
        common_multiples.append(multiple)

print("Common Multiples:", common_multiples)
print("Least Common Multiple:" , min(common_multiples))

print("\nLCM Formula Check")
print("=" * 35)

lcm_formula = abs(a * b) // gcd

print("LCM using formula:", lcm_formula)

if lcm == lcm_formula:
   print("Formula Verified Successfully!")