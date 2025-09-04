from rotar import rotar
import numpy as np
'''Abrir la terminal para ingresar las coordenadas'''
punto = rotar(1, 0, 0, np.pi/2, 'y')
'''Para que de las coordenadas en números comunes'''
print(np.round(punto, 4))