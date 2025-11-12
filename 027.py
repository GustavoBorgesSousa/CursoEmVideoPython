#LEIA O NOME COMPLETO DE UMA PESSOA E EM SEGUIDA MOSTRE O PRIMEIRO E O ULTIMO NOME SEPARADAMENTE

nome_completo = str(input('Digite seu nome completo : '))
nome_sem_espaco_inicio_fim = nome_completo.strip()
nome_lista = nome_sem_espaco_inicio_fim.split()
print(f'O seu primeiro nome é {nome_lista[0]} e o seu ultimo nome é {nome_lista[-1]}')
