#!/usr/bin/env python3
"""Bridge between Webots smart-home devices and ROS 2 topics.

Publishes device states (lights, sensors) to ROS 2 topics using
the naming convention:  /house/{floor}/{room}/{device_type}/{device_id}

Subscribes to command topics to control actuators (lights on/off, dimming).
"""

import yaml
import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, Float32, String


class DeviceBridge(Node):
    """Bridges Webots device nodes to ROS 2 topics."""

    def __init__(self):
        super().__init__('device_bridge')

        self.declare_parameter('devices_config', '')
        config_path = self.get_parameter('devices_config').get_parameter_value().string_value

        if config_path:
            with open(config_path) as f:
                self.config = yaml.safe_load(f)
        else:
            self.config = {'devices': []}
            self.get_logger().warn('No devices config provided — running with empty device list')

        self.publishers = {}
        self.subscribers = {}

        for device in self.config.get('devices', []):
            topic = self._make_topic(device)
            msg_type = self._msg_type(device['type'])

            # State publisher
            pub = self.create_publisher(msg_type, topic + '/state', 10)
            self.publishers[device['id']] = pub

            # Command subscriber (for actuators)
            if device.get('actuator', False):
                sub = self.create_subscription(
                    msg_type, topic + '/command',
                    lambda msg, dev_id=device['id']: self._on_command(dev_id, msg),
                    10,
                )
                self.subscribers[device['id']] = sub

            self.get_logger().info(f"Registered device: {device['id']} -> {topic}")

        # Periodic state update (10 Hz)
        self.timer = self.create_timer(0.1, self._publish_states)
        self.device_states = {}

        self.get_logger().info(
            f'DeviceBridge started with {len(self.publishers)} devices'
        )

    def _make_topic(self, device):
        floor = device.get('floor', 'rdc')
        room = device.get('room', 'unknown')
        dev_type = device.get('type', 'generic')
        dev_id = device['id']
        return f'/house/{floor}/{room}/{dev_type}/{dev_id}'

    def _msg_type(self, device_type):
        if device_type in ('light', 'socket'):
            return Bool
        elif device_type in ('temperature', 'humidity', 'power'):
            return Float32
        return String

    def _on_command(self, device_id, msg):
        self.device_states[device_id] = msg.data
        self.get_logger().info(f'Command received: {device_id} = {msg.data}')

    def _publish_states(self):
        for device in self.config.get('devices', []):
            dev_id = device['id']
            if dev_id in self.publishers:
                msg_type = self._msg_type(device['type'])
                msg = msg_type()
                state = self.device_states.get(dev_id)
                if state is not None:
                    msg.data = state
                elif device['type'] in ('light', 'socket'):
                    msg.data = False
                elif device['type'] in ('temperature',):
                    msg.data = 20.0
                elif device['type'] in ('humidity',):
                    msg.data = 50.0
                elif device['type'] in ('power',):
                    msg.data = 0.0
                else:
                    continue
                self.publishers[dev_id].publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DeviceBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
