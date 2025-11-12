#LER A DISTANCIA DE UMA VIAGEM EM KM SE A VIAGEM FOR ATE DE 200KM VALOR POR KM 0,50 E SE FOR MAIS 0,45
distancia = float(input('Qual a distância da viagem que irá fazer em km ? '))
if distancia <= 200 :
    print('Essa viagem vai custar {} reais'.format(distancia * 0.50))
else:
    print('Essa viagem vai custar {} reais'.format(distancia * 0.45))
