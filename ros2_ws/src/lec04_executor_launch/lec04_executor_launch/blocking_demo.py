"""[4차시] 콜백 막힘 문제 재현 (SingleThreadedExecutor).

rclpy.spin(node)은 기본적으로 단일 창구(스레드 하나)로 동작한다.
slow 콜백이 3초를 잡아먹는 동안 0.5초짜리 fast 타이머도 같이 멈추는 것을
로그 타임스탬프로 확인해 보자.

실행: ros2 run lec04_executor_launch blocking_demo
"""

import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class BlockingDemo(Node):

    def __init__(self):
        super().__init__('blocking_demo')
        self.create_timer(0.5, self.fast)
        self.create_timer(2.0, self.slow)
        self.get_logger().info('단일 스레드 데모 시작 — fast가 끊기는 것을 관찰하세요')

    def fast(self):
        self.get_logger().info('[fast] 0.5초 타이머 (밀리지 않아야 정상)')

    def slow(self):
        self.get_logger().warn('[slow] 무거운 작업 시작 (3초 동안 창구 독점)...')
        time.sleep(3.0)  # 무거운 연산/대기를 흉내
        self.get_logger().warn('[slow] 작업 끝 — 이 사이 fast가 전부 밀렸다!')


def main(args=None):
    rclpy.init(args=args)
    node = BlockingDemo()
    try:
        rclpy.spin(node)  # 기본 = SingleThreadedExecutor
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
