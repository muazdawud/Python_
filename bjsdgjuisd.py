from machine import Pin
import time

red = Pin(25, Pin.OUT)
yellow = Pin(26, Pin.OUT)
green = Pin(27, Pin.OUT)
buzzer = Pin(14, Pin.OUT)

segments = [
 Pin(4, Pin.OUT),
 Pin(18, Pin.OUT),
 Pin(21, Pin.OUT),
 Pin(19, Pin.OUT),
 Pin(22, Pin.OUT),
 Pin(23, Pin.OUT),
 Pin(5, Pin.OUT)
]

tens = Pin(15, Pin.OUT)

digits = {
 0:(1,1,1,1,1,1,0),
 1:(0,1,1,0,0,0,0),
 2:(1,1,0,1,1,0,1),
 3:(1,1,1,1,0,0,1),
 4:(0,1,1,0,0,1,1),
 5:(1,0,1,1,0,1,1),
 6:(1,0,1,1,1,1,1),
 7:(1,1,1,0,0,0,0),
 8:(1,1,1,1,1,1,1),
 9:(1,1,1,1,0,1,1),
}

def show_number(num):
 if num >= 10:
 tens.on()
 unit = num - 10
 else:
 tens.off()
 unit = num
 pattern = digits[unit]
 for i in range(7):
 segments[i].value(pattern[i])

def red_buzzer_dynamic(second_remaining):
 if second_remaining >= 6:
 for _ in range(2):
 buzzer.on()
 time.sleep(0.1)
 buzzer.off()
 time.sleep(0.4)
 elif second_remaining >= 3:
 for _ in range(2):
 buzzer.on()
 time.sleep(0.15)
 buzzer.off()
 time.sleep(0.5)
 else:
 buzzer.on()
 time.sleep(0.2)
 buzzer.off()
 time.sleep(0.8)

def yellow_buzzer_fast():
 for _ in range(3):
 buzzer.on()
 time.sleep(0.1)
 buzzer.off()
 time.sleep(0.23)

def countdown_red(seconds):
 for t in range(seconds, -1, -1):
 show_number(t)
 if t > 0:
 red_buzzer_dynamic(t)
 else:
 time.sleep(1)

def countdown_green(seconds, start_from):
 current = start_from
 for _ in range(seconds + 1):
 show_number(current)
 time.sleep(1)
 current -= 1
def countdown_yellow(seconds):
 for t in range(seconds, -1, -1):
 show_number(t)
 if t > 0:
 yellow_buzzer_fast()
 else:
 time.sleep(1)
 
while True:
 print("RED: 10 seconds")
 red.on()
 yellow.off()
 green.off()
 countdown_red(10)
 red.off()

 print("GREEN: 6 seconds (10→4)")
 green.on()
 yellow.off()
 countdown_green(6, 10)
 green.off()

 print("YELLOW: 4 seconds (4→0)")
 yellow.on()
 countdown_yellow(4)
 yellow.off()