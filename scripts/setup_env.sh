#!/usr/bin/env bash
# ROS2 Jazzy (RoboStack/micromamba) 환경 활성화 + 워크스페이스 overlay source
#
# 사용법:  source scripts/setup_env.sh
#
# - underlay: micromamba의 ros_env 활성화가 곧 ROS2 기본 환경 source 역할
# - overlay:  ros2_ws/install/setup.bash (colcon build 후에 생성됨)

MAMBA_BIN="${MAMBA_BIN:-/opt/mm/bin/micromamba}"
export MAMBA_ROOT_PREFIX="${MAMBA_ROOT_PREFIX:-/opt/mm/root}"

if [ -x "$MAMBA_BIN" ]; then
    eval "$("$MAMBA_BIN" shell hook --shell bash)"
    micromamba activate ros_env
else
    echo "[setup_env] micromamba를 찾을 수 없습니다: $MAMBA_BIN"
    echo "[setup_env] docs/setup_robostack.md 를 참고해 설치하세요."
    return 1 2>/dev/null || exit 1
fi

# 이 스크립트 위치 기준으로 워크스페이스 overlay를 찾는다
_REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
_WS_SETUP="$_REPO_ROOT/ros2_ws/install/setup.bash"
if [ -f "$_WS_SETUP" ]; then
    source "$_WS_SETUP"
    echo "[setup_env] overlay source 완료: $_WS_SETUP"
else
    echo "[setup_env] overlay 없음 (아직 colcon build 전). underlay만 활성화됨."
fi
