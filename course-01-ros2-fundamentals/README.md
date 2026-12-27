# Course 01 — ROS 2 Fundamentals

Practical exercises in distributed robotics software and communication using ROS 2 Jazzy.

## Package overview

| Package | Content |
| --- | --- |
| `my_py_pkg` | Python nodes, timers, topic communication, service clients and servers, parameters |
| `my_cpp_pkg` | C++ nodes, timers and robot news publisher/subscriber |
| `my_robot_interfaces` | Custom messages and service definitions |
| `my_robot_bringup` | XML application launch files |
| `ch5` | Chapter 5 number publisher and counter (separate activity workspace) |

## Build the main workspace

Use Ubuntu 24.04 and ROS 2 Jazzy. Open a fresh terminal so you do not accidentally source another course workspace containing similarly named packages.

From the repository root:

```bash
cd course-01-ros2-fundamentals/ros2_ws
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

If rosdep has not been configured yet, initialize it according to the ROS 2 installation instructions.

## Run examples

### Initial nodes

```bash
ros2 run my_py_pkg py_node
ros2 run my_cpp_pkg cpp_node
```

### Number application

```bash
ros2 launch my_robot_bringup number_app.launch.xml
```

### Robot news application

```bash
ros2 launch my_robot_bringup robot_news.launch.xml
```

### ROS 2 parameters

From the main workspace, with the environment sourced:

```bash
ros2 run my_py_pkg number_publisher --ros-args --params-file ../yaml_params/number_params.yaml
```

The example YAML values correspond to the types and defaults declared in the recovered nodes.

### Service examples

Run an appropriate server and client in separate sourced terminals:

```bash
ros2 run my_py_pkg add_two_ints_server
```

```bash
ros2 run my_py_pkg add_two_ints_client
```

For the LED activity, run `ros2 run my_py_pkg led_panel_states` and `ros2 run my_py_pkg battery_node` in separate terminals.

### Custom interface inspection

```bash
ros2 interface show my_robot_interfaces/msg/HardwareStatus
ros2 interface show my_robot_interfaces/msg/LedPanel
ros2 interface show my_robot_interfaces/srv/SetLed
ros2 interface show my_robot_interfaces/srv/ComputeRectangleArea
```

## Chapter 5 activity

Use a fresh terminal and enter the separate activity workspace, starting from the repository root:

```bash
cd course-01-ros2-fundamentals/activities/ch5_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash
```

Run `ros2 run ch5 number_publisher` and `ros2 run ch5 number_counter` in separate sourced terminals. Do not run these at the same time as the main workspace's number application, because both use the same node and topic names.

## Inspect the ROS graph

```bash
ros2 node list
ros2 topic list
ros2 service list
rqt_graph
```

Refresh the graph after the nodes have started.

## Source snapshot

[Source recovery notes](SOURCE_NOTES.md) identify recovered files, reconstructed build metadata and the example configurations. Original source code has been preserved wherever possible.
