# [4차시] rclpy 이해 — Executor & Multi-Thread & Launch

## 핵심 요약

- `rclpy.spin(node)` 기본값 = **SingleThreadedExecutor** (창구 하나).
  한 콜백이 오래 걸리면(무거운 연산, `time.sleep`) 다른 콜백이 전부 밀린다.
- 해결: **ReentrantCallbackGroup**(그룹 내 콜백 동시 실행 허용)
  + **MultiThreadedExecutor**.
- MutuallyExclusiveCallbackGroup(기본)은 그룹 내 한 번에 하나만 실행.
- **Launch**: 파일 하나로 여러 노드 일괄 실행 + 이름 변경(`name`),
  토픽 재설정(`remappings`), 설정값 주입(`parameters`)을 코드 수정 없이 처리.
- 주의: `.launch.py`는 `setup.py`의 `data_files`에 등록해야 빌드 시 복사된다.

## 실습 코드

| 파일 | 내용 |
|---|---|
| `blocking_demo.py` | slow(3초 sleep)가 fast(0.5초)를 막는 문제 재현 |
| `multithread_demo.py` | 콜백 그룹 + 멀티스레드 실행기로 해결 |
| `launch/demo.launch.py` | 3차시 pub/sub을 리매핑·리네임·파라미터와 함께 일괄 실행 |

## 실행해 보기

```bash
# 문제 재현: slow가 도는 3초 동안 [fast] 로그가 끊긴다
ros2 run lec04_executor_launch blocking_demo

# 해결: slow 중에도 [fast]가 0.5초마다 계속 찍힌다
ros2 run lec04_executor_launch multithread_demo

# launch — 노드 2개 일괄 실행
ros2 launch lec04_executor_launch demo.launch.py
# 다른 터미널에서: 리매핑된 토픽 확인
ros2 topic list        # → /fleet/robot1/status
ros2 node list         # → /robot1_publisher, /robot1_monitor
```

로그의 타임스탬프를 비교하면 두 데모의 차이가 한눈에 보인다.
