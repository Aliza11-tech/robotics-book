#!/usr/bin/env python3

"""
Simple ROS 2 Node Example

This is a minimal example of a ROS 2 node using rclpy.
It demonstrates the basic structure of a ROS 2 node with a logger message.
"""

import rclpy
from rclpy.node import Node


class SimpleNode(Node):
    def __init__(self):
        super().__init__('simple_node')
        self.get_logger().info('Simple Node initialized successfully')
        self.get_logger().info('This node demonstrates the basic structure of a ROS 2 node using rclpy.')


def main(args=None):
    rclpy.init(args=args)
    node = SimpleNode()

    try:
        # Keep the node alive
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()