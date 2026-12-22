import os
from launch import LaunchDescription
from launch.actions import SetEnvironmentVariable, IncludeLaunchDescription, DeclareLaunchArgument
from launch.substitutions import PathJoinSubstitution, PythonExpression, LaunchConfiguration
from launch_ros.actions import Node
from launch.conditions import IfCondition, UnlessCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():


    #-------------------------------------------------------------------------------------------------------
    #                              Creating LaunchDescription and Preparing Utilities
    #-------------------------------------------------------------------------------------------------------

    desc = LaunchDescription()

    cv_arg = DeclareLaunchArgument("cv", default_value="false")

    cv = LaunchConfiguration("cv")

    cv_condition = PythonExpression(['"', cv, '".lower() == "true"'])

    gazeboPath = get_package_share_directory('alonzy_gazebo')
    descriptionPath = get_package_share_directory('alonzy_description')

    gazebo_resource_path_default = os.environ.get('GZ_SIM_RESOURCE_PATH', '')
    gazebo_resource_path_models = os.path.join(gazeboPath, 'models')
    gazebo_resource_path_robot_models = os.path.dirname(descriptionPath)

    gazebo_world1_path = os.path.join(gazeboPath, 'worlds', 'maze_world_1.sdf')
    gazebo_world2_path = os.path.join(gazeboPath, 'worlds', 'indoor_world_with_qr_codes.sdf')

    if gazebo_resource_path_default:
        gazebo_final_resource_path = f"{gazebo_resource_path_default}:{gazebo_resource_path_models}:{gazebo_resource_path_robot_models}"
    else:
        gazebo_final_resource_path = gazebo_resource_path_models + ':' + gazebo_resource_path_robot_models

    #-------------------------------------------------------------------------------------------------------
    #                                     Identifying Actions and Nodes
    #-------------------------------------------------------------------------------------------------------

    gazebo_environment = SetEnvironmentVariable(
        name='GZ_SIM_RESOURCE_PATH',
        value=gazebo_final_resource_path
    )

    gazebo1_sim = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('ros_gz_sim'),
        'launch',
        'gz_sim.launch.py')
    ),
        condition=UnlessCondition(cv_condition),
        launch_arguments={'gz_args': f'-r {gazebo_world1_path} --gui-config {os.path.join(gazeboPath, 'gazebo', 'settings.config')}'}.items(),
    )

    gazebo2_sim = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('ros_gz_sim'),
        'launch',
        'gz_sim.launch.py')
    ),
        condition=IfCondition(cv_condition),
        launch_arguments={'gz_args': f'-r {gazebo_world2_path} --gui-config {os.path.join(gazeboPath, 'gazebo', 'settings.config')}'}.items(),
    )

    ros2_gz_bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=['/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
                   '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU',
                   '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
                   '/camera/raw_image@sensor_msgs/msg/Image[gz.msgs.Image',
                   '/camera/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo']
    )

    #-------------------------------------------------------------------------------------------------------
    #                                  LaunchDescription Inserting Actions
    #-------------------------------------------------------------------------------------------------------

    desc.add_action(cv_arg)
    desc.add_action(gazebo_environment)
    desc.add_action(gazebo1_sim)
    desc.add_action(gazebo2_sim)
    desc.add_action(ros2_gz_bridge)
    
    return desc