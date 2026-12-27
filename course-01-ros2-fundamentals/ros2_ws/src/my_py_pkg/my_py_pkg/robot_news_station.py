#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String


class RobotNewsStationNode (Node):
    def __init__(self):
        super().__init__("robot_news_station")
        self.declare_parameter("robot_name", "C3PO")
        self.robot_name_ = self.get_parameter("robot_name").value
        self.declare_parameter("timer_period", 1.0)
        self.timer_period_ = self.get_parameter("timer_period").value

        self.publisher_ = self.create_publisher(String, "robot_news", 10)
        self.timer_ = self.create_timer(self.timer_period_, self.publish_news_)
        self.get_logger().info("Robot News Station Has Been Started. ")

    def publish_news_(self):
        msg = String()
        msg.data = "Hi, This is "+ self.robot_name_ +" from the robot news station."
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    
    node = RobotNewsStationNode()
    rclpy.spin(node)

    rclpy.shutdown()

if __name__ == "__main__":
    main()
