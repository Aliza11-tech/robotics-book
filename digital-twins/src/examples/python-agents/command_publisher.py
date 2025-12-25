#!/usr/bin/env python3

"""
Command Publisher Example

This example demonstrates how a Python agent can publish commands to ROS 2 topics.
It creates a publisher that sends simple command strings to control a robot.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import time


class CommandPublisher(Node):
    def __init__(self):
        super().__init__('command_publisher')

        # Create a publisher for the robot commands topic
        self.publisher = self.create_publisher(String, 'robot_commands', 10)

        # Create a timer to publish commands periodically
        timer_period = 1.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

        # Command sequence to cycle through
        self.commands = ['move_forward', 'turn_left', 'move_backward', 'turn_right']
        self.command_index = 0

        self.get_logger().info('Command Publisher Node initialized')

    def timer_callback(self):
        """Callback function that publishes commands periodically"""
        msg = String()
        msg.data = self.commands[self.command_index % len(self.commands)]

        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')

        self.command_index += 1


def main(args=None):
    rclpy.init(args=args)
    publisher = CommandPublisher()

    try:
        rclpy.spin(publisher)
    except KeyboardInterrupt:
        pass
    finally:
        publisher.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()