"""[5차시] 액션 클라이언트 — 2단계 비동기.

1단계: send_goal_async 로 목표 발송 → 서버가 수락(accept)했는지 먼저 확인
2단계: get_result_async 로 최종 결과 콜백을 체인 형태로 다시 연결
중간중간 feedback_callback 으로 진행률을 받는다.

실행: ros2 run lec05_action_param count_action_client --ros-args -p target:=5
"""

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.action import ActionClient
from rclpy.node import Node

from lec02_interfaces.action import CountUntil


class CountActionClient(Node):

    def __init__(self):
        super().__init__('count_action_client')
        self.declare_parameter('target', 5)
        self.declare_parameter('period', 0.5)
        self._client = ActionClient(self, CountUntil, 'count_until')

    def send_goal(self):
        self._client.wait_for_server()

        goal = CountUntil.Goal()
        goal.target_number = int(self.get_parameter('target').value)
        goal.period = float(self.get_parameter('period').value)

        self.get_logger().info(f'목표 전송: {goal.target_number}까지 세어줘')
        # 1단계 비동기: 목표 발송
        send_future = self._client.send_goal_async(
            goal, feedback_callback=self.on_feedback)
        send_future.add_done_callback(self.on_goal_response)

    def on_goal_response(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('목표가 거부되었습니다')
            rclpy.shutdown()
            return
        self.get_logger().info('목표 수락됨 — 결과 대기')
        # 2단계 비동기: 결과 콜백 체인 연결
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.on_result)

    def on_feedback(self, feedback_msg):
        self.get_logger().info(f'피드백: 현재 {feedback_msg.feedback.current_number}')

    def on_result(self, future):
        result = future.result().result
        self.get_logger().info(
            f'결과: {result.reached_number}까지 완료 '
            f'({result.elapsed_time:.2f}초 소요)')
        rclpy.shutdown()  # 결과를 받았으니 spin 종료


def main(args=None):
    rclpy.init(args=args)
    node = CountActionClient()
    node.send_goal()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
