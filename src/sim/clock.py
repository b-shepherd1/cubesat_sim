'''
This is the module to simulate time
'''

from astropy.time import Time
from astropy.coordinates import GCRS, ITRS, EarthLocation
import astropy.units as u

class SimClock:
    def __init__(self, epoch: str, dt_s: float = 1.0):
        '''
        epoch : ISO string e.g. '2025-06-01T00:00:00
        dt_s : timestep in seconds
        '''
        self.epoch = Time(epoch, scale = "utc")
        self.dt_s = dt_s * u.s
        self.step = 0 #current step
        self._current = self.epoch #current time
    
    def tick(self):
        ''' 
        tick time forward one step
        '''
        self._current = self._current + self.dt_s
        self.step += 1
    
    @property
    def t_elapsed(self) -> float:
        """Elapsed seconds since epoch."""
        return (self._current - self.epoch).to(u.s).value
    
    @property
    def now(self) -> Time:
        """Current time as astropy Time object."""
        return self._current

    @property
    def jd(self) -> float:
        return self._current.jd
    
    def __repr__(self):
        '''
        what gets printed when SimClock is called
        '''
        return f"SimClock(t={self.t_elapsed:.1f}s, utc={self._current.iso}, step={self.step})"
