---
sidebar_position: 4
title: "Humanoid Robot Modeling with URDF"
---

# Humanoid Robot Modeling with URDF

## Introduction to URDF

**URDF (Unified Robot Description Format)** is an XML-based format used to describe robot models in ROS. It defines the physical and visual properties of a robot, including its links (rigid bodies), joints (connections between links), and kinematic chains. For humanoid robots, URDF is essential for simulation, visualization, and motion planning.

### Purpose of URDF

URDF serves several critical functions in humanoid robotics:

- **Visualization**: Shows how the robot looks in simulation and visualization tools
- **Kinematics**: Defines how parts of the robot move relative to each other
- **Dynamics**: Provides physical properties for physics simulation
- **Collision Detection**: Specifies which parts might collide during motion
- **Motion Planning**: Enables algorithms to understand the robot's structure

## URDF Structure and Syntax

### Basic URDF Structure

A URDF file is an XML document with a `<robot>` root element containing `<link>` and `<joint>` elements:

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <!-- Links define rigid bodies -->
  <link name="base_link">
    <!-- Visual properties -->
    <visual>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 1"/>
      </material>
    </visual>
    <!-- Collision properties -->
    <collision>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
    </collision>
    <!-- Physical properties -->
    <inertial>
      <mass value="1.0"/>
      <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.01"/>
    </inertial>
  </link>
</robot>
```

### Key URDF Elements

#### Links

A `<link>` represents a rigid body part of the robot:

```xml
<link name="link_name">
  <!-- Visual appearance -->
  <visual>
    <origin xyz="0 0 0" rpy="0 0 0"/>
    <geometry>
      <!-- Shape: box, cylinder, sphere, or mesh -->
    </geometry>
    <material name="material_name">
      <color rgba="r g b a"/>
    </material>
  </visual>

  <!-- Collision geometry -->
  <collision>
    <origin xyz="0 0 0" rpy="0 0 0"/>
    <geometry>
      <!-- Shape: box, cylinder, sphere, or mesh -->
    </geometry>
  </collision>

  <!-- Physical properties -->
  <inertial>
    <mass value="1.0"/>
    <inertia ixx="0.01" ixy="0.0" ixz="0.0" iyy="0.01" iyz="0.0" izz="0.01"/>
  </inertial>
</link>
```

#### Joints

A `<joint>` connects two links with a specific type of motion:

```xml
<joint name="joint_name" type="joint_type">
  <parent link="parent_link_name"/>
  <child link="child_link_name"/>
  <origin xyz="x y z" rpy="roll pitch yaw"/>
  <axis xyz="x y z"/>  <!-- For revolute and prismatic joints -->
  <limit lower="-1.57" upper="1.57" effort="100" velocity="1"/>
</joint>
```

### Joint Types

URDF supports several joint types for different types of motion:

- **`fixed`**: No motion between parent and child links
- **`revolute`**: Rotational motion around a single axis (limited range)
- **`continuous`**: Rotational motion around a single axis (unlimited range)
- **`prismatic`**: Linear motion along a single axis (limited range)
- **`floating`**: 6-DOF motion (rarely used)
- **`planar`**: Motion in a plane (rarely used)

## Links in URDF

### Link Properties

Each link in a humanoid robot model has several important properties:

#### Visual Properties
- **Geometry**: Shape of the link (box, cylinder, sphere, or mesh)
- **Material**: Color and appearance properties
- **Origin**: Position and orientation relative to parent

#### Collision Properties
- **Geometry**: Collision shape (often simplified from visual geometry)
- **Origin**: Position and orientation for collision detection

#### Inertial Properties
- **Mass**: Physical mass of the link
- **Inertia**: Moments and products of inertia (for dynamics simulation)

### Example: Humanoid Body Link

```xml
<link name="torso">
  <visual>
    <origin xyz="0 0 0.25" rpy="0 0 0"/>
    <geometry>
      <box size="0.3 0.2 0.5"/>
    </geometry>
    <material name="white">
      <color rgba="1 1 1 1"/>
    </material>
  </visual>
  <collision>
    <origin xyz="0 0 0.25" rpy="0 0 0"/>
    <geometry>
      <box size="0.3 0.2 0.5"/>
    </geometry>
  </collision>
  <inertial>
    <mass value="5.0"/>
    <inertia ixx="0.1" ixy="0.0" ixz="0.0" iyy="0.1" iyz="0.0" izz="0.1"/>
  </inertial>
</link>
```

## Joints in URDF

### Joint Properties

Joints define how links can move relative to each other:

#### Joint Origin
The `<origin>` element specifies the position and orientation of the joint relative to the parent link.

#### Joint Limits
For revolute and prismatic joints, limits define the range of motion:
- **Lower/Upper**: Position limits
- **Effort**: Maximum effort/torque
- **Velocity**: Maximum velocity

### Example: Humanoid Joint

```xml
<joint name="left_hip_joint" type="revolute">
  <parent link="torso"/>
  <child link="left_thigh"/>
  <origin xyz="0 -0.15 -0.1" rpy="0 0 0"/>
  <axis xyz="0 0 1"/>  <!-- Rotation around Z-axis -->
  <limit lower="-1.57" upper="0.785" effort="100" velocity="1"/>
