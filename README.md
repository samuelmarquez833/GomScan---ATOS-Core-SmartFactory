# GomScan - ATOS Core - Smart Factory

Escáner 3D óptico (GomScan ATOS Core 300) para guiar un brazo robótico: se escanea una pieza, se obtiene su centro a partir del modelo STL y esa posición se envía al robot para que la tome.

Laboratorio de robótica, CETEC, Tec de Monterrey Campus Monterrey (Smart Factory).

## Cómo clonar

```bash
git clone https://github.com/A01385688/GomScan---ATOS-Core-SmartFactory.git
cd GomScan---ATOS-Core-SmartFactory
```

## Predecesor 

Este proyecto es un fork extendido del repositorio original de
[A01385688](https://github.com/A01385688/GomScan---ATOS-Core-SmartFactory).
De ahí viene `GomScanCentros/centrosSTL.py` en su versión básica y los modelos de `GomScanModels/`.

## Qué hay de nuevo aquí

- La función para calcular el centro de la pieza ha sido mejorada.
- Existe un mockup (maqueta de prueba) de calibración. Todavía no está calibrado en la vida real.
- Está la base de la simulación del robot (xArm 5 en Gazebo).

## Estructura de archivos

```
GomScan---ATOS-Core-SmartFactory/
├── GomScanCentros/
│   ├── centrosSTL.py     # Saca el centro de la pieza desde su STL
│   └── calibracion.py    # Pasa un punto del escáner a coordenadas del robot
├── GomScanModels/
│   ├── cube.stl          # Modelo de prueba (cubo)
│   └── donut.stl         # Modelo de prueba (dona)
├── GomScanRobot/
│   └── mover.py          # Mueve el xArm 5 en Gazebo a un punto (x, y, z)
└── README.md
```

Primero vamos con la función de centros.

## La función de centros

Sirve para obtener el centro de una pieza a partir de su archivo STL.

- Se le pasa el STL por la terminal.
- Muestra si la malla tiene huecos y el tamaño de la pieza para comprobar que está en mm.

Para correrla (Se necesita un STL a la mano, por ejemplo los de `GomScanModels/`):

```bash
python3 GomScanCentros/centrosSTL.py GomScanModels/cube.stl
```

## La función de calibración
Punto importante: la matriz de `calibracion.py` es una plantilla, no una medición real. Sirve para probar que el código funciona, pero NO da posiciones válidas para el robot. Para usarla de verdad hay que medir escáner y robot en la vida real y reemplazar esos valores.

¿Calibración?
Convierte un punto medido por el escáner en el mismo punto, pero con los números que entiende el robot.
 
El escáner y el robot miden desde sitios distintos. Cada uno tiene su propio origen (su "0,0,0") y sus ejes pueden apuntar en otra dirección. Así, el mismo centro de la pieza tiene números distintos para el escáner y para el robot, y el robot solo entiende los suyos.

Si el robot está frente a la pieza, lo que él puede alcanzar tiene su origen en un punto y el del escáner está en otro. La calibración hace que los dos compartan el mismo origen y la misma inclinación, y así el robot llega al mismo punto físico que midió el escáner.

Funcionamiento:
Hace dos cosas con una sola multiplicación de matriz 4×4 por el punto `(x, y, z, 1)`:
```
x_nuevo = 0.819·x - 0.573·y + 300
y_nuevo = 0.573·x + 0.819·y - 120
z_nuevo = z + 50
```
- **Girar**: 0.819 es el coseno de 35° y 0.573 es el seno. Mezclar x e y con coseno y seno es la fórmula para girar un punto 35°, y eso alinea la inclinación de los ejes.
- **Trasladar**: 300, -120 y 50 se suman al final (se multiplican por el 1 que se añade al punto). Eso mueve el origen para que quede en el mismo lugar.


Ejemplo de uso
1. Correr la función de centros para obtener las coordenadas del centro:
```bash
python3 GomScanCentros/centrosSTL.py GomScanModels/cube.stl
```
2. Copiar las x, y, z del centro que devuelve y pasárselas a la calibración:
```bash
python3 GomScanCentros/calibracion.py 10 20 30
```
3. Devuelve la posición en mm que debe alcanzar el robot, ya en sus coordenadas.


## La simulación del robot

Sirve para ver en Gazebo cómo un xArm 5 se mueve a un punto (x, y, z) que se le pasa por la terminal.

- Se le pasa el punto por la terminal, en metros y medido desde la base del robot.
- El brazo planea el camino y lo ejecuta en la simulación, con la pinza apuntando hacia abajo.

Esto es posible gracias al repositorio de UFactory: https://github.com/xArm-Developer/xarm_ros2/tree/jazzy

Preparación (solo una vez):
```bash
source /opt/ros/jazzy/setup.bash
colcon build
```
- El primer `source` carga ROS 2 (cambia la ruta si tu instalación es distinta).
- `colcon build` compila los paquetes y crea las carpetas `build/`, `install/` y `log/`.

Para correrla:

1. Cargar los paquetes y abrir la simulación:
```bash
source install/setup.bash
ros2 launch xarm_planner xarm5_planner_gazebo.launch.py gz_type:=gz
```
- `ros2 launch`: arranca varias cosas a la vez.
- `xarm_planner`: la carpeta donde está el archivo.
- `xarm5_planner_gazebo.launch.py`: el archivo que queremos correr.
- `gz_type:=gz`: la versión de Gazebo a usar.

Se abren dos ventanas:
- **Gazebo**: el mundo físico simulado. Ahí está el robot (mesa, suelo, UF_ROBOT) y es el que se mueve.
- **RViz**: un visor del planner (MoveIt). Muestra el modelo del robot y los planes de trayectoria. No lo usamos para nuestro propósito.

2. En una terminal nueva, mandar el punto al robot:
```bash
source install/setup.bash
python3 GomScanRobot/mover.py 0.3 -0.4 0.2
```
- `mover.py` le pide al planner un camino hasta ese punto y luego lo ejecuta, y el brazo se mueve en Gazebo.

Para reiniciar: `Ctrl+C` en la terminal de la simulación y volver a correr los comandos de arriba.



## Nota:

Los módulos están separados a propósito y reciben sus datos por parámetros. Todavía no hay un script que los conecte (centro → calibración → robot).

## Próximos pasos

1. Poner la pieza en Gazebo.
2. Hacer que el robot agarre la pieza.
3. Probar con el robot real.
4. Implementar el funcionamiento de las ruedas.
