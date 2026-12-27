#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import LedPanel
from my_robot_interfaces.srv import SetLed


class LedPanelNode(Node):
    def __init__(self):
        super().__init__("led_panel")

        self.declare_parameter("led_states", [0, 0, 0])
        self.led_states_ = list(self.get_parameter("led_states").value)

        self.led_panel_state_ = self.create_publisher(
            LedPanel, "led_panel_state", 10
        )

        self.server_ = self.create_service(
            SetLed, "set_led", self.callback_set_led
        )

        self.timer_ = self.create_timer(
            1.0, self.call_led_panel_state_publisher
        )

        self.get_logger().info("LED Panel Node has been started.")

    def call_led_panel_state_publisher(self):
        msg = LedPanel()
        msg.led1 = bool(self.led_states_[0])
        msg.led2 = bool(self.led_states_[1])
        msg.led3 = bool(self.led_states_[2])

        self.led_panel_state_.publish(msg)

    def callback_set_led(self, request: SetLed.Request,
                         response: SetLed.Response):

        if request.led_number == 1:
            self.led_states_[0] = int(request.led_stat)
            response.success = True

        elif request.led_number == 2:
            self.led_states_[1] = int(request.led_stat)
            response.success = True

        elif request.led_number == 3:
            self.led_states_[2] = int(request.led_stat)
            response.success = True

        else:
            response.success = False

        return response


def main(args=None):
    rclpy.init(args=args)
    node = LedPanelNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()