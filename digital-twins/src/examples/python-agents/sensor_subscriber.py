#!/usr/bin/env python3

"""
Sensor Subscriber Example

This example demonstrates how a Python agent can subscribe to sensor data from ROS 2 topics.
It listens to a joint state topic and logs the received information.
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


class SensorSubscriber(Node):
    def __init__(self):
        super().__init__('sensor_subscriber')

        # Create a subscription to the joint states topic
        self.subscription = self.create_subscription(
            JointState,
            'joint_states',
            self.joint_state_callback,
            10  # QoS history depth
        )

        # Prevent unused variable warning
        self.subscription

        self.get_logger().info('Sensor Subscriber Node initialized')
        self.get_logger().info('Waiting for joint state messages...')

    def joint_state_callback(self, msg):
        """Callback function that processes incoming joint state messages"""
        self.get_logger().info(f'Received joint state message with {len(msg.name)} joints')

        # Log details about each joint
        for i, (name, position) in enumerate(zip(msg.name, msg.position)):
            velocity = msg.velocity[i] if i < len(msg.velocity) else 0.0
            effort = msg.effort[i] if i < len(msg.effort) else 0.0

            self.get_logger().debug(f'Joint {name}: pos={position:.3f}, vel={velocity:.3f}, effort={effort:.3f}')

        # Example: Detect if any joint is in an extreme position
        extreme_joints = [name for name, pos in zip(msg.name, msg.position) if abs(pos) > 1.5]
        if extreme_joints:
            self.get_logger().warn(f'Extreme joint positions detected: {extreme_joints}')


def main(args=None):
    rclpy.init(args=args)
    subscriber = SensorSubscriber()

    try:
        rclpy.spin(subscriber)
    except KeyboardInterrupt:
        pass
    finally:
        subscriber.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()