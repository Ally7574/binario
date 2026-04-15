cpf = int(input("Digite seu CPF: "))

dc = cpf % 100
cpf = cpf // 100

parte3 = cpf % 1000
cpf = cpf // 1000

parte2 = cpf % 1000
cpf = cpf // 1000

parte1 = cpf % 1000
cpf = cpf // 1000

print(f"{parte1:3}.{parte2:3}.{parte3:3}/{dc:2}")