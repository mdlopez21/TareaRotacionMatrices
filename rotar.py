import numpy as np
"""
La finalidad del programa es permitir la rotación de un punto cualquiera en el espacio a partir de coordenadas ingresadas por el usuario.

Utilizaremos para las coordenadas:

    Parametros:
        x (tipo float): Coordenadas del punto X.
        y (tipo float): Coordenadas del punto Y.
        z (tipo float): Coordenadas del punto Z.
        theta (tipo float): Angulo que debe rotarse.
        eje (str): eje de rotación ('x', 'y' o 'z').
    Returns:
        np.ndarray: Vector tras su rotación.
"""
''' Rota un punto en el espacio alrededor de X'''
def rot_x(x: float, y: float, z:float, theta: float) -> np.ndarray:
    v = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta),  np.cos(theta)]
    ])
    return R @ v
    pass

''' Rota un punto en el espacio alrededor de Y'''
def rot_y(x: float, y: float, z:float, theta: float) -> np.ndarray:
    v = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ v

    pass

''' Rota un punto en el espacio alrededor de Z'''
def rot_z(x: float, y: float, z:float, theta: float) -> np.ndarray:
    v= np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R @ v

    pass

'''Funciones para que se lleve a cabo la rotación basado en que coordenadas fueron ingresadas'''
def rotar(x: float, y: float, z:float, theta: float, eje: str) -> np.ndarray:
    eje = eje.lower()
    if eje == 'x':
        return rot_x(x, y, z, theta)
    elif eje == 'y':
        return rot_y(x, y, z, theta)
    elif eje == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("No permitido")

    pass