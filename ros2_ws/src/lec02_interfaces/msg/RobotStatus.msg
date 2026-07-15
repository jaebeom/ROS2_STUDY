# 로봇 상태 커스텀 메시지 (토픽 통신용)
# 상수: 상태값을 숫자가 아닌 의미 있는 이름으로 약속
int32 STATE_IDLE=0
int32 STATE_MOVING=1
int32 STATE_CHARGING=2

# 한 줄에 하나의 "타입 + 이름"
string name
float32 battery_percent
int32 state

# 표준 메시지를 필드로 중첩
geometry_msgs/Point position

# 가변 길이 배열 (예: 거리 센서 값들)
float32[] ranges
