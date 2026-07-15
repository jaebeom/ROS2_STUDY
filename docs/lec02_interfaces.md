# [2차시] 인터페이스 패키지 — 데이터 형식(계약서) 정의

## 핵심 요약

- 표준 메시지만으로는 '이름 + 배터리 + 위치'를 안전하게 한 번에 못 보낸다
  → 커스텀 형식을 직접 설계한다.
- **`.msg`**: 토픽용. 한 줄에 `타입 이름`.
- **`.srv`**: 서비스용. `---` 위는 요청(Request), 아래는 응답(Response).
- **`.action`**: 액션용. `---` 두 개로 목표(Goal) / 결과(Result) / 피드백(Feedback) 3부 구조.
- 문법: 가변 배열 `float32[] ranges`, 중첩 `geometry_msgs/Point position`,
  상수 `int32 STATE_IDLE=0`.
- 인터페이스 패키지는 반드시 **`ament_cmake`** 타입 (`rosidl` 코드 생성기가 CMake에서 동작).

## 이 패키지의 인터페이스

| 파일 | 용도 |
|---|---|
| `msg/RobotStatus.msg` | 상수 + 중첩(Point) + 가변 배열을 모두 담은 상태 메시지 |
| `srv/SetTargetPosition.srv` | 목표 위치 요청 → 수락/거부 응답 |
| `action/CountUntil.action` | 5차시 액션 실습용 (목표/결과/피드백) |

## 빌드 등록 (마법의 여섯 줄)

`CMakeLists.txt`:
```cmake
find_package(rosidl_default_generators REQUIRED)
find_package(geometry_msgs REQUIRED)
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/RobotStatus.msg" ...
  DEPENDENCIES geometry_msgs)
```

`package.xml`:
```xml
<buildtool_depend>rosidl_default_generators</buildtool_depend>
<exec_depend>rosidl_default_runtime</exec_depend>
<member_of_group>rosidl_interface_packages</member_of_group>
```

## 확인해 보기

```bash
cd ros2_ws && colcon build --packages-select lec02_interfaces
source install/setup.bash

ros2 interface show lec02_interfaces/msg/RobotStatus
ros2 interface show lec02_interfaces/srv/SetTargetPosition
ros2 interface show lec02_interfaces/action/CountUntil
```

빌드 후 파이썬에서 `from lec02_interfaces.msg import RobotStatus` 로 클래스처럼 쓴다.
