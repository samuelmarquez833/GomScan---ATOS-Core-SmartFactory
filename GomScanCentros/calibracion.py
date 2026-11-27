import sys

import numpy as np

matriz_calibracion = np.array([
    [0.8191520442889918, -0.573576436351046, 0.0, 300.0],
    [0.573576436351046, 0.8191520442889918, 0.0, -120.0],
    [0.0, 0.0, 1.0, 50.0],
    [0.0, 0.0, 0.0, 1.0],
])


def convertir_punto(punto_escaner):
    punto_con_uno = np.append(punto_escaner, 1.0)
    return (matriz_calibracion @ punto_con_uno)[:3]


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit("Uso: python3 GomScanCentros/calibracion.py x y z")

    x = float(sys.argv[1])
    y = float(sys.argv[2])
    z = float(sys.argv[3])

    print("Posicion del robot (mm):", convertir_punto([x, y, z]))
