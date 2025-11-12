#LEIA O CUMPRIMENTO DE 3 RETAS E DIGA SE ELAS PODEM FORMAR UM TRIANGULO
m1 = float(input('Digite a primeira medida: '))
m2 = float(input('Digite a segunda medida: '))
m3 = float(input('Digite a terceira medida: '))

if (m1 + m2 > m3) and (m2 + m3 > m1) and (m3 + m1 > m2) :
    print('Suas medidas formam um triângulo')
else:
    print('Suas medidas não formam um triângulo')
