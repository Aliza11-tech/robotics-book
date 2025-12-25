# Data Model: ROS 2 Fundamentals for Humanoid Robots

**Feature**: 1-ros2-fundamentals
**Date**: 2025-12-23

## Entities

### ROS 2 Node
**Description**: A process that performs computation in the ROS 2 system
**Fields/Properties**:
- Node name (string): Unique identifier for the node
- Node namespace (string): Optional namespace for organization
- Publishers: Collection of topic publishers
- Subscribers: Collection of topic subscribers
- Services: Collection of service servers
- Clients: Collection of service clients

### ROS 2 Topic
**Description**: A named bus over which nodes exchange messages in a publish/subscribe pattern
**Fields/Properties**:
- Topic name (string): Unique identifier for the topic
- Message type: Type definition of messages exchanged
- Publishers: List of nodes publishing to this topic
- Subscribers: List of nodes subscribed to this topic
- QoS profile: Quality of Service settings

### ROS 2 Service
**Description**: A synchronous request/response communication pattern between nodes
**Fields/Properties**:
- Service name (string): Unique identifier for the service
- Request type: Type definition for request messages
- Response type: Type definition for response messages
- Service server: Node providing the service
- Service clients: Nodes requesting the service

### URDF Model
**Description**: XML-based description of robot physical structure
**Fields/Properties**:
- Robot name (string): Name of the robot
- Links: Collection of rigid bodies (physical parts)
- Joints: Collection of connections between links
- Materials: Visual properties for rendering
- Transmissions: Actuator interfaces

### Link
**Description**: A rigid body in the robot structure
**Fields/Properties**:
- Link name (string): Unique identifier for the link
- Inertial: Physical properties (mass, center of mass, inertia)
- Visual: Visual representation (geometry, material)
- Collision: Collision properties (geometry)

### Joint
**Description**: Connection between two links with defined motion
**Fields/Properties**:
- Joint name (string): Unique identifier for the joint
- Joint type: Type of motion (revolute, prismatic, fixed, etc.)
- Parent link: Link the joint is connected to
- Child link: Link that moves relative to parent
- Limits: Range of motion constraints

### Python Agent
**Description**: AI decision-making component using rclpy to communicate with ROS 2
**Fields/Properties**:
- Agent name (string): Identifier for the agent
- Publishers: ROS 2 publishers for command output
- Subscribers: ROS 2 subscribers for sensor input
- Service clients: Service interfaces for synchronous requests
- Decision logic: Core AI algorithm implementation

## Relationships

- **ROS 2 Node** can have multiple **ROS 2 Topics** (publishers/subscribers)
- **ROS 2 Node** can provide multiple **ROS 2 Services** and call multiple service clients
- **URDF Model** contains multiple **Links** and **Joints**
- **Joint** connects exactly two **Links** (parent and child)
- **Python Agent** uses **ROS 2 Node** to communicate with the ROS 2 system