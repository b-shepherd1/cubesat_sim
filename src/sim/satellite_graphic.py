import pyvista as pv
import numpy as np
from numpy.typing import NDArray

pv.set_plot_theme("dark")  # forces initialization
class SatGraphic:
    def __init__(self, x_length: float, y_length:float, z_length:float, center:tuple, quat:NDArray[np.float64]):
        self.x_length = x_length
        self.y_length = y_length
        self.z_length = z_length
        self.center = center
        self.quat = quat
    
    def create(self):
        plotter = pv.Plotter()
        sat_cube = pv.Cube(self.center,self.x_length, self.y_length, self.z_length)  # 1U CubeSat = 10cm cube
        actor = plotter.add_mesh(sat_cube, color="silver", show_edges = True)
        self.sat_cube = sat_cube
        self.actor = actor
        self.plotter = plotter
        self.plotter.add_axes()
        self.text_actor = plotter.add_text("Step 0", position="upper_left", font_size=24)
        self.plotter.camera_position = "iso"

    
    def plot(self):
        self.plotter.show(interactive_update=True, auto_close=False)

    def update(self, step,pos: tuple):
        """Call each frame to move/rotate the satellite."""
        # quat: NDArray[np.float64]
        self.actor.SetPosition(*pos)
        # TODO: convert quat to euler and call SetOrientation
        self.text_actor.SetText(2, f"Step: {step}")
        self.plotter.update()

