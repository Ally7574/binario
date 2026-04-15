num = int(input("informe um numero: "))

bin = 0
pot10 = 1

while num != 0:
    resto = num % 2
    bin = bin + resto * pot10
    num = num // 2
    pot10


print(f"o numero em binario é: {bin}")