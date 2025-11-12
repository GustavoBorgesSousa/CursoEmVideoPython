from math import hypot
catetoAdj = float(input('Digite o comprimento do cateto adjacente'))
catetoOpd = float(input('Digite o comprimento do cateto oposto'))
print('O valor da hipotenusa desse triângula é {:.2f}' .format(hypot(catetoAdj, catetoOpd)))
