# About the project
Minkowski_Loop_Antenna.py is a tool that permits the design of a planar loop Minkowski fractal antenna. It also creates a DXF CAD file that can be imported into an electromagnetic simulator or printed on a PCB.
The code is written in Python 3, and it permits saving the antenna geometry in DXF format.

Usage: python3 Source/Minkowski_Loop_Antenna.py < Examples/SquareSide_10mm_Level0.txt

There is a main file named Minkowski_Loop_Antenna.py placed in the Source dir. 
There are examples in the following dir:
..\Example\ 		                    <---- This DIR contains a set of inpot files examples  
SquareSide_200mm_Level0.txt              <---- An example of loop antenna (a square of 10mm of side)
Source\Minkowski_Loop_Antenna.py        <---  The SW

Input example:
0.6   <---- Desired frequency in [GHz]
3.8   <---- Dielectric Permittivity of the PCB substrate
1.0   <---- Trace width PCB in [mm]
3     <---- Level of the Minkowski curve; 0 is the minimum and show a square
0.6   <---- Side of the starting Minkowski square 
file_name  <---- Name of the DXF   

Output example:

Insert the working frequency [GHz]:60000000.0
Insert substrate EPS:3.8
Insert the trace tickness in [mm]:0.5
Insert the fractal level of the Minkowski Loop curve:1
Insert the side of the Minkowski curve:0.2
Insert the DXF Filename:LoopSide100mmLevel0.dxf
Design the Minkowski loop antenna
The DXF has been created

A turtle visualization and a DXF CAD file.

License:
See LICENSE.txt for more information.

Contact: Massimo Donelli - massimo.donelli@unitn.it 

Project link: 