import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch.conditions import IfCondition, UnlessCondition
from launch_ros.actions import Node
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    #-------------------------------------------------------------------------------------------------------
    #                              Creating LaunchDescription and Preparing Utilities
    #-------------------------------------------------------------------------------------------------------

    desc = LaunchDescription()
    
    static = LaunchConfiguration("static")
    cv = LaunchConfiguration("cv")

    static_arg = DeclareLaunchArgument("static", default_value="false")
    cv_arg = DeclareLaunchArgument("cv", default_value="false")

    static_condition = PythonExpression(["'", static, "'.lower() == 'true'"])
    cv_static_condition = PythonExpression(["'", cv, "'.lower() == 'true' and '", static, "'.lower() == 'true'"])

    nav2_config_path = get_package_share_directory('alonzy_nav2')
    slam_path = get_package_share_directory('alonzy_slam')

    #-------------------------------------------------------------------------------------------------------
    #                                     Identifying Actions and Nodes
    #-------------------------------------------------------------------------------------------------------

    bt_navigator_node = Node(
        package="nav2_bt_navigator",
        executable="bt_navigator",
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml'),
                    {"default_nav_to_pose_bt_xml": os.path.join(nav2_config_path, 'config', 'navigate_to_pose_w_replanning_and_recovery.xml')}]
    )

    planner_node = Node(
        package="nav2_planner",
        executable="planner_server",
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml')]    
    )

    controller_node = Node(
        package="nav2_controller",
        executable="controller_server",
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml')]
    )

    behavior_node = Node(
        package="nav2_behaviors",
        executable="behavior_server",
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml')]
    )

    smoother_node = Node(
        package="nav2_velocity_smoother",
        executable="velocity_smoother",
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml')]
    )

    collision_node = Node(
        package="nav2_collision_monitor",
        executable="collision_monitor",
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml')],
        remappings=[('/cmd_vel', '/ackermann_controller/reference')]
    )

    map1_node = Node(
        package="nav2_map_server",
        executable="map_server",
        condition=IfCondition(cv_static_condition),
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml'),
                    {"yaml_filename": os.path.join(slam_path, 'maps', 'indoor_map.yaml')}]
    )

    map2_node = Node(
        package="nav2_map_server",
        executable="map_server",
        condition=UnlessCondition(cv_static_condition),
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml'),
                    {"yaml_filename": os.path.join(slam_path, 'maps', 'maze_map.yaml')}]
    )


    amcl_node = Node(
        package="nav2_amcl",
        executable="amcl",
        condition=IfCondition(static_condition),
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml')]
    )
 
    nodes = ["bt_navigator", 
             "behavior_server", 
             "planner_server", 
             "controller_server", 
             "velocity_smoother", 
             "collision_monitor"]

    lifecycle_map_node = Node(
        package="nav2_lifecycle_manager",
        executable="lifecycle_manager",
        condition=IfCondition(static_condition),
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml'),
                    {"node_names": ["map_server", "amcl"] + nodes,
                     "autostart": True,
                     "use_sim_time": True}]
    )

    lifecycle_node = Node(
        package="nav2_lifecycle_manager",
        executable="lifecycle_manager",
        condition=UnlessCondition(static_condition),
        parameters=[os.path.join(nav2_config_path, 'config', 'nav2_parameters.yaml'),
                    {"node_names": nodes,
                     "autostart": True,
                     "use_sim_time": True}]
    )

    #-------------------------------------------------------------------------------------------------------
    #                                  LaunchDescription Inserting Actions
    #-------------------------------------------------------------------------------------------------------
    
    desc.add_action(static_arg)
    desc.add_action(cv_arg)
    desc.add_action(map1_node)
    desc.add_action(map2_node)
    desc.add_action(amcl_node)
    desc.add_action(bt_navigator_node)
    desc.add_action(planner_node)
    desc.add_action(controller_node)
    desc.add_action(behavior_node)
    desc.add_action(smoother_node)
    desc.add_action(collision_node)
    desc.add_action(lifecycle_map_node)
    desc.add_action(lifecycle_node)

    return desc