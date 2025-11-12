#Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.
salario = float(input('Qual o seu salário ? '))
aumento = (salario * 15) / 100
salarioNovo = salario + aumento
print('Vocêvai receber uma bonificação de 15% no seu salario, sendo agora {}'.format(salarioNovo))
