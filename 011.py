#Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade
# de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2 m².
width = float(input('Qual a largura da sua parede em metros'))
height = float(input('Qual a altura da sua parede em metros'))
area = width * height
qntDeTinta = area / 2

print("A área da sua parede é de {} m² .Para pintar sua parede por completo você vai precisar de {} litros".format(area, qntDeTinta))
