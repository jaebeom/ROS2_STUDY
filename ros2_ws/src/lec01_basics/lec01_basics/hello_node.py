"""[1차시] 가장 작은 ROS2 노드.

rclpy.init() → Node 생성 → 로그 출력 → spin() 의 기본 골격을 익힌다.
spin()은 콜백이 등록되어 있지 않아도 노드를 살아있는 상태로 유지하며,
Ctrl+C 로 종료할 때까지 그래프(ros2 node list)에 노드가 보인다.
"""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class HelloNode(Node):

    def __init__(self):
        # 노드 이름은 소문자 + 언더스코어만 사용 (하이픈 금지)
        super().__init__('hello_node')
        self.get_logger().info('안녕하세요! 첫 번째 ROS2 노드입니다.')


def main(args=None):
    rclpy.init(args=args)
    node = HelloNode()
    try:
        rclpy.spin(node)  # 이벤트 루프에 제어를 맡긴다
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
