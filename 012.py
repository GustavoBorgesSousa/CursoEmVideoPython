#Faça um algoritmo qua leia o proço de um produto a mostre ser novo proço, com 5% de desconto.
preco = float(input('Qual o preço do produto a ser aplicado um desconto de 5 % ? '))
desconto = (preco * 5) / 100
precoNovo = preco - desconto
print('O preço do produto com o desconto é de {}'.format(precoNovo))
