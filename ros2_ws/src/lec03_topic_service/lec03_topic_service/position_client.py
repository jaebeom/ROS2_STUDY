"""[3차시] 서비스 클라이언트.

wait_for_service 로 서버가 켜져 있는지 확인한 뒤
call_async 로 비동기 요청을 보내고 응답을 기다린다.

사용 예:
  ros2 run lec03_topic_service position_client --ros-args -p x:=3.0 -p y:=4.0
"""

import rclpy
from rclpy.node import Node

from lec02_interfaces.srv import SetTargetPosition


class PositionClient(Node):

    def __init__(self):
        super().__init__('position_client')
        self.declare_parameter('x', 2.0)
        self.declare_parameter('y', 1.0)
        self.declare_parameter('speed_limit', 0.5)
        self.cli = self.create_client(SetTargetPosition, 'set_target_position')

    def send_request(self):
        # 서버가 켜질 때까지 1초 간격으로 안전하게 대기
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('서버 대기 중...')

        req = SetTargetPosition.Request()
        req.target.x = float(self.get_parameter('x').value)
        req.target.y = float(self.get_parameter('y').value)
        req.speed_limit = float(self.get_parameter('speed_limit').value)

        self.get_logger().info(f'요청 전송: ({req.target.x}, {req.target.y})')
        return self.cli.call_async(req)  # 비동기 요청 → future 반환


def main(args=None):
    rclpy.init(args=args)
    node = PositionClient()
    future = node.send_request()
    rclpy.spin_until_future_complete(node, future)  # 응답이 올 때까지만 spin

    res = future.result()
    node.get_logger().info(f'응답 수신: accepted={res.accepted}, "{res.message}"')

    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == '__main__':
    main()
