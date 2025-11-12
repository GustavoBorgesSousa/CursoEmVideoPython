#Escreva um programa que faça o computador "pensar" em um número inteiro entra 0 a 5 e peça para o usuário tentar
# descobrir qual foi o número escolhido pelo computador.O programa deverá escrever na tela se o usuário venceu ou perdeu.
from random import randint
num = randint(0,5)
num_choice = int(input('Escolha um número de 0 a 5 : '))
if num == num_choice:
    print('Você acertou!')
else:
    print(f'Infelizmente o número correto era {num}')
