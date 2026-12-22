import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    #-------------------------------------------------------------------------------------------------------
    #                              Creating LaunchDescription and Preparing Utilities
    #-------------------------------------------------------------------------------------------------------

    desc = LaunchDescription()

    #-------------------------------------------------------------------------------------------------------
    #                                     Identifying Actions and Nodes
    #-------------------------------------------------------------------------------------------------------

    slam_toolbox_launch = IncludeLaunchDescription(PythonLaunchDescriptionSource(
        os.path.join(get_package_share_directory('slam_toolbox'),
        'launch',
        'online_async_launch.py')
    ), launch_arguments={'slam_params_file': os.path.join(get_package_share_directory('alonzy_slam'), 'config', 'slam_settings.yaml')}.items())

    #-------------------------------------------------------------------------------------------------------
    #                                  LaunchDescription Inserting Actions
    #-------------------------------------------------------------------------------------------------------

    desc.add_action(slam_toolbox_launch)

    return desc