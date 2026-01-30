import serial

ser = serial.Serial('/dev/ttyACM0', 9600)

import time

run = True

ser.write(b'run')

while run:
	
	
	time.sleep(1.5)
	
	ser.flush()
	
	ser.write(b'stop')
