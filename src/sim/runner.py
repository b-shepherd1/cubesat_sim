# Script to run the simulation

from clock import SimClock
from satellite_graphic import SatGraphic
import numpy as np
import time

def run(duration_s, dt_s = 1.0, epoch = "2025-06-01T00:00:00"):

    # -------------------------
    # 1. INITIALIZE
    # ------------------------- 

    clock = SimClock(epoch,dt_s)
    sat_graphic = SatGraphic(1,1,1,(0,0,0),np.array([0,0,0,1]))
    sat_graphic.create()
    sat_graphic.plot()


    # -------------------------
    # 2. Run the Sim
    # ------------------------- 


    while clock.t_elapsed < duration_s:
        print(clock.now, clock.step)
        

        #then want to grab the state at the beginning of the loop

        sat_graphic.update(pos = (0,0,0),step = clock.step)
        clock.tick()
        time.sleep(dt_s)


if __name__ == "__main__":
    run(duration_s=10, dt_s=1.0)
    