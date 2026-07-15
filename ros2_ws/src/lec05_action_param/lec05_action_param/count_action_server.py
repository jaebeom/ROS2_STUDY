"""[5차시] 액션 서버.

흐름: 목표 요청 수신 → 수락 여부 판단(goal_callback) →
작업을 수행하며 주기적으로 피드백 발행(publish_feedback) →
성공 표시(goal_handle.succeed()) + 최종 결과 반환.

실행: ros2 run lec05_action_param count_action_server
"""

import time

import rclpy
from rclpy.action import ActionServer, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor, ExternalShutdownException
from rclpy.node import Node

from lec02_interfaces.action import CountUntil


class CountActionServer(Node):

    def __init__(self):
        super().__init__('count_action_server')
        self._server = ActionServer(
            self,
            CountUntil,
            'count_until',
            execute_callback=self.execute_cb,
            goal_callback=self.goal_cb,
            # 실행 콜백이 오래 걸려도 다른 콜백이 막히지 않도록 (4차시 복습)
            callback_group=ReentrantCallbackGroup(),
        )
        self.get_logger().info('/count_until 액션 서버 대기 중')

    def goal_cb(self, goal_request):
        """목표를 받자마자 수락/거부를 판단한다."""
        if goal_request.target_number <= 0 or goal_request.period <= 0.0:
            self.get_logger().warn(
                f'목표 거부: target={goal_request.target_number}, '
                f'period={goal_request.period}')
            return GoalResponse.REJECT
        self.get_logger().info(f'목표 수락: {goal_request.target_number}까지 세기')
        return GoalResponse.ACCEPT

    def execute_cb(self, goal_handle):
        """수락된 목표를 실제로 수행한다 (장시간 작업)."""
        target = goal_handle.request.target_number
        period = goal_handle.request.period
        start = time.monotonic()

        feedback = CountUntil.Feedback()
        for i in range(1, target + 1):
            feedback.current_number = i
            goal_handle.publish_feedback(feedback)  # 진행률 지속 전달
            self.get_logger().info(f'카운트 {i}/{target}')
            time.sleep(period)

        goal_handle.succeed()  # 성공 표시

        result = CountUntil.Result()
        result.reached_number = target
        result.elapsed_time = time.monotonic() - start
        self.get_logger().info(f'완료! {result.elapsed_time:.2f}초 소요')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = CountActionServer()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
