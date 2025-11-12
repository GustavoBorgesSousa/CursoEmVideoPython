#SE O SALARIO FOR MAIOR OU IGUAL QUE 1250R$ AUMENTO DE 10% SE FOR MENOR AUMENTO DE 15%
salario = float(input('Qual o seu salário ? '))
if salario >= 1250 :
    print('Você ganhou um aumento de 10% ')
    print('Agora seu salário é : {}'.format(salario * 1.10))
else:
    print('Você ganhou um aumento de 15% ')
    print('Agora seu salário é : {}'.format(salario * 1.15))
