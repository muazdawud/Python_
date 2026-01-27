from machine import Pin
import time

red = Pin(12, Pin.OUT)
yellow = Pin(13, Pin.OUT)
green = Pin(15, Pin.OUT)

buzzer = Pin(1, Pin.OUT)

segments = [
    Pin(0, Pin.OUT),
    Pin(2, Pin.OUT),
    Pin(3, Pin.OUT),
    Pin(14, Pin.OUT),
    Pin(16, Pin.OUT),
    Pin(5, Pin.OUT),
    Pin(4, Pin.OUT)
]

digits = {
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
    pattern = digits[num]
     
    for i in range(7):
        segments[i].value(pattern[i])
              
def countdown_red():
    red.on()
    
    for t in range(9, 0, -1):
        show_number(t)
        time.sleep(1)
        
    red.off()      
         
def countdown_green():
    green.on()
    
    for num in range(6, 0, -1):
        show_number(num)
        time.sleep(1)
    
    green.off()
         
def countdown_yellow():
    for t in range(3, 0, -1):
        yellow.on()
        buzzer.on()
        show_number(t)
        
        time.sleep(0.5)
        yellow.off()
        buzzer.off()
        time.sleep(0.5)
        
    yellow.off()
               
while True:
    
    print("RED: 9 seconds")
    countdown_red()

    print("YELLOW: 3 seconds")
    countdown_yellow()
     
    print("GREEN: 6 seconds)")
    countdown_green()

    print("YELLOW: 3 seconds")
    countdown_yellow()
