#!/usr/bin/env python3
"""
GPIO 接线测试脚本
按下按钮 → 对应LED亮起 + 打印信息
"""

from gpiozero import Button, LED
from signal import pause

# ============ 引脚配置（与原脚本一致）============
# 按钮          GPIO  |  对应LED      GPIO
# -----------------------------------------
# toggle_epyc    17   |  led_epyc      18
# toggle_dell    22   |  led_dell      23
# refresh_key     4   |     -          -
# epyc_win_key   24   |  win_led       25
# epyc_deb_key   26   |  deb_led       27

# ============ 定义按钮和LED ============

toggle_epyc = Button(17, pull_up=True)
led_epyc = LED(18)

toggle_dell = Button(22, pull_up=True)
led_dell = LED(23)

refresh_key = Button(4, pull_up=True, hold_time=2)

epyc_win_key = Button(24, pull_up=True)
win_led = LED(25)

epyc_deb_key = Button(26, pull_up=True)
deb_led = LED(27)


# ============ 按钮回调函数 ============

def test_toggle_epyc():
    """按下 toggle_epyc 按钮 → led_epyc 亮，松开熄灭"""
    print("[OK] 按下了 toggle_epyc (GPIO17) → led_epyc 亮")
    led_epyc.on()

def test_release_toggle_epyc():
    print("[OK] 松开了 toggle_epyc (GPIO17) → led_epyc 灭")
    led_epyc.off()

def test_toggle_dell():
    """按下 toggle_dell 按钮 → led_dell 亮，松开熄灭"""
    print("[OK] 按下了 toggle_dell (GPIO22) → led_dell 亮")
    led_dell.on()

def test_release_toggle_dell():
    print("[OK] 松开了 toggle_dell (GPIO22) → led_dell 灭")
    led_dell.off()

def test_refresh_key():
    """长按 refresh_key 2秒触发"""
    print("[OK] 按下了 refresh_key (GPIO4) [长按2秒]")

def test_epyc_win_key():
    """按下 epyc_to_win 按钮 → win_led 亮，松开熄灭"""
    print("[OK] 按下了 epyc_to_win (GPIO24) → win_led 亮")
    win_led.on()

def test_release_epyc_win_key():
    print("[OK] 松开了 epyc_to_win (GPIO24) → win_led 灭")
    win_led.off()

def test_epyc_deb_key():
    """按下 epyc_to_deb 按钮 → deb_led 亮，松开熄灭"""
    print("[OK] 按下了 epyc_to_deb (GPIO26) → deb_led 亮")
    deb_led.on()

def test_release_epyc_deb_key():
    print("[OK] 松开了 epyc_to_deb (GPIO26) → deb_led 灭")
    deb_led.off()


# ============ 注册回调 ============

toggle_epyc.when_pressed = test_toggle_epyc
toggle_epyc.when_released = test_release_toggle_epyc

toggle_dell.when_pressed = test_toggle_dell
toggle_dell.when_released = test_release_toggle_dell

refresh_key.when_held = test_refresh_key

epyc_win_key.when_pressed = test_epyc_win_key
epyc_win_key.when_released = test_release_epyc_win_key

epyc_deb_key.when_pressed = test_epyc_deb_key
epyc_deb_key.when_released = test_release_epyc_deb_key


# ============ 启动测试 ============

print("=" * 45)
print("        GPIO 接线测试")
print("=" * 45)
print()
print("按下每个按钮，观察对应LED是否亮起")
print("同时终端会打印对应的按钮名称")
print()
print("测试对照表:")
print("  ┌─────────────────┬──────┬──────────┬──────┐")
print("  │      按钮       │ GPIO │   LED    │ GPIO │")
print("  ├─────────────────┼──────┼──────────┼──────┤")
print("  │ toggle_epyc     │  17  │ led_epyc │  18  │")
print("  │ toggle_dell     │  22  │ led_dell │  23  │")
print("  │ refresh_key     │   4  │    -     │   -  │")
print("  │ epyc_to_win     │  24  │ win_led  │  25  │")
print("  │ epyc_to_deb     │  26  │ deb_led  │  27  │")
print("  └─────────────────┴──────┴──────────┴──────┘")
print()
print("按 Ctrl+C 退出")
print("=" * 45)

try:
    pause()
except KeyboardInterrupt:
    print("\n测试结束")
    # 关闭所有LED
    for led in [led_epyc, led_dell, win_led, deb_led]:
        led.off()
