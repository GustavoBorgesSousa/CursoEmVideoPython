#Escreva um programa que leia a velocidade de um carro.Se ele ultrapassar 80Km/h, mostre uma mensagem
# dizendo que ele foi multado.A multa vai custar R$7,00 por cada Km acima do limite.

velocidade = int(input('Qual a velocidade que o carro passou em km/h? '))
if velocidade > 80 :
    print('Você infelizmente passou o limite de velocidade')
    print('Terá de pagar uma multa ')
    print('1 km acima = 7 reais')
    print('Você atingindo a velocidade de  {} terá de pagar {} reais'.format(velocidade, (velocidade - 80) * 7))
else:
    print('Ufa ainda bem que você respeitou o limite de velocidade')
