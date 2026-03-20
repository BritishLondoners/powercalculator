# Project: Power Calculator using loops

base = int(input("Enter the base number: "))
exp = int(input("Enter the exponent: "))

result = 1
i = 1

while i <= exp:
    result = result * base
    i += 1

print(base, "raised to the power of", exp, "=", result)