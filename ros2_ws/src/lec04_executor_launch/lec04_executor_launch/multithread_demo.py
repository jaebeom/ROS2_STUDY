"""[4차시] 멀티스레드 Executor + ReentrantCallbackGroup 으로 막힘 해결.

1. 재진입 가능한 콜백 그룹을 만들고
2. 타이머 생성 시 callback_group 인자로 지정한 뒤
3. MultiThreadedExecutor 로 spin 하면
slow 가 3초를 잡아먹어도 fast 는 0.5초마다 꼬박꼬박 실행된다.

실행: ros2 run lec04_executor_launch multithread_demo
"""

import time

import rclpy
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor, ExternalShutdownException
from rclpy.node import Node


class MultithreadDemo(Node):

    def __init__(self):
        super().__init__('multithread_demo')
        # 1. 이 그룹의 콜백들은 동시에 병렬 실행될 수 있다
        grp = ReentrantCallbackGroup()
        # 2. 콜백 그룹 지정
        self.create_timer(0.5, self.fast, callback_group=grp)
        self.create_timer(2.0, self.slow, callback_group=grp)
        self.get_logger().info('멀티스레드 데모 시작 — fast가 끊기지 않는 것을 관찰하세요')

    def fast(self):
        self.get_logger().info('[fast] 0.5초 타이머 (slow 중에도 계속 실행)')

    def slow(self):
        self.get_logger().warn('[slow] 무거운 작업 시작 (3초)...')
        time.sleep(3.0)
        self.get_logger().warn('[slow] 작업 끝 — fast는 그동안에도 돌았다!')


def main(args=None):
    rclpy.init(args=args)
    node = MultithreadDemo()
    # 3. 멀티스레드 실행기 적용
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
