from flask import Flask, request, render_template
import subprocess
from flask_socketio import SocketIO, send, Namespace,emit
import os
import json
import subprocess


from multiprocessing import Process, Value, Manager, Queue
from multiprocessing.shared_memory import ShareableList



import time

import datetime

app = Flask(__name__)

socketio = SocketIO(app)



now = datetime.datetime.now()
minu = now.minute
hr = now.hour


#child = subprocess.run("lxterminal -e python3 pill.py")
#os.system("lxterminal -e python3 pill.py")




@app.route("/", methods=["GET", "POST"])
def hello():
    if(request.method == "POST"):
        one = request.form.get("cam")
        if one is not None:
            print("cam pressed")
            subprocess.run("rpicam-hello")                         
    return render_template('index.html')

@socketio.on("pilladd")
def handel_pill(data):
	print("got details")
	print(data)
	
	
	
	with open('rec.json') as f:
	
		data1 = json.load(f)
		
		pillqueue = data1["pill"]
		
	pillqueue.append(data)
	print(pillqueue)
	
	jdata = {
	"pill":pillqueue
	}
	
	with open("rec.json", "w") as j:
		json.dump(jdata, j)
		
	emit('pilladd',pillqueue)
	
	


def pilllogic(r, thr):
	while True:
		if(r):
			
			print(thr.get())
			
			for i,pill in enumerate(pillqueue):
				now = datetime.datetime.now()
				mim = now.minute
				hr = now.hour
				print(pill['hr'])
				if pill['hr'] == hr and pill['min'] == mim:
					print("pill deployed!!!!!")
					del pillqueue[i]
		time.sleep(0.5)
	


if __name__ == '__main__':
	
	#rec_on = Value('b', True)
	
	#thr = Queue()
	#thr.put("hhh")
	
	
	#p = Process(target=pilllogic, args=(rec_on,thr,))
	#p.start()
	
	
	socketio.run(app, debug=True)
	
	#p.join()
	

	
	
	
