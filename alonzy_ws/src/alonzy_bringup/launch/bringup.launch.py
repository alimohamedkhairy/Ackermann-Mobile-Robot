import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument, TimerAction, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.conditions import IfCondition
from launch.substitutions import PythonExpression, LaunchConfiguration
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node

def generate_launch_description():

    #-------------------------------------------------------------------------------------------------------
    #                              Creating LaunchDescription and Preparing Utilities
    #-------------------------------------------------------------------------------------------------------

    desc = LaunchDescription()

    static = LaunchConfiguration("static")
    cv = LaunchConfiguration("cv")

    static_arg = DeclareLaunchArgument("static", default_value="false")
    cv_arg = DeclareLaunchArgument("cv", default_value="false")

    non_static_condition = PythonExpression(["'", static, "'.lower() == 'false'"])

    #-------------------------------------------------------------------------------------------------------
    #                                     Identifying Actions and Nodes
    #-------------------------------------------------------------------------------------------------------

    desciption_launch = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('alonzy_description'),
        'launch',
        'description.launch.py')
    ))

    gazebo_launch = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('alonzy_gazebo'),
        'launch',
        'gazebo.launch.py')
    ), launch_arguments={'cv' : cv}.items())

    gazebo_spawn = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=['-topic', 'robot_description']
    )

    control_launch = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('alonzy_control'),
        'launch',
        'control.launch.py')
    ))

    localization_launch = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('alonzy_localization'),
        'launch',
        'localization.launch.py')
    ))

    slam_launch = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('alonzy_slam'),
        'launch',
        'slam.launch.py')
    ), condition=IfCondition(non_static_condition))

    nav2_launch = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('alonzy_nav2'),
        'launch',
        'nav2.launch.py')
    ), launch_arguments={'static' : static}.items())

    vision_node = Node(
        package="alonzy_vision",
        executable="vision"
    )

    #-------------------------------------------------------------------------------------------------------
    #                                  LaunchDescription Inserting Actions
    #-------------------------------------------------------------------------------------------------------

    desc.add_action(static_arg)
    desc.add_action(cv_arg)
    desc.add_action(desciption_launch)
    desc.add_action(gazebo_launch)
    desc.add_action(TimerAction(period=3.0, actions=[gazebo_spawn]))
    desc.add_action(RegisterEventHandler(OnProcessExit(target_action=gazebo_spawn, on_exit=[TimerAction(period=1.0, actions=[control_launch])])))
    desc.add_action(TimerAction(period=8.0, actions=[localization_launch]))
    desc.add_action(TimerAction(period=9.0, actions=[slam_launch]))
    desc.add_action(TimerAction(period=11.0, actions=[nav2_launch]))
    desc.add_action(TimerAction(period=13.0, actions=[vision_node]))

    return desc