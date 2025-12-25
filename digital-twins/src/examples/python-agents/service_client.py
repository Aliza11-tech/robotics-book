#!/usr/bin/env python3

"""
Service Client Example

This example demonstrates how a Python agent can make service calls to ROS 2 services.
It creates a client that calls a simple trigger service periodically.
"""

import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
import time


class ServiceClient(Node):
    def __init__(self):
        super().__init__('service_client')

        # Create a client for the trigger service
        self.cli = self.create_client(Trigger, 'execute_action')

        # Wait for the service to be available
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')

        # Create a timer to call the service periodically
        timer_period = 2.0  # seconds
        self.timer = self.create_timer(timer_period, self.call_service)

        self.request_counter = 0

        self.get_logger().info('Service Client Node initialized')

    def call_service(self):
        """Callback function that calls the service periodically"""
        # Create the request
        request = Trigger.Request()

        # Make the service call
        future = self.cli.call_async(request)

        # Wait for the response
        rclpy.spin_until_future_complete(self, future)

        # Process the response
        response = future.result()
        self.request_counter += 1

        if response:
            self.get_logger().info(
                f'Service call {self.request_counter}: success={response.success}, message="{response.message}"'
            )
        else:
            self.get_logger().error(f'Service call {self.request_counter} failed')


def main(args=None):
    rclpy.init(args=args)
    client = ServiceClient()

    try:
        rclpy.spin(client)
    except KeyboardInterrupt:
        pass
    finally:
        client.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()