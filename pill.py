
import json
import time
import datetime
import serial

from multiprocessing import Process, Value, Manager, Queue
from multiprocessing.shared_memory import ShareableList


ser = serial.Serial('/dev/ttyACM0', 9600)




	



pillqueue = []


print("PILL READING STARTED!!")
	
runmo = False

timer = 0

	
while True:
	
	with open('rec.json') as f:
	
		data = json.load(f)
	
	
	
	pillqueue = data["pill"]
	
	
	
	
		
	
		
	
	
	
	for i,pill in enumerate(pillqueue):
		now = datetime.datetime.now()
		mim = now.minute
		hr = now.hour
		print(now)
		if int(pill['hr']) == hr and int(pill['min']) == mim:
			print("pill deployed!!!!!")
			
			
			time.sleep(1.5)
	
			ser.flush()
	
			ser.write(b'run')
			
			time.sleep(1.5)
	
			ser.flush()
	
			ser.write(b'stop')
			
			runmo = True
			
			del pillqueue[i]
			
			jdata = {
			"pill":pillqueue
			}
			
			with open("rec.json", "w") as j:
				json.dump(jdata, j)
			break
	time.sleep(0.5)
