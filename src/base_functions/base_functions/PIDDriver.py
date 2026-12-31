import time
import rclpy
from rclpy.node import Node
from std_msgs.msg import *
import RPi.GPIO as GPIO

STEP_PIN = 17
DIR_PIN = 18

class PositionMotorDriver(Node):

    def __init__(self):
        self.current_pos = 0
        super().__init__('position_motordriver')
        self.pub_current = self.create_publisher(Int32, 'current_pos', 10)
        self.pub_delay = self.create_publisher(Float32, 'delay', 10)

        self.sub_current = self.create_subscription(Int32, 'current_pos', self.read_current_pos, 10)
        self.sub_goal = self.create_subscription(Int32MultiArray, 'goal_pos', self.motor_callback, 10)
        # self.get_logger().info('(position, steps/sec)')

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(STEP_PIN, GPIO.OUT)
        GPIO.setup(DIR_PIN, GPIO.OUT)
        GPIO.output(DIR_PIN, GPIO.HIGH)

        timer_period = 0.5
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.counter = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Counting: %d' % self.counter
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.counter += 1

    def read_current_pos(self, msg):
        self.current_pos = msg.data

    def motor_callback(self, msg):
        goalPos = msg.data[0]
        kP = 10

        error = goalPos - self.current_pos        

        direction = GPIO.HIGH if error >= 0 else GPIO.LOW
        GPIO.output(DIR_PIN, direction)
        outmsg = Int32()
        
        while(True):
            for i in range(abs(error)):
                error = abs(goalPos - self.current_pos)
                pValue = kP * error
                motorSpeed = pValue
                motorSpeed = max(300, min(motorSpeed, 2000))
                delay = 1/(2*motorSpeed)
                delayMsg = Float32()
                delayMsg.data = delay
                self.pub_delay.publish(delayMsg)
                self.get_logger().info('inshallah we summon the power of Dean')

                GPIO.output(STEP_PIN, GPIO.HIGH)
                time.sleep(delay)
                GPIO.output(STEP_PIN, GPIO.LOW)
                time.sleep(delay)

                self.current_pos += 1 if error >= 0 else -1
                outmsg.data = self.current_pos
                self.pub_current.publish(outmsg)
            goalPos *= -1

            delay(2)


    def destroy_node(self):
        GPIO.cleanup()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    position_publisher = PositionMotorDriver()
    rclpy.spin(position_publisher)
    position_publisher.destroy_node()
    rclpy.shutdown()

    if __name__ == '__main__':
        main()