"""[3차시] 토픽 구독자.

create_subscription 으로 콜백을 등록해두면
/robot_status 에 메시지가 도착할 때마다 on_msg 가 실행된다.
"""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from lec02_interfaces.msg import RobotStatus

STATE_NAMES = {
    RobotStatus.STATE_IDLE: 'IDLE',
    RobotStatus.STATE_MOVING: 'MOVING',
    RobotStatus.STATE_CHARGING: 'CHARGING',
}


class StatusSubscriber(Node):

    def __init__(self):
        super().__init__('status_subscriber')
        self.sub = self.create_subscription(
            RobotStatus, 'robot_status', self.on_msg, 10)
        self.get_logger().info('/robot_status 구독 시작')

    def on_msg(self, msg: RobotStatus):
        state = STATE_NAMES.get(msg.state, f'UNKNOWN({msg.state})')
        if msg.battery_percent < 20.0:
            self.get_logger().warn(
                f'{msg.name}: 배터리 부족! {msg.battery_percent:.1f}%')
        else:
            self.get_logger().info(
                f'수신: {msg.name} [{state}] battery={msg.battery_percent:.1f}% '
                f'ranges={len(msg.ranges)}개')


def main(args=None):
    rclpy.init(args=args)
    node = StatusSubscriber()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
