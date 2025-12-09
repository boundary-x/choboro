from microbit import *      # micro:bit 기본 기능(LED, 센서, 화면 등) 사용
import music                # 소리 재생을 위한 music 라이브러리
from bitlearn import *      # 바퀴(모터) 제어 라이브러리 불러오기

# 로봇 객체 생성: 왼쪽 바퀴는 pin0, 오른쪽 바퀴는 pin2에 연결됨
robot = bitlearn(left_wheel_pin=pin0, right_wheel_pin=pin2)

# ---------------------------
# 기본 동작을 함수로 만들기
# ---------------------------

def stop():
    robot.set_motors_speed(0, 0)      # 양쪽 바퀴 속도를 0으로 설정(정지)

def forward(speed=50):
    robot.set_motors_speed(speed, speed)  # 양쪽 바퀴를 앞으로 회전 → 전진

def backward(speed=50):
    robot.set_motors_speed(-speed, -speed)  # 바퀴를 반대 방향으로 회전 → 후진

def turn_right(speed=50):
    robot.set_motors_speed(speed, -speed)   # 왼쪽+오른쪽 반대 방향 → 오른쪽으로 회전

def turn_left(speed=50):
    robot.set_motors_speed(-speed, speed)   # 왼쪽+오른쪽 반대 방향 → 왼쪽으로 회전


# ---------------------------
# 설정값(기준값) 지정
# ---------------------------

LIGHT_NEAR = 100    # 밝기 값이 100 이하이면 '가까이 있음'으로 판단
SOUND_LOUD = 200    # 소리 크기가 200 이상이면 '큰 소리'로 판단
BACK_MS = 1000      # 후진하는 시간(ms)
TURN_MS = 2000      # 회전하는 시간(ms)
LOOP_MS = 50        # 반복 루프 간격(ms)

# 초기 상태: 웃는 얼굴 표시 + 정지
display.show(Image.HAPPY)
stop()


# ---------------------------
# 메인 반복 루프 시작
# ---------------------------
while True:

    # -----------------------
    # (1) 소리 감지 부분
    # -----------------------
    try:
        level = microphone.sound_level()  # 주변 소리 크기 측정
    except:
        level = 0                         # 오류가 나면 0으로 처리

    # 큰 소리가 들리면:
    if level >= SOUND_LOUD:
        display.show(Image.ANGRY)     # 화난 표정 표시
        stop()                        # 로봇 정지
        sleep(1000)                   # 1초 대기
        music.pitch(880, 300)         # '삐-' 경고음 재생
        sleep(LOOP_MS)                # 잠시 대기
        continue                      # 소리 반응 후 다시 처음으로 돌아감


    # -----------------------
    # (2) 밝기(근접) 감지 부분
    # -----------------------
    light = display.read_light_level()   # 주변 밝기 측정

    # 밝기 값이 작으면 → 무언가 가까이 있음(그림자)
    if light < LIGHT_NEAR:
        display.show(Image.SURPRISED)    # 놀란 표정 표시
        backward()                        # 뒤로 1초 동안 후진
        sleep(BACK_MS)

        turn_right()                      # 오른쪽으로 2초 회전
        sleep(TURN_MS)

        stop()                            # 회전 끝나면 정지

    # 밝기가 밝으면 → 주변에 장애물 없음
    else:
        display.show(Image.HAPPY)         # 웃는 표정 표시
        forward()                         # 앞으로 이동

    # 루프 간격(너무 빠르게 반복되지 않도록)
    sleep(LOOP_MS)
