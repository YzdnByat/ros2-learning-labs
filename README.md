# ROS 2 Learning Labs
![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy-22314E)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04_LTS-E95420)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)

A collection of practical ROS 2 coursework, experiments and learning notes in Python and C++. This repository records the development of robotics software skills, from node-level communication to application integration.

**Environment:** ROS 2 Jazzy · Ubuntu 24.04 LTS · Python 3.12 · C++ · colcon

## Learning roadmap

| Course | Focus | Status |
| --- | --- | --- |
| [01 – ROS 2 Fundamentals](course-01-ros2-fundamentals/) | Nodes, topics, services, custom interfaces, parameters, launch files | Coursework completed; restored source snapshot |
| 02 | Further ROS 2 study | Planned |
| 03 | Further ROS 2 study | Planned |
| 04 | SLAM and localization | Planned |

Subsequent course directories will be added when their exercises are undertaken.

## Course 01

- [ROS 2 workspace](course-01-ros2-fundamentals/ros2_ws/src/): Python and C++ exercises, interface definitions and application launch files.
- [YAML configuration examples](course-01-ros2-fundamentals/yaml_params/): configurable number publisher, LED panel and robot news station.
- [Chapter 5 activity](course-01-ros2-fundamentals/activities/ch5_ws/src/ch5/): separate publisher/subscriber workspace.
- Standalone final project: [Autonomous Turtlesim Pursuit](https://github.com/YzdnByat/ros2-turtlesim-catch-them-all). The link is intended for after the project repository is published.

See the [Course 01 guide](course-01-ros2-fundamentals/README.md) for build and run commands.

## Attribution and scope

Developed while studying *ROS 2 for Beginners* and working through its exercises. The code is organized as a personal educational portfolio, not an official course distribution. Proprietary course lessons, videos and assignment documents are not included. 

The original source archive was incomplete; the [source recovery notes](course-01-ros2-fundamentals/SOURCE_NOTES.md) explain what was retained or recreated. This recovered snapshot has been checked statically, but it has not been rebuilt and run in a ROS 2 Jazzy environment.

The distribution license has not yet been selected. Review source redistribution rights and package metadata before making this repository public.
