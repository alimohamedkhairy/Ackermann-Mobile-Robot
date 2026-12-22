from launch import LaunchDescription
from launch.actions import TimerAction
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():

    #-------------------------------------------------------------------------------------------------------
    #                              Creating LaunchDescription and Preparing Utilities
    #-------------------------------------------------------------------------------------------------------

    desc = LaunchDescription()

    descriptionPath = FindPackageShare('alonzy_description')

    urdf_path = PathJoinSubstitution([descriptionPath, 'urdf', 'alonzy.urdf.xacro'])
    rviz_settings_path = PathJoinSubstitution([descriptionPath, 'rviz', 'settings.rviz'])

    xacro_path = ParameterValue(
        Command(['xacro ', urdf_path]),
        value_type=str
    )

    #-------------------------------------------------------------------------------------------------------
    #                                     Identifying Actions and Nodes
    #-------------------------------------------------------------------------------------------------------

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': xacro_path
        }]
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_settings_path],
        parameters=[{'use_sim_time': True}]
    )
 
    #-------------------------------------------------------------------------------------------------------
    #                                  LaunchDescription Inserting Actions
    #-------------------------------------------------------------------------------------------------------

    desc.add_action(robot_state_publisher_node)
    desc.add_action(TimerAction(period=1.0, actions=[rviz_node]))
    

    return desc