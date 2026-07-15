# [1차시] ROS2 프로그래밍 기초 — 개발환경 & 패키지 구조

## 핵심 요약

- ROS2 프로그래밍 = 독립적인 **노드**들을 만들고 토픽/서비스/액션 이름으로 엮어
  하나의 로봇 시스템(그래프)을 완성하는 것.
- **분업과 장애 격리**: 노드는 각각 별도 프로세스 — 하나가 죽어도 전체가 안 무너진다.
- **콜백 구조**: 흐름을 직접 제어하지 않고 "이벤트가 오면 이 함수를 실행하라"고
  등록만 한다. 실행은 `spin()` 중인 ROS2 엔진이 담당.
- 워크스페이스: `src/`(내 코드, 버전 관리 대상) + `build/ install/ log/`(산출물, .gitignore).
- 빌드 3단계 루틴: **만든다**(`pkg create`) → **빌드한다**(`colcon build`) → **켠다**(`source`).
- 네이밍: 소문자 + 언더스코어만. 하이픈(-) 금지.

## 실습 코드

| 파일 | 내용 |
|---|---|
| `lec01_basics/hello_node.py` | 최소 노드: init → Node → 로그 → spin |
| `lec01_basics/simple_timer_node.py` | 1초 타이머 콜백 — 이벤트 구동 체감 |

## 실행해 보기

```bash
source scripts/setup_env.sh
cd ros2_ws
colcon build --symlink-install --packages-select lec01_basics
source install/setup.bash

ros2 run lec01_basics hello_node
ros2 run lec01_basics simple_timer_node

# 다른 터미널에서 그래프 확인
ros2 node list
```

`--symlink-install` 덕분에 파이썬 코드를 고치면 재빌드 없이 바로 반영된다.
