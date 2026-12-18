from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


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
            'use_sim_time': use_sim_time,
            'yaml_filename': (
                '~/gobilda/gobilda_ws/src/final_project/'
                'global_map_images/middle_hallway.yaml'
            ),
        }],
    )

    amcl = Node(
        package='nav2_amcl',
        executable='amcl',
        name='amcl',
        output='screen',
        parameters=[{
            'use_sim_time': use_sim_time,
            'base_frame_id': base_frame,
            'odom_frame_id': odom_topic,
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
            'use_sim_time': use_sim_time,
            'autostart': True,
	    'node_names': ['map_server', 'amcl'],
        }],
    )

    local_map = Node(
        package='final_project',
        executable='local_map',  # Change to your setup.py executable name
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

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='True'),
        DeclareLaunchArgument('base_frame', default_value='chassis'),
        DeclareLaunchArgument(
            'odom_topic', default_value='/odom'
        ),
        DeclareLaunchArgument(
            'cmd_vel_topic', default_value='/cmd_vel'
        ),
        local_map,
        astar,
        dwa,
        map_server,
        amcl,
        lifecycle_manager_localization
    ])
