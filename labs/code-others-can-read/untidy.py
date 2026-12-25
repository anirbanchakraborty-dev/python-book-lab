import math
import random
def Area( width,height ):
    result=width*height
    return width*height

rooms = {'kitchen':(4,3), 'hall':(1.5,6), "bedroom":(3.5, 4)}
for name in rooms :
    w,h = rooms[name]; print( name,Area(w,h) )
print('paint for the ceiling, in tins:', math.ceil( sum( Area(w,h) for w,h in rooms.values() )/12 ))
