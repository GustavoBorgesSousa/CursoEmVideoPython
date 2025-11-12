#um_tratado = str(num.replace(' ', ''))
#numero_str = num_tratado.zfill(4)
#print('unidade: {}'.format(numero_str[3]))
#print('dezena: {}'.format(numero_str[2]))
#print('centena: {}'.format(numero_str[1]))
#print('milhar: {}'.format(numero_str[0]))

#Modelo matematico
num = int(input('Digite um numero de 0 á 9999 '))
unidade = num % 10
dezena = (num // 10 ) % 10
centena = (num // 100 ) % 10
milhar = num // 1000
print(f'unidade : {unidade}')
print(f'dezena: {dezena}')
print(f'centena: {centena}')
print(f'milhar: {milhar}')
