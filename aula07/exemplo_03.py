META = 1000 # CONSTANTE
META_MINIMA = 700 # CONSTANTE 

vendas = []

for i in range(3):
    valor = float(input('Informe a venda: '))
    vendas.append(valor)

print(f'\nVendas registradas: {vendas}')

for v in vendas:
    if v >= META:
        print(f'Venda de R$ {v} - Meta atingida')
    elif v >= META_MINIMA:
        print(f'Venda de R$ {v} - Meta mínima atingida')
    else:
        print(f'Venda de R$ {v} - Bem abaixo da meta')

print('\nEncerrando...')