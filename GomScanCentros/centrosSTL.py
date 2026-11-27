# Calcula los centros de una pieza a partir de su archivo STL.

import os
import sys

import trimesh


# Saca los centros de la pieza
def get_centroid_from_stl(ruta_stl):
    # Carga el STL como una sola malla
    malla = trimesh.load(ruta_stl, force="mesh")

    # Avisa si la malla no esta cerrada (afecta el centro de masa)
    if not malla.is_watertight:
        print("AVISO: la malla tiene huecos, los centros pueden no ser confiables.", file=sys.stderr)

    # Tres tipos de centro
    centro_masa = malla.center_mass             # centro de masa (volumen)
    centro_geometrico = malla.centroid          # promedio de la superficie
    centro_caja = malla.bounds.mean(axis=0)     # centro de la caja que envuelve la pieza

    return centro_masa, centro_geometrico, centro_caja


# Para correrlo desde la terminal: python3 centrosSTL.py ruta_del_stl
if __name__ == "__main__":
    # Valida argumento
    if len(sys.argv) < 2:
        raise SystemExit("Uso: python3 GomScanCentros/centrosSTL.py ruta_del_stl")
    ruta_stl = sys.argv[1]

    # Valida que el archivo exista
    if not os.path.isfile(ruta_stl):
        raise SystemExit("No existe el archivo: " + ruta_stl)

    # Calcula centros y tamano de la pieza
    centro_masa, centro_geometrico, centro_caja = get_centroid_from_stl(ruta_stl)
    tamano = trimesh.load(ruta_stl, force="mesh").extents

    # Muestra resultados
    print("Centro de masa:", centro_masa)
    print("Centro geometrico:", centro_geometrico)
    print("Centro de la caja:", centro_caja)
    print("Tamano x, y, z (compararlo con la pieza real):", tamano)
