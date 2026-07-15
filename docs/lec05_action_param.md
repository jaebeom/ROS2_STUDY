# [5차시] 액션 & 파라미터 — 장시간 작업 & 런타임 설정

## 핵심 요약

### 액션
- 수 분씩 걸리는 작업을 서비스로 처리하면 응답 대기에 묶인다 → **액션** 사용.
- `.action` 3부 구조: 목표(Goal) → 결과(Result) → 피드백(Feedback).
- 서버 흐름: 목표 수신 → 수락 판단(`goal_callback`) → 작업하며
  `publish_feedback` → `goal_handle.succeed()` + 결과 반환.
- 클라이언트 2단계 비동기: `send_goal_async` → 수락(accept) 확인 →
  `get_result_async` 콜백을 체인으로 연결.

### 파라미터
- 설정값을 하드코딩하지 않고 실행 중 바꿀 수 있는 '손잡이'.
- `declare_parameter('이름', 기본값)` / `get_parameter('이름').value`
- 값 변경 3가지: ① `--ros-args -p 이름:=값` ② YAML 파일 ③ `ros2 param set`
- `add_on_set_parameters_callback` 으로 잘못된 값은
  `SetParametersResult(successful=False)` 로 거부.

## 실습 코드

| 파일 | 내용 |
|---|---|
| `count_action_server.py` | 수락 판단 + 피드백 발행 + succeed |
| `count_action_client.py` | 2단계 비동기 콜백 체인 |
| `param_node.py` | 선언/읽기/검증 콜백 + 타이머 주기 실시간 교체 |
| `config/params.yaml` | YAML 일괄 설정 예시 |

## 실행해 보기

```bash
# 액션 — 터미널 1 / 2
ros2 run lec05_action_param count_action_server
ros2 run lec05_action_param count_action_client --ros-args -p target:=5 -p period:=0.5

# CLI로도 목표 전송 가능
ros2 action send_goal --feedback /count_until \
  lec02_interfaces/action/CountUntil "{target_number: 3, period: 0.5}"

# 파라미터 — 터미널 1 / 2
ros2 run lec05_action_param param_node
ros2 param set /param_node robot_name r2d2      # 성공, 로그에 바로 반영
ros2 param set /param_node interval -- -1.0     # 검증 콜백이 거부
ros2 param set /param_node interval 0.5         # 타이머 주기 즉시 변경

# YAML 일괄 설정
ros2 run lec05_action_param param_node --ros-args \
  --params-file ros2_ws/src/lec05_action_param/config/params.yaml
```
