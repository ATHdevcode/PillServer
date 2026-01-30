import RPi.GPIO as gp
 
mot = 12
 
 
gp.setmode(gp.BOARD)
gp.setup(mot, gp.OUT)

run = True
 
while(run):
    
    p = gp.PWM(mot, 1)
    
    p.start(1)
    
    print("Runnig pin ", mot)
     
    input()
     
    run = False
    p.stop()
    
    
    gp.cleanup()