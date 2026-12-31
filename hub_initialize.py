from pybricks.hubs import PrimeHub
from pybricks.parameters import Color
from pybricks.tools import wait
from pybricks.parameters import Direction, Port, Stop
from pybricks.pupdevices import Motor

# Set up all devices.
hub = PrimeHub()


# The main program starts here.
print('Hello, World!')
for count in range(3):
    hub.light.on(Color.RED)
    wait(50)
    hub.speaker.beep(200,100)
    wait(100)    
    hub.light.on(Color.GREEN)
    wait(50)
    hub.speaker.beep(750,100)
    wait(100)
