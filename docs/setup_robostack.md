# RoboStack으로 ROS2 Jazzy 설치하기

apt를 쓸 수 없는 환경(네트워크 제한, 비-Ubuntu, macOS 등)에서도
conda 채널(RoboStack)로 ROS2를 설치할 수 있다.

## 1. micromamba 설치

공식 설치 스크립트를 쓸 수 있다면:

```bash
"${SHELL}" <(curl -L micro.mamba.pm/install.sh)
```

이 저장소를 개발한 클라우드 환경처럼 위 주소가 막혀 있다면,
conda-forge 채널에서 micromamba 패키지를 직접 받아 바이너리만 추출한다:

```bash
mkdir -p /opt/mm && cd /opt/mm
curl -LO "https://conda.anaconda.org/conda-forge/linux-64/micromamba-2.8.1-0.tar.bz2"
tar -xjf micromamba-2.8.1-0.tar.bz2   # → bin/micromamba
./bin/micromamba --version
```

## 2. ROS2 Jazzy 환경 생성

```bash
export MAMBA_ROOT_PREFIX=/opt/mm/root
/opt/mm/bin/micromamba create -y -n ros_env \
  -c conda-forge -c robostack-jazzy --channel-priority strict \
  ros-jazzy-ros-base compilers cmake pkg-config make ninja colcon-common-extensions
```

- `ros-jazzy-ros-base`: GUI(rviz 등) 없는 코어 구성. 데스크톱이면 `ros-jazzy-desktop`.
- `compilers cmake ...`: `ament_cmake` 인터페이스 패키지 빌드에 필요.

## 3. 활성화 확인

```bash
source scripts/setup_env.sh   # 저장소 루트에서
ros2 --help
echo $ROS_DISTRO              # jazzy
```

conda 환경 활성화가 곧 ROS2 underlay source 역할을 하므로,
`/opt/ros/jazzy/setup.bash` 대신 `micromamba activate ros_env`를 쓴다는 점만 다르다.
이후 워크플로(colcon build, overlay source)는 apt 설치판과 동일하다.
