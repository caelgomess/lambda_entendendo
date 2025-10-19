"""def soma(x, y):
    return x + y

print(soma(10, 20))

soma = lambda x, y: x + y
print(soma(10,20))

"""
"""
usuario_1 = input('Digite o primeiro número: ')
usuario_2 = input('Digite o segundo número: ')"""

while True:
    usuario_1 = input('Digite o primeiro número: ')
    usuario_2 = input('Digite o segundo número: ')
    operacao = input('Escolha a operação desejada: +,-,*,/.')
    if not usuario_1.isdigit():
        print('No primeiro número você não digitou números.')
    if not usuario_2.isdigit():
        print('Você não digitou números no segundo número pedido. ')
    if len(operacao) > 1:
        print('Escolha apenas uma operação')
    try:
        user_1 = int(usuario_1)
        user_2 = int(usuario_2)
        if operacao == '+':
            soma = lambda x, y: x + y
            print(f'A soma deu: {soma(user_1, user_2)}')
            break
        elif operacao == '-':
            soma = lambda x, y: x - y
            print(f'A subtração deu: {soma(user_1, user_2)}')
            break
        elif operacao == '*':
            soma = lambda x, y: x * y
            print(f'A multiplicação deu: {soma(user_1, user_2)}')
            break
        elif operacao == '/':
            soma = lambda x, y: x / y
            print(f'A divisão deu: {soma(user_1, user_2)}')
            break
    except: 
        ...

    




