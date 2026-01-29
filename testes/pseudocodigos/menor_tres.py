# Programa para encontrar o menor de três números

a = int(input())
b = int(input())
c = int(input())

if a < b and a < c:
    menor = a
elif b < c:
    menor = b
else:
    menor = c

print(f"O menor valor é: {menor}")