---
sidebar_position: 3
title: "Python Agents and ROS 2 Integration"
---

# Python Agents and ROS 2 Integration

## Introduction to rclpy

**rclpy** is the Python client library for ROS 2. It provides the Python API for developing ROS 2 applications, allowing Python-based AI agents to communicate with the ROS 2 system. This integration is crucial for humanoid robotics, as Python is widely used in AI and machine learning applications.

### Why Python for AI Agents?

Python is the preferred language for AI development due to:

- **Rich ecosystem**: Extensive libraries for machine learning, computer vision, and NLP
- **Simplicity**: Easy to prototype and develop complex algorithms
- **Community**: Large community of AI researchers and developers
- **Integration**: Easy integration with ROS 2 through rclpy

## Setting Up Python Agents with ROS 2

### Installation

To use rclpy, you need to have ROS 2 installed (preferably Humble Hawksbill) and then install the Python packages:

```bash
pip3 install rclpy
```

### Basic Node Structure

Every Python agent that communicates with ROS 2 must be structured as a ROS 2 node:

```python
import rclpy
from rclpy.node import Node

class PythonAIAgent(Node):
    def __init__(self):
        super().__init__('python_ai_agent')
        # Initialize publishers, subscribers, services here
        self.get_logger().info('Python AI Agent initialized')

def main(args=None):
    rclpy.init(args=args)
    agent = PythonAIAgent()

    try:
        rclpy.spin(agent)
    except KeyboardInterrupt:
        pass
    finally:
        agent.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Connecting AI Decision Logic to ROS Controllers

### The Bridge Pattern

Python AI agents serve as a bridge between high-level AI decision-making and low-level ROS controllers:

1. **Perception**: Receive sensor data from ROS topics
2. **Decision**: Apply AI algorithms to determine appropriate actions
3. **Action**: Send commands to ROS controllers via topics or services

### Example: Simple Decision Agent

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32
from sensor_msgs.msg import JointState
from std_srvs.srv import Trigger

class SimpleDecisionAgent(Node):
    def __init__(self):
        super().__init__('simple_decision_agent')

        # Publishers for sending commands
        self.command_publisher = self.create_publisher(String, 'robot_commands', 10)

        # Subscribers for receiving sensor data
        self.sensor_subscriber = self.create_subscription(
            JointState,
            'joint_states',
            self.joint_state_callback,
            10
        )

        # Service client for critical actions
        self.action_client = self.create_client(Trigger, 'execute_action')

        # Timer for decision loop
        self.timer = self.create_timer(0.1, self.decision_callback)

        # Internal state
        self.joint_positions = []
        self.action_count = 0

        self.get_logger().info('Simple Decision Agent initialized')

    def joint_state_callback(self, msg):
        """Process joint state data from robot"""
        self.joint_positions = msg.position
        self.get_logger().debug(f'Received {len(msg.position)} joint positions')

    def decision_callback(self):
        """Main decision-making loop"""
        # Simple example: if any joint is at extreme position, move robot
        if self.joint_positions and any(abs(pos) > 1.5 for pos in self.joint_positions):
            self.execute_move_command('move_backward')
        else:
            self.execute_move_command('idle')

    def execute_move_command(self, command):
        """Send command to robot controllers"""
        msg = String()
        msg.data = command
        self.command_publisher.publish(msg)
        self.get_logger().info(f'Published command: {command}')

def main(args=None):
    rclpy.init(args=args)
    agent = SimpleDecisionAgent()

    try:
        rclpy.spin(agent)
    except KeyboardInterrupt:
        pass
    finally:
        agent.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Publishing, Subscribing, and Service Calls from Python

### Publishing Messages

To publish messages from a Python agent to ROS 2 topics:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class CommandPublisherAgent(Node):
    def __init__(self):
        super().__init__('command_publisher_agent')
        # Create publisher with topic name and message type
        self.publisher = self.create_publisher(String, 'robot_commands', 10)

        # Timer to periodically publish messages
        self.timer = self.create_timer(0.5, self.publish_command)

        self.command_sequence = ['move_forward', 'turn_left', 'move_backward', 'turn_right']
        self.command_index = 0

    def publish_command(self):
        """Publish commands in sequence"""
        msg = String()
        msg.data = self.command_sequence[self.command_index % len(self.command_sequence)]
        self.publisher.publish(msg)
        self.get_logger().info(f'Published: {msg.data}')
        self.command_index += 1

def main(args=None):
    rclpy.init(args=args)
    agent = CommandPublisherAgent()

    try:
        rclpy.spin(agent)
    except KeyboardInterrupt:
        pass
    finally:
        agent.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Subscribing to Messages

To subscribe to messages from ROS 2 topics:

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class SensorSubscriberAgent(Node):
    def __init__(self):
        super().__init__('sensor_subscriber_agent')
        # Create subscriber with topic name, message type, and callback
        self.subscription = self.create_subscription(
            JointState,
            'joint_states',
            self.joint_state_callback,
            10  # QoS history depth
        )
        self.subscription  # Prevent unused variable warning

    def joint_state_callback(self, msg):
        """Process incoming joint state messages"""
        self.get_logger().info(f'Received joint states: {len(msg.name)} joints')

        # Process joint data
        for i, (name, pos) in enumerate(zip(msg.name, msg.position)):
            if abs(pos) > 1.0:  # If joint is in extreme position
                self.get_logger().warn(f'Joint {name} at extreme position: {pos}')

def main(args=None):
    rclpy.init(args=args)
    agent = SensorSubscriberAgent()

    try:
        rclpy.spin(agent)
    except KeyboardInterrupt:
        pass
    finally:
        agent.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### Making Service Calls

To make service calls from Python agents:

```python
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
import time

