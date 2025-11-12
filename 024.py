cidade = str(input('Digite o nome de uma cidade ')).strip()
cidade_tratado = cidade.upper()
print('Sua cidade começa com a palavra "SANTO" : {}'.format(cidade_tratado[:5] == 'SANTO') )
