from math import cos, sin, tan, radians
angulo = int(input('Digite o valor de um ângulo '))
angulo_radian = radians(angulo)
print('O valor do cosseno é {:.2f} do seno é {:.2f} e da tangente é {:.2f}' .format(cos(angulo_radian), sin(angulo_radian), tan(angulo_radian)))
