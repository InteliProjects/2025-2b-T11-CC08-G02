# PROGRAMA 2: SOMA DE PROGRESSÃO ARITMÉTICA

a1 = int(input())
r = int(input())
n = int(input())

soma = 0
termo_atual = a1

for i in range(n):
    soma = soma + termo_atual
    termo_atual = termo_atual + r

print(f"A soma da PA é: {soma}")