class ServiceClientAgent(Node):
    def __init__(self):
        super().__init__('service_client_agent')
        # Create service client
        self.client = self.create_client(Trigger, 'execute_action')

        # Wait for service to be available
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')

        # Timer to periodically call the service
        self.timer = self.create_timer(2.0, self.call_service)

        self.call_count = 0

    def call_service(self):
        """Call the execute_action service"""
        request = Trigger.Request()

        # Make asynchronous service call
        future = self.client.call_async(request)

        # Wait for response (synchronous)
        rclpy.spin_until_future_complete(self, future)

        response = future.result()
        self.get_logger().info(f'Service call {self.call_count}: success={response.success}, message={response.message}')
        self.call_count += 1

def main(args=None):
    rclpy.init(args=args)
    agent = ServiceClientAgent()

    try:
        rclpy.spin(agent)
    except KeyboardInterrupt:
        pass
    finally:
        agent.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Mapping Agent Outputs to Robot Controllers

### The Control Pipeline

Python AI agents typically follow this control pipeline:

1. **Receive**: Subscribe to sensor topics for environmental information
2. **Process**: Apply AI algorithms to sensor data
3. **Decide**: Determine appropriate actions based on current state
4. **Transmit**: Publish commands or call services to robot controllers

### Example: Complete Integration Pattern

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32
from sensor_msgs.msg import JointState, Image
from std_srvs.srv import SetBool
import numpy as np

class IntegratedAIAgent(Node):
    def __init__(self):
        super().__init__('integrated_ai_agent')

        # Publishers for different types of commands
        self.movement_publisher = self.create_publisher(String, 'robot_commands', 10)
        self.velocity_publisher = self.create_publisher(Float32, 'robot_velocity', 10)

        # Subscribers for sensor data
        self.joint_subscriber = self.create_subscription(
            JointState, 'joint_states', self.joint_callback, 10
        )
        self.image_subscriber = self.create_subscription(
            Image, 'camera/image_raw', self.image_callback, 10
        )

        # Service client for critical operations
        self.emergency_client = self.create_client(SetBool, 'emergency_stop')

        # Decision timer
        self.decision_timer = self.create_timer(0.1, self.decision_loop)

        # Internal state
        self.current_joints = JointState()
        self.image_data = None
        self.safety_mode = False

        self.get_logger().info('Integrated AI Agent initialized')

    def joint_callback(self, msg):
        """Handle joint state updates"""
        self.current_joints = msg

    def image_callback(self, msg):
        """Handle image data (simplified)"""
        self.image_data = msg

    def decision_loop(self):
        """Main AI decision-making loop"""
        if self.safety_check():
            self.safety_mode = True
            self.emergency_stop()
        else:
            self.safety_mode = False
            self.normal_operation()

    def safety_check(self):
        """Check for safety violations"""
        # Example: Check if any joint is in dangerous position
        if self.current_joints.position:
            return any(abs(pos) > 2.5 for pos in self.current_joints.position)
        return False

    def emergency_stop(self):
        """Execute emergency stop"""
        request = SetBool.Request()
        request.data = True
        future = self.emergency_client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        self.get_logger().error('EMERGENCY STOP ACTIVATED')

    def normal_operation(self):
        """Normal operation mode"""
        # Example: Simple movement pattern
        command_msg = String()
        command_msg.data = 'move_forward'
        self.movement_publisher.publish(command_msg)

def main(args=None):
    rclpy.init(args=args)
    agent = IntegratedAIAgent()

    try:
        rclpy.spin(agent)
    except KeyboardInterrupt:
        pass
    finally:
        agent.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Best Practices for Python-ROS 2 Integration

### 1. Error Handling

Always implement proper error handling for ROS 2 communications:

```python
def safe_service_call(self, service_name, request_type, request_data):
    """Safely call a service with error handling"""
    client = self.create_client(request_type, service_name)

    if not client.wait_for_service(timeout_sec=1.0):
        self.get_logger().error(f'Service {service_name} not available')
        return None

    try:
        future = client.call_async(request_data)
        rclpy.spin_until_future_complete(self, future, timeout_sec=5.0)
        return future.result()
    except Exception as e:
        self.get_logger().error(f'Service call failed: {e}')
        return None
```

### 2. Resource Management

Properly clean up resources when the node shuts down:

```python
def destroy_node(self):
    """Clean up resources before node destruction"""
    # Cancel timers
    if hasattr(self, 'decision_timer'):
        self.decision_timer.cancel()

    # Destroy publishers/subscribers
    super().destroy_node()
```

### 3. Performance Considerations

- Use appropriate QoS settings for different types of data
- Consider message throttling for high-frequency topics
- Use threading for computationally expensive AI operations

In the next section, we'll explore how to model humanoid robots using URDF (Unified Robot Description Format).