"""[5차시] 파라미터 노드.

- declare_parameter: 초기 선언 (기본값 포함)
- get_parameter().value: 런타임에 값 읽기
- add_on_set_parameters_callback: 외부에서 들어오는 값 검증 → 잘못된 값 거부

값 변경 3가지 방법:
1) ros2 run lec05_action_param param_node --ros-args -p interval:=0.5
2) ros2 run lec05_action_param param_node --ros-args --params-file config/params.yaml
3) 실행 중: ros2 param set /param_node robot_name r2d2
   (거부 확인:  ros2 param set /param_node interval -1.0)
"""

import rclpy
from rclpy.executors import ExternalShutdownException
from rcl_interfaces.msg import SetParametersResult
from rclpy.node import Node


class ParamNode(Node):

    def __init__(self):
        super().__init__('param_node')
        # 초기 선언: 이름 + 기본값
        self.declare_parameter('interval', 1.0)
        self.declare_parameter('robot_name', 'study_bot')

        # 외부에서 값이 바뀌기 전에 호출되는 검증 콜백
        self.add_on_set_parameters_callback(self.validate)

        interval = self.get_parameter('interval').value
        self.timer = self.create_timer(interval, self.on_timer)
        self.get_logger().info(f'파라미터 노드 시작 (interval={interval})')

    def on_timer(self):
        # 매번 읽으므로 ros2 param set 결과가 바로 반영된다
        name = self.get_parameter('robot_name').value
        self.get_logger().info(f'안녕하세요, {name}입니다')

    def validate(self, params):
        """터무니없는 값은 successful=False 로 안전하게 거부한다."""
        for p in params:
            if p.name == 'interval':
                if p.value <= 0.0:
                    return SetParametersResult(
                        successful=False,
                        reason=f'interval은 양수여야 합니다 (받은 값: {p.value})')
                # 검증 통과 → 새 주기로 타이머 교체
                self.timer.cancel()
                self.timer = self.create_timer(p.value, self.on_timer)
                self.get_logger().info(f'interval 변경: {p.value}초')
            elif p.name == 'robot_name':
                if not p.value:
                    return SetParametersResult(
                        successful=False, reason='robot_name은 비울 수 없습니다')
        return SetParametersResult(successful=True)


def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
