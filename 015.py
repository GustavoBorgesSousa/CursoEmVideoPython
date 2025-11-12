dias = int(input('Quantos dias ficou com o carro ?'))
km = float(input('Quantos quilômetros foi andado nesses dias ?'))
pg = (dias * 60) + (km * 0.15)
print('O tatal a se pagar por esse aluguel é o valor de R$ {:.2f}' .format(pg))