</joint>
```

## Kinematic Chains

### Understanding Kinematic Chains

A **kinematic chain** is a series of links connected by joints that define how parts of the robot can move. In humanoid robots, common kinematic chains include:

- **Leg chain**: hip → thigh → shin → foot
- **Arm chain**: shoulder → upper_arm → forearm → hand
- **Head chain**: neck → head

### Forward and Inverse Kinematics

- **Forward Kinematics**: Given joint angles, calculate end-effector position
- **Inverse Kinematics**: Given desired end-effector position, calculate required joint angles

### Example: Simple Arm Chain

```xml
<!-- Shoulder joint -->
<joint name="shoulder_joint" type="revolute">
  <parent link="torso"/>
  <child link="upper_arm"/>
  <origin xyz="0.2 0 0.4" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
  <limit lower="-1.57" upper="1.57" effort="50" velocity="2"/>
</joint>

<!-- Elbow joint -->
<joint name="elbow_joint" type="revolute">
  <parent link="upper_arm"/>
  <child link="forearm"/>
  <origin xyz="0 0 -0.3" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
  <limit lower="0" upper="2.356" effort="30" velocity="2"/>
</joint>

<!-- Wrist joint -->
<joint name="wrist_joint" type="revolute">
  <parent link="forearm"/>
  <child link="hand"/>
  <origin xyz="0 0 -0.25" rpy="0 0 0"/>
  <axis xyz="0 1 0"/>
  <limit lower="-1.57" upper="1.57" effort="10" velocity="3"/>
</joint>
```

## URDF Considerations for Humanoid Robots

### Balance and Stability

When modeling humanoid robots, consider:

- **Center of Mass**: Ensure the overall center of mass is stable
- **Foot Design**: Design feet with appropriate size for stability
- **Joint Limits**: Set realistic limits based on human anatomy

### Degrees of Freedom

Humanoid robots typically have multiple degrees of freedom (DOF):

- **Legs**: 6+ DOF each (hip: 3, knee: 1, ankle: 2+)
- **Arms**: 7+ DOF each (shoulder: 3, elbow: 1, wrist: 3+)
- **Head/Neck**: 3+ DOF
- **Trunk**: 3+ DOF (if not fixed)

### Example: Complete Simple Humanoid

```xml
<?xml version="1.0"?>
<robot name="simple_humanoid">
  <!-- Base link (pelvis) -->
  <link name="base_link">
    <visual>
      <origin xyz="0 0 0.1" rpy="0 0 0"/>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
      <material name="light_grey">
        <color rgba="0.7 0.7 0.7 1"/>
      </material>
    </visual>
    <collision>
      <origin xyz="0 0 0.1" rpy="0 0 0"/>
      <geometry>
        <box size="0.2 0.2 0.2"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="3.0"/>
      <inertia ixx="0.02" ixy="0.0" ixz="0.0" iyy="0.02" iyz="0.0" izz="0.02"/>
    </inertial>
  </link>

  <!-- Torso -->
  <link name="torso">
    <visual>
      <origin xyz="0 0 0.3" rpy="0 0 0"/>
      <geometry>
        <box size="0.2 0.2 0.4"/>
      </geometry>
      <material name="white">
        <color rgba="1 1 1 1"/>
      </material>
    </visual>
    <collision>
      <origin xyz="0 0 0.3" rpy="0 0 0"/>
      <geometry>
        <box size="0.2 0.2 0.4"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="5.0"/>
      <inertia ixx="0.1" ixy="0.0" ixz="0.0" iyy="0.1" iyz="0.0" izz="0.1"/>
    </inertial>
  </link>

  <!-- Head -->
  <link name="head">
    <visual>
      <origin xyz="0 0 0.1" rpy="0 0 0"/>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
      <material name="skin">
        <color rgba="0.8 0.6 0.4 1"/>
      </material>
    </visual>
    <collision>
      <origin xyz="0 0 0.1" rpy="0 0 0"/>
      <geometry>
        <sphere radius="0.1"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.0"/>
      <inertia ixx="0.004" ixy="0.0" ixz="0.0" iyy="0.004" iyz="0.0" izz="0.004"/>
    </inertial>
  </link>

  <!-- Left upper leg -->
  <link name="left_upper_leg">
    <visual>
      <origin xyz="0 0 -0.25" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.5" radius="0.05"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 1"/>
      </material>
    </visual>
    <collision>
      <origin xyz="0 0 -0.25" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.5" radius="0.05"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="2.0"/>
      <inertia ixx="0.04" ixy="0.0" ixz="0.0" iyy="0.04" iyz="0.0" izz="0.005"/>
    </inertial>
  </link>

  <!-- Left lower leg -->
  <link name="left_lower_leg">
    <visual>
      <origin xyz="0 0 -0.25" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.5" radius="0.04"/>
      </geometry>
      <material name="blue">
        <color rgba="0 0 1 1"/>
      </material>
    </visual>
    <collision>
      <origin xyz="0 0 -0.25" rpy="0 0 0"/>
      <geometry>
        <cylinder length="0.5" radius="0.04"/>
      </geometry>
    </collision>
    <inertial>
      <mass value="1.5"/>
      <inertia ixx="0.03" ixy="0.0" ixz="0.0" iyy="0.03" iyz="0.0" izz="0.003"/>
    </inertial>
  </link>

  <!-- Joints connecting the links -->
  <joint name="torso_joint" type="fixed">
    <parent link="base_link"/>
    <child link="torso"/>
    <origin xyz="0 0 0.2" rpy="0 0 0"/>
  </joint>

  <joint name="head_joint" type="revolute">
    <parent link="torso"/>
    <child link="head"/>
    <origin xyz="0 0 0.5" rpy="0 0 0"/>
    <axis xyz="0 1 0"/>
    <limit lower="-0.5" upper="0.5" effort="10" velocity="1"/>
  </joint>

  <joint name="left_hip_joint" type="revolute">
    <parent link="base_link"/>
    <child link="left_upper_leg"/>
    <origin xyz="0 -0.1 -0.1" rpy="0 0 0"/>
    <axis xyz="0 0 1"/>
    <limit lower="-1.57" upper="1.57" effort="100" velocity="1"/>
  </joint>

  <joint name="left_knee_joint" type="revolute">
    <parent link="left_upper_leg"/>
    <child link="left_lower_leg"/>
    <origin xyz="0 0 -0.5" rpy="0 0 0"/>
    <axis xyz="0 0 1"/>
    <limit lower="0" upper="2.356" effort="80" velocity="1"/>
  </joint>
