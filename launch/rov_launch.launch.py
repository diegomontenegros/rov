import os

from ament_index_python.packages import get_package_share_path
from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node

from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition, UnlessCondition

import xacro

pkg_folder = 'rov'

def generate_launch_description():
    pkg_path = get_package_share_directory(pkg_folder)

    #habilita o deshabilita el GUI para modificar las articulaciones
    gui_arg = DeclareLaunchArgument(name='gui', default_value='true', choices=['true', 'false'], description='Flag to enable joint_state_publisher_gui')

    #almacena el URDF procesado en un diccionario
    # Este diccionario se utiliza para configurar el nodo robot_state_publisher
    # que es responsable de publicar el estado del robot en el topic /robot_state
    # diseñado para leer archivos URDF y publicar el estado del robot
    # Este nodo toma el URDF y lo convierte en un formato que ROS puede entender    
    # y luego publica el estado del robot en el topic /robot_state
    # Este nodo es esencial para que otros nodos puedan interactuar con el robot
    # Por ejemplo, el nodo de control del robot necesita este estado para saber cómo mover las articulaciones
    # y el nodo de visualización necesita este estado para mostrar el robot en RV
    # Este nodo es el corazón del sistema de control del robot
    twist_mux_params = os.path.join(pkg_path,'config','mux_config.yaml')
    
    twist_mux_node = Node(package='twist_mux', 
                    executable='twist_mux',
                    name ='twist_mux_1',
                    parameters=[twist_mux_params],
                    remappings=[('/cmd_vel_out','/twist_mux_out')]
    )
    twist_mux_params2 = os.path.join(pkg_path,'config','mux_config2.yaml')
    
    twist_mux_node2 = Node(package='twist_mux', 
                    executable='twist_mux',
                    name ='twist_mux_2',
                    parameters=[twist_mux_params2],
                    remappings=[('/cmd_vel_out','/inv_kin_mux')]
    ) 
    inverse_kinematics = Node(
        package='rov',
        executable='inverse_kinematics',
        name='inv_kinematic',
        output='screen',
    )
    direct_kinematics = Node(
        package='rov',
        executable='direct_kinematics',
        name='dir_kinematic',
        output='screen',
    )
    translate_node = Node(
        package='rov',
        executable='translate_node',
        name='translate_node',
        output='screen',
    )
    translate_teleop_node = Node(
        package='rov',
        executable='translate_teleop_node',
        name='translate_teleop_node',
        output='screen',
    )

    # Launch!
    return LaunchDescription([
        gui_arg,        
        inverse_kinematics,
        twist_mux_node,
        twist_mux_node2,
        direct_kinematics,
        translate_node,
        translate_teleop_node,
    ])