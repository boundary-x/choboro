from microbit import *
from servo import *

# 티백 로봇이 작동할 총 시간(60초)
operation_time_ms = 60000

# 서보모터 각도 설정
# angle_out : 팔을 바깥쪽(티백이 컵 위로 나오는 방향)으로 뻗음
# angle_lift : 티백을 위로 들어 올리는 각도
# angle_in : 티백을 아래로 내려 컵 안에 담그는 각도
angle_out = 80
angle_lift = 70
angle_in = 30

# 서보 클래스 생성
# pin0 → 왼쪽 서보 / pin2 → 오른쪽 서보(기본값)
rb = servo(pin0, pin2)

# 오른쪽 서보의 기본 각도(움직이지 않고 고정하는 용도)
right_default_angle = 90


def brew_tea():
    """
    버튼을 누르면 실행되는 '티백 흔들기 기능'
    티백을 컵 안에 넣고 일정 시간 동안 위아래로 반복해 차를 우려냄
    """

    # 처음에 티백을 컵 위쪽 위치로 이동
    rb.set_motors_angle(angle_out, right_default_angle)
    sleep(500)

    # 하트 모양 표시 → “티백을 준비 중입니다” 느낌
    display.show(Image.HEART)

    # 현재 시간을 기록하여 60초 동안 반복하기 위한 기준 시간 저장
    start_time = running_time()

    # 60초 동안 티백을 위아래로 반복해서 흔듦
    while running_time() - start_time < operation_time_ms:

        # 1) 티백을 위로 들어 올림
        rb.set_motors_angle(angle_lift, right_default_angle)
        sleep(500)

        # 2) 티백을 아래로 내려 컵 안에 담금
        rb.set_motors_angle(angle_in, right_default_angle)
        sleep(500)

    # 60초가 지나면 티백을 다시 올려서 빼냄
    rb.set_motors_angle(angle_out, right_default_angle)
    sleep(500)

    # YES 아이콘 표시 → "완성되었습니다!"
    display.show(Image.YES)
    sleep(600)

    # 화면 깨끗하게 정리
    display.clear()


# 메인 반복문
# micro:bit는 항상 while True 안에서 계속 동작
while True:

    # A 버튼이 눌렸다면 티백 흔들기 함수 실행
    if button_a.was_pressed():
        brew_tea()

    # 너무 빠르게 반복되지 않도록 잠깐 쉬어줌
    sleep(20)