</robot>
```

## Working with URDF in ROS 2

### URDF Tools

ROS 2 provides several tools for working with URDF:

- **`check_urdf`**: Validates URDF syntax and structure
- **`rviz2`**: Visualizes URDF models
- **`robot_state_publisher`**: Publishes joint states and transforms
- **`joint_state_publisher`**: Simulates joint state publishing

### Loading URDF in ROS 2

To load and use a URDF in ROS 2:

```python
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from geometry_msgs.msg import TransformStamped
import tf2_ros
import math

class URDFRobotController(Node):
    def __init__(self):
        super().__init__('urdf_robot_controller')

        # Publisher for joint states
        self.joint_pub = self.create_publisher(JointState, 'joint_states', 10)

        # Timer for publishing joint states
        self.timer = self.create_timer(0.1, self.publish_joint_states)

        # Initialize joint names and positions
        self.joint_names = ['head_joint', 'left_hip_joint', 'left_knee_joint']
        self.joint_positions = [0.0, 0.0, 0.0]

        self.get_logger().info('URDF Robot Controller initialized')

    def publish_joint_states(self):
        """Publish joint states for URDF visualization"""
        msg = JointState()
        msg.name = self.joint_names
        msg.position = self.joint_positions
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'base_link'

        self.joint_pub.publish(msg)

        # Simple oscillating motion for demonstration
        time_sec = self.get_clock().now().nanoseconds / 1e9
        self.joint_positions[0] = 0.3 * math.sin(time_sec)  # Head
        self.joint_positions[1] = 0.5 * math.sin(time_sec * 0.5)  # Hip
        self.joint_positions[2] = 0.8 * math.sin(time_sec * 0.5)  # Knee

def main(args=None):
    rclpy.init(args=args)
    controller = URDFRobotController()

    try:
        rclpy.spin(controller)
    except KeyboardInterrupt:
        pass
    finally:
        controller.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## Best Practices for Humanoid URDF

### 1. Start Simple

Begin with a basic model and gradually add complexity:

1. Create a simple kinematic chain
2. Add visual and collision properties
3. Refine inertial properties
4. Add sensors and actuators

### 2. Use Standard Units

- Length: meters
- Mass: kilograms
- Angles: radians
- Time: seconds

### 3. Validate Regularly

Use `check_urdf` to validate your URDF files:

```bash
check_urdf /path/to/your/robot.urdf
```

### 4. Consider Simulation Performance

- Use simple geometric shapes for collision geometry
- Limit the number of extremely small links
- Balance detail with performance requirements

## Summary

URDF is a fundamental component of humanoid robot development in ROS 2. It provides the structural definition that enables:

- Visualization in tools like RViz
- Physics simulation in Gazebo
- Motion planning and control
- Robot state publishing and TF transforms

With a well-structured URDF model, your humanoid robot can be properly simulated, visualized, and controlled within the ROS 2 ecosystem.

In the next section, we'll connect these concepts to show how they integrate with other modules in the digital twins and robotics system.