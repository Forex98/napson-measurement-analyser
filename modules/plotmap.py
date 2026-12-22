import numpy as np
from modules.wafermap import WaferMap
import matplotlib.pyplot as plt
from matplotlib.image import AxesImage
from mpl_toolkits.axes_grid1 import make_axes_locatable


class WaferMapPlotter:

    def __init__(self, wafer_map: WaferMap, edge_exclusion: float = 12.0) -> None:

        self.wafer_map = wafer_map
        self.fig, self.ax = plt.subplots()
        self.edge_exclusion = edge_exclusion

    def plot(self) -> tuple[Figure, Axes]:
        """Coordinate the visualisation."""
        x = self.wafer_map.x
        y = self.wafer_map.y

        r = np.sqrt(x**2 + y**2)

        mask_ee = r <= self.accepted_radius

        image = self._plot_wafer_map()
        self._add_colorbar(image)
        self._add_wafer_boundary()
        self._add_edge_exclusion_boundary()

        self.ax.scatter(
            x[mask_ee],
            y[mask_ee],
            c="black",
            s=12
        )

        self.ax.scatter(
            x[~mask_ee],
            y[~mask_ee],
            c="red",
            s=18
        ) 

        self.ax.set_aspect("equal")
        plt.show()
        
        return self.fig, self.ax 

    def _plot_wafer_map(self) -> AxesImage:
        """Display the interpolated resistance map."""
        
        image = self.ax.imshow(
            self.wafer_map.resistance_grid,
            extent=[
                -self.wafer_map.wafer_radius,
                 self.wafer_map.wafer_radius,
                -self.wafer_map.wafer_radius,
                 self.wafer_map.wafer_radius
            ],
            origin="lower",
            cmap="turbo",
        )

        return image

    def _add_colorbar(
        self,
        image: AxesImage
    ) -> None:
        """Add a colorbar associated with the map."""
       
        divider = make_axes_locatable(self.ax)
        cax = divider.append_axes(
            "right",
            size="5%",
            pad=0.05
        )

        cbar = self.fig.colorbar(
            image,
            cax=cax
        )

        cbar.set_label(
            "Rsheet (Ohm/sq)"
        )

    def _add_wafer_boundary(self) -> None:

        wafer = plt.Circle(
            (0, 0),
            self.wafer_map.wafer_radius,
            fill=False,
            color="black",
            linewidth=2
        )

        self.ax.add_patch(wafer)

    @property
    def accepted_radius(self) -> float:
        """Radius of the wafer region after edge exclusion, in mm."""
        return self.wafer_map.wafer_radius - self.edge_exclusion

    def _add_edge_exclusion_boundary(self) -> None:

        ee_circle = plt.Circle(
            (0, 0),
            self.accepted_radius,
            fill=False,
            color="white",
            linestyle="--",
            linewidth=2
        )

        self.ax.add_patch(ee_circle)
    
