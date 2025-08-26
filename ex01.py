#comparação números
def calcular_numeros():
    if n1 > n2:
        return n1
    elif n1 < n2:
        return n2
    else:
        return None
    
n1 = int(input('Digite um número: '))
n2 = int(input('Digite um número: '))

resultado = calcular_numeros(n1,n2)

if resultado == None:
    print(resultado)