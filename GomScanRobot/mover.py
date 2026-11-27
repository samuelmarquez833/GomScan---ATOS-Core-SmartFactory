import sys
import rclpy
from rclpy.node import Node
import time
from xarm_msgs.srv import PlanPose
from xarm_msgs.srv import PlanExec
from geometry_msgs.msg import Pose


def main():

    # Enciende ROS, lee x y z del comando y crea el nodo
    rclpy.init()
    x, y, z = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    nodo = Node('mover')

    # Crea los clientes y espera a que la simulación tenga los servicios
    cliente_plan = nodo.create_client(PlanPose, '/xarm_pose_plan')
    cliente_exec = nodo.create_client(PlanExec, '/xarm_exec_plan')
    cliente_plan.wait_for_service()
    cliente_exec.wait_for_service()

    # Llena la petición con el punto destino y la pinza hacia abajo
    peticion_plan = PlanPose.Request()
    peticion_plan.target.position.x = x
    peticion_plan.target.position.y = y
    peticion_plan.target.position.z = z
    peticion_plan.target.orientation.x = 1.0
    peticion_plan.target.orientation.w = 0.0

    # Pide el plan y espera la respuesta
    futuro = cliente_plan.call_async(peticion_plan)
    rclpy.spin_until_future_complete(nodo, futuro)
    print('plan:', futuro.result().success)

    # Pide ejecutar el plan (aquí se mueve el brazo)
    peticion_exec = PlanExec.Request()
    peticion_exec.wait = True

    futuro = cliente_exec.call_async(peticion_exec)
    rclpy.spin_until_future_complete(nodo, futuro)
    print('exec:', futuro.result().success)

    # Cierra el nodo y apaga ROS
    nodo.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
