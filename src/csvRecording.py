import math
import numpy as np
import csv
import os
import functions as f

"""
.CSV file format: 
x1 x2 x3 ... xn y1 y2 y3 ... yn z1 z2 z3 ... zn 
[data for each timestep] 


"""

def delete_csv():
    # Get directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Combine directory with filename
    csv_path = os.path.join(script_dir, "binary_star.csv")

    if(os.path.exists(csv_path) and os.path.isfile(csv_path)):
        os.remove(csv_path)
        print("file deleted")
    else:
        print("file not found")


def create_csv_file(bodies: list, filename: str) -> None:
    """Call this function first time to create the CSV file with the headers. """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    csv_file_path = os.path.join(script_dir, filename)
    print(f"Writing: {csv_file_path}")
    
    with open(csv_file_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        row = []
        i = 0
        for body in bodies:
            row += [f"Body{i}"]
            i += 1
        writer.writerow(['Time'] + row)

def record_positions(bodies: list, filename: str) -> None:
    """Records the positions of the bodies to a CSV file."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    csv_file_path = os.path.join(script_dir, filename)
    print(f"Saving to: {csv_file_path}")
    
    '''change the frame and dt'''
    Frames = 600 
    dt = 1000 / 60
    
    with open(csv_file_path, mode='w', newline='') as file:
        row = []
        
        writer = csv.writer(file)
        
        i = 0
        for body in bodies:
            row += [f"Body{i}"]
            i += 1
        writer.writerow(['Time'] + row)
        
        row = []
        
        t = 0
        for body in bodies:
            row += [body.pos]
        writer.writerow([t] + row)
        
        t = 1
        for frame in range(Frames):
            row = []
            oldacc = [body.accel for body in bodies]
            f.KinematicCalculator().UpdatePos(bodies, dt)
            force = f.ForceCalculator().computeForces(bodies)
            f.KinematicCalculator().UpdateVel(bodies, oldacc, dt)

            for body in bodies:
                row += [body.pos]
            
            writer.writerow([t] + row)
            t += 1
        