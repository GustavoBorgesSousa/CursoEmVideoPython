import random
name1 = input('Primeiro aluno: ')
name2 = input('Segundo aluno: ')
name3 = input('Terceiro nome: ')
name4 = input('Quarto nome: ')
lista = [name1, name2, name3, name4]
random.shuffle(lista)
print('A ordem de quem vai apresentar é ', lista)

