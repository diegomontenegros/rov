import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Joy

class MergeTwistWithButton(Node):
    def __init__(self):
        super().__init__('merge_twist_with_button')
        self.sub_joy = self.create_subscription(Joy, 'joy', self.joy_callback, 10)
        self.sub_twist = self.create_subscription(Twist, 'cmd_vel_joy', self.twist_callback, 10)
        self.pub = self.create_publisher(Twist, 'cmd_vel_joy_modified', 10)

        self.last_twist = Twist()
        self.last_button_state = 0
        self.button_index = 7
        self.scale = 1.0

    def joy_callback(self, msg):
        # Guardamos el estado actual del botón 8 (índice 7)
        self.last_button_state = msg.buttons[self.button_index]

    def twist_callback(self, msg):
        # Clonamos el twist original
        twist = Twist()
        twist.linear = msg.linear
        twist.angular = msg.angular

        # Solo modificamos angular.x
        twist.angular.x = self.scale if self.last_button_state else 0.0

        # Publicamos el resultado
        self.pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = MergeTwistWithButton()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
