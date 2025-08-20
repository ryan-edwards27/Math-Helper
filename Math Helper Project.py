#Ryan Edwards - Math Helper Project

import math #import math module 

def getRadius(x1,y1,x2,y2): #define radius fn that has parameter list of floating point xs and ys values 
    radius = math.sqrt(math.pow((x2-x1),2) + math.pow((y2-y1),2)) #distance btwn 2 points formula to compute radius of the circle assign this to raidus local var
    return radius #return the radius

def getCircumference(x1,y1,x2,y2): #define circumference fn that has parameter list of xs and ys 
    circumference = 2*(math.pi)*(getRadius(x1,y1,x2,y2)) #compute circumference assigned to local var, call getRadius to use radius value
    return circumference #return the circumference

def getArea(x1,y1,x2,y2): #define area fn that has parameter list of xs and ys 
    area = math.pi*math.pow((getRadius(x1,y1,x2,y2)),2) #compute area using formula assign it to local var, call getRadius to use radius value
    return area #return the area

def main(): #define main fn
    x1 = float(input('Enter the value of x1: ')) #ask user for two points, xs and ys values separately
    y1 = float(input('Enter the value of y1: ')) 
    x2 = float(input('Enter the value of x2: ')) 
    y2 = float(input('Enter the value of y2: '))

    r = getRadius(x1,y1,x2,y2) #assign return value of getRadius to r

    c = getCircumference(x1,y1,x2,y2) #assign return val of getCircumference to c

    a = getArea(x1,y1,x2,y2) #assign return val of getArea to a

    print(f'Radius: {r:.2f}, Circumference: {c:.2f}, Area: {a:.2f}') #print radius, circumeference, and area for user 

main() #call main fn

#PS C:\Users\ryan.edwards> & C:/ProgramData/anaconda3/python.exe "c:/Users/ryan.edwards/Desktop/#Ryan Edwards - HW Programming Lab #4.py"
#Enter the value of x1: 1.7
#Enter the value of y1: 2.3
#Enter the value of x2: 9.5
#Enter the value of y2: 11.8
#Radius: 12.29, Circumference: 77.23, Area: 474.66
