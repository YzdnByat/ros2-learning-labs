#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import SetBool
from functools import partial



class reset_counter_client(Node): 
    def __init__(self):
        super().__init__("reset_counter_client") 
        self.client_ = self.create_client(SetBool, "reset_counter")

    def call_reset_counter(self, reset: bool):
        while not self.client_.wait_for_service(1.0):
                    self.get_logger().info("Waiting for reset service server... ")

        request = SetBool.Request()
        request.data = reset      

        future = self.client_.call_async(request)
        future.add_done_callback(self.callback_reset_counter)

    def callback_reset_counter(self, future):
        response = future.result()
        self.get_logger().info(response.message)         

        


def main(args=None):
    rclpy.init(args=args)
    node = reset_counter_client() 
    node.call_reset_counter(True)
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
