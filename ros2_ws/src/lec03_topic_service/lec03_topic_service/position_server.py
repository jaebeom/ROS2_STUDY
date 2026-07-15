"""[3차시] 서비스 서버.

요청(req)을 분석해 응답(res)을 채우고 반드시 return 해야
클라이언트가 멈추지 않고 대답을 받는다.
"""

import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

from lec02_interfaces.srv import SetTargetPosition

MAX_RANGE = 10.0  # 작업 공간 반경 [m]


class PositionServer(Node):

    def __init__(self):
        super().__init__('position_server')
        self.srv = self.create_service(
            SetTargetPosition, 'set_target_position', self.on_request)
        self.get_logger().info('/set_target_position 서비스 대기 중')

    def on_request(self, req, res):
        dist = math.hypot(req.target.x, req.target.y)
        if dist > MAX_RANGE:
            res.accepted = False
            res.message = f'거부: 목표가 작업 반경({MAX_RANGE}m)을 벗어남 ({dist:.2f}m)'
        elif req.speed_limit <= 0.0:
            res.accepted = False
            res.message = f'거부: 속도 제한은 양수여야 함 ({req.speed_limit})'
        else:
            res.accepted = True
            res.message = (f'수락: ({req.target.x:.2f}, {req.target.y:.2f})로 '
                           f'{req.speed_limit:.2f}m/s 이하로 이동')
        self.get_logger().info(res.message)
        return res  # 반드시 응답을 반환!


def main(args=None):
    rclpy.init(args=args)
    node = PositionServer()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
