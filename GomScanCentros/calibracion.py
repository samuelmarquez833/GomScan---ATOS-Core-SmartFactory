# Convierte un punto del sistema del escaner (GOM) al sistema del robot.

import sys

import numpy as np

# Matriz de calibracion del escaner al robot
# (gira 35 grados en Z y mueve 300, -120, 50 mm)
matriz_calibracion = np.array([
    [0.8191520442889918, -0.573576436351046, 0.0, 300.0],
    [0.573576436351046, 0.8191520442889918, 0.0, -120.0],
    [0.0, 0.0, 1.0, 50.0],
    [0.0, 0.0, 0.0, 1.0],
])


# Convierte un punto del escaner a coordenadas del robot
def convertir_punto(punto_escaner):
    # Agrega 1 al final para usar coordenadas homogeneas
    punto_con_uno = np.append(punto_escaner, 1.0)
    # Aplica la matriz y regresa solo x, y, z
    return (matriz_calibracion @ punto_con_uno)[:3]


# Para correrlo desde la terminal: python3 calibracion.py x y z
if __name__ == "__main__":
    # Valida que lleguen las 3 coordenadas
    if len(sys.argv) < 4:
        raise SystemExit("Uso: python3 GomScanCentros/calibracion.py x y z")

    # Lee coordenadas del escaner
    x = float(sys.argv[1])
    y = float(sys.argv[2])
    z = float(sys.argv[3])

    # Muestra el punto ya convertido al robot
    print("Posicion del robot (mm):", convertir_punto([x, y, z]))
