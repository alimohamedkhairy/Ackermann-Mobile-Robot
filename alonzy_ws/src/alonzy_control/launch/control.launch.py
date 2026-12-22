from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():

    #-------------------------------------------------------------------------------------------------------
    #                              Creating LaunchDescription and Preparing Utilities
    #-------------------------------------------------------------------------------------------------------

    desc = LaunchDescription()

    #-------------------------------------------------------------------------------------------------------
    #                                     Identifying Actions and Nodes
    #-------------------------------------------------------------------------------------------------------

    ackermann_controller_node = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["ackermann_controller"]
    )

    broadcaster_controller_node = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster"]
    )

    #-------------------------------------------------------------------------------------------------------
    #                                  LaunchDescription Inserting Actions
    #-------------------------------------------------------------------------------------------------------

    desc.add_action(ackermann_controller_node)
    desc.add_action(broadcaster_controller_node)

    return(desc)