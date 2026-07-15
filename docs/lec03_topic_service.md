# [3차시] 토픽 & 서비스 — 통신 구현

## 핵심 요약

- **토픽** = 방송처럼 흘려보내는 1:N 단방향.
  - 퍼블리셔: `create_publisher` + 타이머 콜백에서 메시지를 채워 `publish`.
  - 구독자: `create_subscription` — 메시지 도착 때마다 콜백 실행.
- **서비스** = 전화처럼 묻고 답하는 1:1 양방향.
  - 서버: `create_service`, 요청(req) 분석 → 응답(res) 채움 → **반드시 `return res`**.
  - 클라이언트: `wait_for_service` 로 서버 확인 → `call_async` 비동기 요청.

## 실습 코드

| 파일 | 내용 |
|---|---|
| `status_publisher.py` | RobotStatus를 주기 발행 (`interval` 파라미터 지원) |
| `status_subscriber.py` | 수신 콜백 + 배터리 20% 미만이면 warn |
| `position_server.py` | 작업 반경/속도 검증 후 수락·거부 응답 |
| `position_client.py` | call_async → spin_until_future_complete |

## 실행해 보기

```bash
# 터미널 1 / 2 — 토픽
ros2 run lec03_topic_service status_publisher
ros2 run lec03_topic_service status_subscriber

# 터미널 1 / 2 — 서비스
ros2 run lec03_topic_service position_server
ros2 run lec03_topic_service position_client --ros-args -p x:=3.0 -p y:=4.0
ros2 run lec03_topic_service position_client --ros-args -p x:=30.0 -p y:=40.0  # 거부됨

# CLI로도 관찰
ros2 topic echo /robot_status
ros2 service call /set_target_position lec02_interfaces/srv/SetTargetPosition \
  "{target: {x: 1.0, y: 2.0}, speed_limit: 0.3}"
```
