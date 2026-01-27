from machine import Pin
import time

t = 2000000

while t!=0:
    t -= 1

data_pin = Pin(13, Pin.OUT)
latch_pin = Pin(12, Pin.OUT)
clock_pin = Pin(14, Pin.OUT)

red = Pin(5, Pin.OUT, value = 0)
yellow = Pin(4, Pin.OUT, value = 0)
green = Pin(15, Pin.OUT, value = 0)

buzzer = Pin(2, Pin.OUT, value = 0)

digits = {
    0: 0b11111100,
    1: 0b01100000,
    2: 0b11011100,
    3: 0b11110100,
    4: 0b01100110,
    5: 0b10110110,
    6: 0b10111110,
    7: 0b11100000,
    8: 0b11111110,
    9: 0b11110110,
}

def show_number(num):
    latch_pin.off()
    for i in range(8):
        bit = (num >> (7 - i)) & 1
        data_pin.value(bit)
        
        clock_pin.on()
        clock_pin.off()
    latch_pin.on()
              
def countdown_red():
    red.on()
    
    for t in range(9, 0, -1):
        show_number(digits[t])
        time.sleep_ms(1000)
        
    red.off()      
         
def countdown_green():
    green.on()
    
    for num in range(6, 0, -1):
        show_number(digits[num])
        time.sleep_ms(1000)
    
    green.off()
         
def countdown_yellow():
    for t in range(3, 0, -1):
        yellow.on()
        buzzer.on()
        show_number(digits[t])
        
        time.sleep_ms(500)
        yellow.off()
        buzzer.off()
        time.sleep_ms(500)
        
    yellow.off()
    
print("Starting Traffic Light...")
               
while True:
    
    print("In, for a new round....")
    
    countdown_red()

    countdown_yellow()
     
    countdown_green()

    countdown_yellow()
