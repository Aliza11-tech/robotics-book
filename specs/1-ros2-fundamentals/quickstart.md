# Quickstart: ROS 2 Fundamentals for Humanoid Robots

**Feature**: 1-ros2-fundamentals
**Date**: 2025-12-23

## Overview

This quickstart guide provides the essential steps to understand and implement the core concepts covered in the ROS 2 fundamentals module.

## Prerequisites

- Basic Python programming knowledge
- Familiarity with command-line interfaces
- Understanding of basic AI/robotics concepts

## Setup Environment

### 1. Install ROS 2 Humble Hawksbill

Follow the official ROS 2 installation guide for your platform:
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install ros-humble-desktop
source /opt/ros/humble/setup.bash
```

### 2. Install rclpy Python Client Library

```bash
pip3 install rclpy
```

## Core Concepts

### 1. Creating a Simple ROS 2 Node

```python
import rclpy
from rclpy.node import Node

class SimpleAgentNode(Node):
    def __init__(self):
        super().__init__('simple_agent')
        self.get_logger().info('Simple Agent Node Initialized')

def main(args=None):
    rclpy.init(args=args)
    node = SimpleAgentNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### 2. Publisher Example

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class CommandPublisher(Node):
    def __init__(self):
        super().__init__('command_publisher')
        self.publisher = self.create_publisher(String, 'robot_commands', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = 'move_forward'
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    publisher = CommandPublisher()
    rclpy.spin(publisher)
    publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

### 3. Subscriber Example

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class SensorSubscriber(Node):
    def __init__(self):
        super().__init__('sensor_subscriber')
        self.subscription = self.create_subscription(
            JointState,
            'sensor_data',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info(f'Received sensor data for {len(msg.name)} joints')

def main(args=None):
    rclpy.init(args=args)
    subscriber = SensorSubscriber()
    rclpy.spin(subscriber)
    subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## URDF Example

A minimal URDF for a simple humanoid robot link:

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 1"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.0"/>
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.01"/>
    </inertial>
  </link>
</robot>
```

## Running Examples

1. Source ROS 2 environment:
   ```bash
   source /opt/ros/humble/setup.bash
   ```

2. Run the publisher:
   ```bash
   python3 command_publisher.py
   ```

3. In another terminal, run the subscriber:
   ```bash
   python3 sensor_subscriber.py
   ```

## Validation Steps

- Verify that ROS 2 nodes can communicate with each other
- Confirm that Python agents can publish and subscribe to topics
- Ensure URDF files are syntactically correct using `check_urdf` tool
- Test that the documentation builds correctly with Docusaurus

## Next Steps

After completing this quickstart, you should be able to:
- Create basic ROS 2 nodes in Python
- Implement publisher/subscriber patterns
- Understand URDF structure and syntax
- Integrate AI agents with ROS 2 systems