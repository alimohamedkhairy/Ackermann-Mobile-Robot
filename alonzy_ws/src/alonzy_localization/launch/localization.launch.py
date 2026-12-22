from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution

def generate_launch_description():

    #-------------------------------------------------------------------------------------------------------
    #                              Creating LaunchDescription and Preparing Utilities
    #-------------------------------------------------------------------------------------------------------

    desc = LaunchDescription()

    config_path = PathJoinSubstitution([FindPackageShare('alonzy_localization'), 'config', 'localization_settings.yaml'])

    #-------------------------------------------------------------------------------------------------------
    #                                     Identifying Actions and Nodes
    #-------------------------------------------------------------------------------------------------------

    localization_node = Node(
        package="robot_localization",
        executable="ekf_node",
        name="ekf_filter_node",
        parameters=[config_path]
    )

    #-------------------------------------------------------------------------------------------------------
    #                                  LaunchDescription Inserting Actions
    #-------------------------------------------------------------------------------------------------------

    desc.add_action(localization_node)

    return desc