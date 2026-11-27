import os
import sys

import trimesh


def get_centroid_from_stl(ruta_stl):
    malla = trimesh.load(ruta_stl, force="mesh")

    if not malla.is_watertight:
        print("AVISO: la malla tiene huecos, los centros pueden no ser confiables.", file=sys.stderr)

    centro_masa = malla.center_mass
    centro_geometrico = malla.centroid
    centro_caja = malla.bounds.mean(axis=0)

    return centro_masa, centro_geometrico, centro_caja


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Uso: python3 GomScanCentros/centrosSTL.py ruta_del_stl")
    ruta_stl = sys.argv[1]

    if not os.path.isfile(ruta_stl):
        raise SystemExit("No existe el archivo: " + ruta_stl)

    centro_masa, centro_geometrico, centro_caja = get_centroid_from_stl(ruta_stl)
    tamano = trimesh.load(ruta_stl, force="mesh").extents

    print("Centro de masa:", centro_masa)
    print("Centro geometrico:", centro_geometrico)
    print("Centro de la caja:", centro_caja)
    print("Tamano x, y, z (compararlo con la pieza real):", tamano)
