# ROS2_STUDY

ROS2 프로그래밍 입문 (1~5차시) 학습·실습 저장소. ROS2 **Jazzy** 기준.

## 구조

```
ROS2_STUDY/
├── docs/                        # 차시별 핵심 정리 + 실행 명령어
├── scripts/setup_env.sh         # ROS2 환경 활성화 헬퍼 (RoboStack/micromamba)
└── ros2_ws/                     # 콜콘 워크스페이스 (build/install/log는 .gitignore)
    └── src/
        ├── lec01_basics/            # [1차시] 최소 노드, 타이머 콜백 (ament_python)
        ├── lec02_interfaces/        # [2차시] msg/srv/action 정의 (ament_cmake)
        ├── lec03_topic_service/     # [3차시] 퍼블리셔/구독자, 서비스 서버/클라이언트
        ├── lec04_executor_launch/   # [4차시] Executor·콜백그룹, launch 파일
        └── lec05_action_param/      # [5차시] 액션 서버/클라이언트, 파라미터
```

## 시작하기

```bash
# 1. 환경 활성화 (ROS2가 없다면 docs/setup_robostack.md 참고)
source scripts/setup_env.sh

# 2. 빌드 (심링크: 파이썬 수정이 재빌드 없이 반영됨)
cd ros2_ws
colcon build --symlink-install

# 3. 오버레이 켜기
source install/setup.bash

# 4. 첫 노드 실행
ros2 run lec01_basics hello_node
```

## 차시별 노트

| 차시 | 주제 | 노트 | 패키지 |
|---|---|---|---|
| 1 | 개발환경 & 패키지 구조 | [docs/lec01_basics.md](docs/lec01_basics.md) | `lec01_basics` |
| 2 | 커스텀 인터페이스 (msg/srv/action) | [docs/lec02_interfaces.md](docs/lec02_interfaces.md) | `lec02_interfaces` |
| 3 | 토픽 & 서비스 통신 | [docs/lec03_topic_service.md](docs/lec03_topic_service.md) | `lec03_topic_service` |
| 4 | Executor & Launch | [docs/lec04_executor_launch.md](docs/lec04_executor_launch.md) | `lec04_executor_launch` |
| 5 | 액션 & 파라미터 | [docs/lec05_action_param.md](docs/lec05_action_param.md) | `lec05_action_param` |

## 자주 쓰는 루틴

```bash
colcon build --symlink-install --packages-select <패키지>   # 특정 패키지만 빌드
ros2 node list / ros2 topic list / ros2 topic echo <토픽>   # 그래프 관찰
ros2 interface show lec02_interfaces/msg/RobotStatus        # 인터페이스 확인
ros2 launch lec04_executor_launch demo.launch.py            # 일괄 실행
```
