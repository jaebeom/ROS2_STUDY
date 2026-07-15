"""[3차시] 토픽 퍼블리셔.

create_publisher 로 발행 창구를 만들고, 타이머 콜백 안에서
커스텀 메시지(RobotStatus)를 채워 주기적으로 발행한다.

'interval' 파라미터로 발행 주기를 바꿀 수 있다 (4차시 launch 데모에서 사용).
"""

import random

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from lec02_interfaces.msg import RobotStatus


class StatusPublisher(Node):

    def __init__(self):
        super().__init__('status_publisher')
        self.declare_parameter('interval', 1.0)
        interval = self.get_parameter('interval').value

        # (메시지 타입, 토픽 이름, 큐 크기)
        self.pub = self.create_publisher(RobotStatus, 'robot_status', 10)
        self.timer = self.create_timer(interval, self.on_timer)
        self.battery = 100.0
        self.get_logger().info(f'{interval}초마다 /robot_status 발행 시작')

    def on_timer(self):
        msg = RobotStatus()
        msg.name = 'study_bot'
        self.battery = max(0.0, self.battery - 0.5)
        msg.battery_percent = self.battery
        msg.state = RobotStatus.STATE_MOVING  # 상수 사용
        msg.position.x = random.uniform(-1.0, 1.0)
        msg.position.y = random.uniform(-1.0, 1.0)
        msg.ranges = [random.uniform(0.2, 5.0) for _ in range(4)]

        self.pub.publish(msg)
        self.get_logger().info(
            f'발행: battery={msg.battery_percent:.1f}% '
            f'pos=({msg.position.x:.2f}, {msg.position.y:.2f})')


def main(args=None):
    rclpy.init(args=args)
    node = StatusPublisher()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
