"""Launch Webots smart-home digital twin with ROS 2 device bridge."""

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    pkg_share = get_package_share_directory('smarthome_twin')

    # Path to Webots world (relative to repo root)
    world_file = os.path.join(
        os.path.dirname(pkg_share),  # share/
        '..', '..', '..',           # back to repo root
        'webots', 'worlds', 'pavillon.wbt',
    )

    devices_config = os.path.join(pkg_share, 'config', 'devices.yaml')

    device_bridge = Node(
        package='smarthome_twin',
        executable='device_bridge',
        name='device_bridge',
        parameters=[{'devices_config': devices_config}],
        output='screen',
    )

    return LaunchDescription([
        device_bridge,
    ])
