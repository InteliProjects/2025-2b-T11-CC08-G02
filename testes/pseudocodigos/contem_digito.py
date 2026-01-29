# PROGRAMA 3: VERIFICAR DÍGITO EM NÚMERO

x = int(input())
y = int(input())

if y < 0 or y > 9:
    print("O dígito y deve estar entre 0 e 9")
else:
    encontrado = False
    
    while x > 0:
        digito_atual = x % 10
        if digito_atual == y:
            encontrado = True
        x = x // 10
    
    if encontrado:
        print(f"O número {x} CONTÉM o dígito {y}")
    else:
        print(f"O número {x} NÃO CONTÉM o dígito {y}")
