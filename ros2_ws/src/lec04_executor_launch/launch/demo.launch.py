"""[4차시] Launch 파일: 3차시 pub/sub 노드를 한 번에 실행.

- name:       실행 시점에 노드 이름 변경
- remappings: 코드 수정 없이 토픽 경로 재설정 (/robot_status → /fleet/robot1/status)
- parameters: 설정값 주입 (발행 주기 0.5초)

실행: ros2 launch lec04_executor_launch demo.launch.py
확인: ros2 topic list  →  /fleet/robot1/status 가 보인다
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='lec03_topic_service',
            executable='status_publisher',
            name='robot1_publisher',                     # 노드 이름 변경
            parameters=[{'interval': 0.5}],              # 설정값 주입
            remappings=[('robot_status', '/fleet/robot1/status')],
            output='screen',
        ),
        Node(
            package='lec03_topic_service',
            executable='status_subscriber',
            name='robot1_monitor',
            remappings=[('robot_status', '/fleet/robot1/status')],
            output='screen',
        ),
    ])
