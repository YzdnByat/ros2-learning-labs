#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool


class NumberCounterNode(Node): 
    def __init__(self):
        super().__init__("number_counter")
        self.counter_ = 0
        self.subscriber_ = self.create_subscription(Int64, "number",
                                                    self.callback_number_count, 10)
        self.publisher_ = self.create_publisher(Int64, "number_count", 10)
        self.reset_service_ = self.create_service(SetBool, "reset_counter", 
                                                  self.callback_reset_counter)
        self.get_logger().info("The subsriction & publisher node has been started ... ")


    def callback_number_count(self, msg:Int64):
        self.get_logger().info(f"Received: {msg.data}")
        self.counter_ += 2
        msg_out = Int64()
        msg_out.data = self.counter_
        self.publisher_.publish(msg_out)


    def callback_reset_counter(self, request: SetBool.Request, response: SetBool.Response):
        if request.data == True:
            self.counter_ = 0
            response.success = True
            response.message = "Counter has been successfully set 0."

        else: 
            response.success = False
            response.message = "Counter failed to be set 0."

        return response



def main(args=None):
    rclpy.init(args=args)
    node = NumberCounterNode() 
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
