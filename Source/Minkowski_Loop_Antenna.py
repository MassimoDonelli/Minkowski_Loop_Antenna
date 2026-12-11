# .. @ Massimo Donelli, September, 2026 ..
# .. This code is for the design of loop Minkowski fractal antenna ..
# .. Conversions mm to Pixel  pixel = (DPI/25.4) 
# .. Import the library ..
import numpy as np
import ezdxf
from ezdxf import units
import turtle
from turtle import *
# .. Convert the length from mm into pixel considerind the DPI ..
def mm_2_pixel(DPI,length_mm):
    pixel = length_mm*(DPI/25.4)
    return int(pixel)
def TURTLE_VISUALIZATION(FREQUENCY,LEVEL,LENGTH,TRACE_THICKNESS):
    canvas_low_x = -256
    canvas_high_y = 256
    ANGLE = 90
    LEVEL_DPI = 256
    # .. L-system rules for Minkowski curve F -> F+F--F+F ..
    AXIOM = "F+F+F+F"        
    # .. Command string generation no recorsion ..
    COMMAND_STRING = AXIOM
    for _ in range(LEVEL):
        NEW_STRING = ""
        for I_X_FOR in COMMAND_STRING:
            if I_X_FOR == "F":
               #NEW_STRING += "F-F+F+F-FF"
               NEW_STRING += "F-F+F+F-F-FF+F"
            else:
                NEW_STRING += I_X_FOR
        COMMAND_STRING = NEW_STRING
    # .. Estimates the length of the single segment ..
    if LEVEL == 0:
        SEGMENT_LENGTH = LENGTH
    else:
        SEGMENT_LENGTH = LENGTH*(1/4)**LEVEL
    # .. Turtle design based on command string ..
    hideturtle()
    speed("fastest")  
    pensize(mm_2_pixel(LEVEL_DPI,TRACE_THICKNESS))
    #
    turtle.penup()
    goto(int(canvas_low_x/2),int(canvas_high_y/2)-80-int(LENGTH/2))
    turtle.pendown()
    for COMMAND in COMMAND_STRING:
        if COMMAND == "F":
                turtle.forward(SEGMENT_LENGTH)
        elif COMMAND == "+":
                turtle.left(ANGLE)
        elif COMMAND == "-":
                turtle.right(ANGLE)   
    turtle.penup()          
    #            
    turtle.penup()
    goto(canvas_low_x, canvas_high_y)
    style = ('Courier',20, 'bold')
    #
    goto(canvas_low_x, canvas_high_y)
    write("Minkowski Loop Antenna", font=style)
   #  
    goto(canvas_low_x, canvas_high_y-20)
    write("Desired Frequ.:"+ str(FREQUENCY) +"[Hz]", font=style)
    goto(canvas_low_x, canvas_high_y-40)
    write("Length:"+ str(round(LENGTH)) +"[mm]", font=style)
    goto(canvas_low_x, canvas_high_y-60)
    write('Fractal Level:'+str(LEVEL), font=style) 
    # .. Turtle Configuration 
    turtle.goto(-300, -300)     # Posiziona la tartaruga a sinistra
    turtle.pendown()
    turtle.done()
    return COMMAND_STRING,SEGMENT_LENGTH
# .. This subroutine accept the PCB trace thickness in mm and return the ezdxf format ..
def DXF_Thickness_Conversion(thickness):
    if(thickness<0.13 or thickness == 0.13):
        return int(13)
    elif((thickness>0.13) and (thickness<=0.15)):
        return int(15)
    elif((thickness>0.15) and (thickness<=0.20)):
        return int(20)
    elif((thickness>0.20) and (thickness<=0.25)):
        return int(25)
    elif((thickness>0.25) and (thickness<=0.30)):
        return int(30)
    elif((thickness>0.3) and (thickness<=0.40)):
        return int(40)
    elif((thickness>0.4) and (thickness<=0.50)):
        return int(50)
    elif((thickness>0.5) and (thickness<=0.70)):
        return int(70)
    elif((thickness>0.7) and (thickness<=1.0)):
        return int(100)
    elif((thickness>1.0) and (thickness<=2.0) or (thickness>2.0)):
        return int(200)
# .. Create a DXF ..
def draw_Minkowski_dxf(COMMAND_STRING,SEGMENT_LENGTH,TRACE_THICKNESS,FILE_NAME):
    # .. Create a new DXF document ..
    doc = ezdxf.new("R2010", setup=True)
    # .. Set the model units in mm ..
    doc.header['$INSUNITS'] = units.MM
    # .. Set the line thickness visible ..
    doc.header['$LWDISPLAY'] = 1
    # .. Defines the model spaces .. 
    msp = doc.modelspace()
    RAD = (np.pi/180)
    ANGLE = 90*RAD # .. Angle converted into RAD ..
    X = []
    Y = []
    START_X = 0
    START_Y = 0
    ANGLE_ACT = 0
    X.append(START_X)
    Y.append(START_Y)
    for COMMAND in COMMAND_STRING:
            if COMMAND == "F":
                START_X+=SEGMENT_LENGTH*np.cos(ANGLE_ACT*RAD)
                START_Y+=SEGMENT_LENGTH*np.sin(ANGLE_ACT*RAD)
                X.append(START_X)
                Y.append(START_Y)
            elif COMMAND == "+":
                ANGLE_ACT+=90
            elif COMMAND == "-":
                 ANGLE_ACT-=90
        
    # .. First trace border ..
    for J_X_FOR in range(len(X)-1):
        msp.add_line((X[J_X_FOR], Y[J_X_FOR]),(X[J_X_FOR+1], Y[J_X_FOR+1]), dxfattribs={"lineweight":DXF_Thickness_Conversion(TRACE_THICKNESS)})            
    # .. Save file ..      
    doc.saveas(FILE_NAME)            
    print("The DXF has been created") 

# .. Main function ..
def main():
    C0 = 299792458
    GHz = 1e9
    mm = 1e3
    #
    FREQUENCY = float(input("Insert the working frequency [GHz]:"))*GHz
    print(FREQUENCY)
    EPS = float(input("Insert substrate EPS:"))
    print(EPS)
    TRACE_THICKNESS = float(input("Insert the trace tickness in [mm]:"))
    print(TRACE_THICKNESS)
    LEVEL = int(input("Insert the fractal level of the Minkowski Loop curve (0 is a square):"))
    print(LEVEL)
    SIDE = float(input("Insert the side of the Minkowski curve [m]:"))
    print(SIDE)
    #
    FILE_NAME = input("Insert the DXF Filename:") 
    print(FILE_NAME)
    #
    print("Design the Minkowski loop antenna")
    # .. Visualize the Koch Curve with the turtle tool ..
    COMMAND_STRING,SEGMENT_LENGTH = TURTLE_VISUALIZATION(FREQUENCY,LEVEL,SIDE*mm,TRACE_THICKNESS)         
    draw_Minkowski_dxf(COMMAND_STRING,SEGMENT_LENGTH,TRACE_THICKNESS,FILE_NAME)
if __name__ == '__main__':
    main()