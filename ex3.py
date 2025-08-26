def numero_primo():
    n1 = int(input('Digite um número: '))
    if n1 %2 ==0:
        print(f'número {n1}não é primo')
    else:
        print(f'numero {n1} é primo')

numero_primo()