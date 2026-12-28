import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32MultiArray
import threading

class PositionPublisher(Node):

    def __init__(self):
        super().__init__('position_publisher')
        self.publisher_ = self.create_publisher(Int32MultiArray, 'goal_pos', 10)
        self.input_thread = threading.Thread(target=self.timer_callback, daemon=True)
        self.input_thread.start()

    def timer_callback(self):
        while rclpy.ok():
            input1 = input("Enter goal position and steps/sec as format (xx xx): ")
            inputs = [int(x) for x in input1.split()]
            msg = Int32MultiArray()
            msg.data = inputs
            self.publisher_.publish(msg)
            self.get_logger().info(f'Published: "{msg.data[0]}" as goal position at "{msg.data[1]}" steps/sec.')

def main(args=None):
    rclpy.init(args=args)
    position_publisher = PositionPublisher()
    rclpy.spin(position_publisher)
    position_publisher.destroy_node()
    rclpy.shutdown()

    if __name__ == '__main__':
        main()