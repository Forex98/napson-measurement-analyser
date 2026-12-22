from modules.classes import MeasurementMetadata, Point
import numpy as np
import numpy.typing as npt
from scipy.interpolate import griddata

class WaferMap:

    def __init__(self, metadata: MeasurementMetadata, points: list[Point]):
        
        self.metadata = metadata
        self.points = points
        self.grid_size: int = 300
        self.x_grid: npt.NDArray[npt.float64] 
        self.y_grid: npt.NDArray[npt.float64]
        self.resistance_grid: npt.NDArray[npt.float64]
        self._wafer_grid()

    @property
    def x(self) -> npt.NDArray[np.float64]:
        return np.asarray(
                [point.x for point in self.points],
                dtype=np.float64
                )

    @property
    def y(self) -> npt.NDArray[np.float64]:
        return np.asarray(
                [point.y for point in self.points],
                dtype=np.float64
                )

    @property
    def sheet_resistance(self) -> npt.NDArray[np.float64]:
        return np.asarray(
                [point.ave for point in self.points],
                dtype=np.float64
                )
    @property
    def uniformity(self) -> npt.NDArray[np.float64]:
        return np.asarray(
                [point.ave for point in self.points],
                dtype=np.float64
                )

    @property
    def wafer_radius(self) -> float:

        return self.metadata.diameter / 2

    def _wafer_grid(self):

        x_coord: npt.NDArray[npt.float64] = np.linspace(-self.wafer_radius, self.wafer_radius, self.grid_size)
        y_coord: npt.NDArray[npt.float64] = np.linspace(-self.wafer_radius, self.wafer_radius, self.grid_size)
        self.x_grid, self.y_grid = np.meshgrid(x_coord, y_coord)
        self.resistance_grid = griddata((self.x, self.y), self.sheet_resistance, (self.x_grid, self.y_grid), method="cubic")
        
        wafer_mask = (np.sqrt(self.x_grid**2 + self.y_grid**2) > self.wafer_radius)
        self.resistance_grid[wafer_mask] = np.nan



        
