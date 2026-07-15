"""[1차시] 타이머 콜백 연습.

"1초마다 이 함수를 실행해 달라"고 등록만 해두면
spin() 중인 ROS2 엔진이 알아서 콜백을 호출한다 — 이벤트 구동 방식 체감.
"""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class SimpleTimerNode(Node):

    def __init__(self):
        super().__init__('simple_timer_node')
        self.count = 0
        # 1.0초 주기 타이머 등록. 호출은 spin()이 담당한다.
        self.timer = self.create_timer(1.0, self.on_timer)
        self.get_logger().info('타이머 노드 시작 (1초마다 콜백 실행)')

    def on_timer(self):
        self.count += 1
        self.get_logger().info(f'타이머 콜백 {self.count}번째 실행')


def main(args=None):
    rclpy.init(args=args)
    node = SimpleTimerNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
