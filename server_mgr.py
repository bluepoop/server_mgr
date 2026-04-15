from gpiozero import Button, LED
from subprocess import run, call, DEVNULL
from time import sleep

toggle_epyc = Button(17, pull_up=True)
led_epyc = LED(18)
toggle_dell = Button(22, pull_up=True)
led_dell = LED(23)
refresh_key = Button(4, pull_up=True, hold_time=2)
epyc_win_key = Button(24, pull_up=True)
win_led = LED(27)
epyc_deb_key = Button(26, pull_up=True)
deb_led = LED(25)

refresh_flag = False

def on_held():
    global refresh_flag
    refresh_flag = True
    print("refresh start")

refresh_key.when_held = on_held

REMOTE = "laplace@jumper"
EPYC_REMOTE = "remoter@base-linux"

EPYC_POWER_ON = "bash ~/epyc_power_on"
EPYC_POWER_OFF = "bash ~/epyc_power_off"
DELL_POWER_ON = "bash ~/dell_power_on"
DELL_POWER_OFF = "bash ~/dell_power_off"
EPYC_SWITCH_WIN = "gotowin"

EPYC_IP = "base-linux"
DELL_IP = "repo"

def is_up(ip):
    return call(['ping', '-c', '1', '-W', '1', ip], stdout=DEVNULL) == 0

def is_linux(ip):
    result = run(
        ['ssh', '-o', 'ConnectTimeout=3',
                '-o', 'BatchMode=yes',
                '-o', 'StrictHostKeyChecking=no',
         ip, 'exit'],
        stdout=DEVNULL, stderr=DEVNULL
    )
    return result.returncode == 0

i = 0
while True:
    if refresh_flag:
        # EPYC 逻辑
        if toggle_epyc.is_pressed:
            if not is_up(EPYC_IP):
                print("Action: Starting EPYC host.")
                run(['ssh', REMOTE, EPYC_POWER_ON])
                while not is_up(EPYC_IP):
                    sleep(0.5)
                    led_epyc.on()
                    sleep(0.5)
                    led_epyc.off()
                led_epyc.on()

            if is_linux(EPYC_IP) and epyc_win_key.is_pressed:
                # 切换到Windows
                print("Action: Switching EPYC to Windows.")
                run(['ssh', EPYC_REMOTE, EPYC_SWITCH_WIN])
                while not is_up(EPYC_IP):
                    sleep(0.5)
                    led_epyc.on()
                    sleep(0.5)
                    led_epyc.off()
                led_epyc.on()

            if not is_linux(EPYC_IP) and epyc_deb_key.is_pressed:
                # 切换到Linux
                print("Action: Switching EPYC to Linux.")
                run(['ssh', REMOTE, EPYC_POWER_OFF])
                sleep(10)
                run(['ssh', REMOTE, EPYC_POWER_ON])
                while not is_up(EPYC_IP):
                    sleep(0.5)
                    led_epyc.on()
                    sleep(0.5)
                    led_epyc.off()
                led_epyc.on()

        else:
            if is_up(EPYC_IP):
                print("Action: Stopping EPYC host.")
                run(['ssh', REMOTE, EPYC_POWER_OFF])
                while is_up(EPYC_IP):
                    sleep(0.5)
                    led_epyc.on()
                    sleep(0.5)
                    led_epyc.off()
                led_epyc.off()

        # Dell 逻辑
        if toggle_dell.is_pressed:
            if not is_up(DELL_IP):
                print("Action: Starting DELL host.")
                run(['ssh', REMOTE, DELL_POWER_ON])
                while not is_up(DELL_IP):
                    sleep(0.5)
                    led_dell.on()
                    sleep(0.5)
                    led_dell.off()
                led_dell.on()
        else:
            if is_up(DELL_IP):
                print("Action: Stopping DELL host.")
                run(['ssh', REMOTE, DELL_POWER_OFF])
                while is_up(DELL_IP):
                    sleep(0.5)
                    led_dell.on()
                    sleep(0.5)
                    led_dell.off()
                led_dell.off()

        refresh_flag = False
        sleep(2)

    # 每隔6秒 轮询一次状态更新LED
    sleep(0.3)
    i += 1
    if i >= 20:
        i = 0
        epyc_up = is_up(EPYC_IP)
        led_epyc.on() if epyc_up else led_epyc.off()

        dell_up = is_up(DELL_IP)
        led_dell.on() if dell_up else led_dell.off()

        #win_led / deb_led 状态更新
        if epyc_up:
            if is_linux(EPYC_IP):
                deb_led.on()
                win_led.off()
            else:
                win_led.on()
                deb_led.off()
        else:
            win_led.off()
            deb_led.off()
