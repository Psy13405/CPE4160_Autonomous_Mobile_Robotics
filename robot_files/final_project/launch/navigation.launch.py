from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

# Launches complete pipeline of nodes for final project, from mapping to controller
def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')
    odom_topic = LaunchConfiguration('odom_topic')
    cmd_vel_topic = LaunchConfiguration('cmd_vel_topic')
    base_frame = LaunchConfiguration('base_frame')

    map_server = Node(
        package='nav2_map_server',
        executable='map_server',
        name='map_server',
        output='screen',
        parameters=[{
            'use_sim_time': False,
            'yaml_filename': (
                '~/gobilda/gobilda_ws/src/final_project/'
                'global_map_images/final_map.yaml'
            ),
        }],
    )

    amcl = Node(
        package='nav2_amcl',
        executable='amcl',
        name='amcl',
        output='screen',
        parameters=[{
            'use_sim_time': False,
            'base_frame_id': 'base_link',
            'odom_frame_id': 'odom',
            'global_frame_id': 'map',
            'scan_topic': '/scan',
        }],
    )

    lifecycle_manager_localization = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_localization',
        output='screen',
        parameters=[{
            'use_sim_time': False,
            'autostart': True,
	    'node_names': ['map_server', 'amcl'],
        }],
    )

    local_map = Node(
        package='final_project',
        executable='local_map',
        name='local_costmap',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}],
    )

    astar = Node(
        package='final_project',
        executable='astar',
        name='astar_planner',
        output='screen',
        parameters=[{'use_sim_time': use_sim_time}],
    )

    dwa = Node(
        package='final_project',
        executable='dwa',
        name='dwa_controller',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'base_frame': base_frame,
            'odom_topic': odom_topic,
            'cmd_vel_topic': cmd_vel_topic,
        }],
    )

    # Default values to avoid repeatedly passing command line arguments
    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        DeclareLaunchArgument('base_frame', default_value='base_link'),
        DeclareLaunchArgument(
            'odom_topic', default_value='/gobilda_base_controller/odom'
        ),
        DeclareLaunchArgument(
            'cmd_vel_topic', default_value='/gobilda/cmd_vel'
        ),
        local_map,
        astar,
        dwa,
        map_server,
        amcl,
        lifecycle_manager_localization
    ])
