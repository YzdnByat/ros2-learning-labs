#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed


class BatteryNode(Node):
    def __init__(self):
        super().__init__("battery")

        self.battery_state_ = "full"
        self.counter_ = 0

        self.client_ = self.create_client(SetLed, "set_led")
        self.timer_ = self.create_timer(1.0, self.callback_battery_state)

        self.get_logger().info("Battery node has been started.")

    def callback_battery_state(self):
        self.counter_ += 1

        if self.battery_state_ == "full" and self.counter_ >= 4:
            self.battery_state_ = "empty"
            self.counter_ = 0
            self.call_set_led(3, True)

        elif self.battery_state_ == "empty" and self.counter_ >= 6:
            self.battery_state_ = "full"
            self.counter_ = 0
            self.call_set_led(3, False)

    def call_set_led(self, led_number, led_stat):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().info("Waiting for Set LED server...")

        request = SetLed.Request()
        request.led_number = led_number
        request.led_stat = led_stat

        future = self.client_.call_async(request)
        future.add_done_callback(self.callback_set_led_response)

    def callback_set_led_response(self, future):
        response = future.result()

        if response.success:
            self.get_logger().info("LED state successfully updated.")
        else:
            self.get_logger().error("Failed to update LED state.")


def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()