import numpy as np
from modules.wafermap import WaferMap
from modules.configreader import ConfigReader
import matplotlib.pyplot as plt
from matplotlib.image import AxesImage
from mpl_toolkits.axes_grid1 import make_axes_locatable



class WaferMapPlotter:

    def __init__(self, wafer_map: 'WaferMap', config: 'ConfigReader') -> None:
        
        self.config = config
        self.wafer_map = wafer_map
        figuresize: tuple = self.config.get('FIGSIZE', (8,8))
        self.fig, self.ax = plt.subplots(figsize=figuresize)
        self.edge_exclusion: int = self.config.get('EDGE_EXCLUSION', 13)
        self.fontsize: int = self.config.get('FONTSIZE')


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
        self._add_table_data(mask_ee)
        
        self.fig.subplots_adjust(bottom=0.25)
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

        self.ax.set_xlabel('X [mm]')
        self.ax.set_ylabel('Y [mm]')

        self.ax.set_aspect("equal")
        
        return self.fig, self.ax 

    def _plot_wafer_map(self) -> AxesImage:
        """Display the interpolated resistance map."""

        cmap: str = self.config.get('COLOR_MAP')
        vmin = np.nanmin(self.wafer_map.resistance_grid)
        vmax = np.nanmax(self.wafer_map.resistance_grid)
        image = self.ax.imshow(
            self.wafer_map.resistance_grid,
            extent=[
                -self.wafer_map.wafer_radius,
                 self.wafer_map.wafer_radius,
                -self.wafer_map.wafer_radius,
                 self.wafer_map.wafer_radius
            ],
            origin="lower",
            cmap=cmap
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
    
    def _add_table_data(self, mask) -> None:
        
        sheet_resistance_ee = self.wafer_map.sheet_resistance[mask]
        table_data = [
                [
                    len(self.wafer_map.sheet_resistance),
                    f'{np.mean(self.wafer_map.sheet_resistance):.2f}',
                    f'{np.std(self.wafer_map.sheet_resistance)/np.mean(self.wafer_map.sheet_resistance)*100:.2f}',
                    ],
                [
                    len(sheet_resistance_ee),
                    f'{np.mean(sheet_resistance_ee):.2f}',
                    f'{np.std(sheet_resistance_ee)/np.mean(sheet_resistance_ee) * 100:.2f}',
                    ]
                ]

        table = self.ax.table(
            cellText=table_data,
            rowLabels=[
                "Full",
                f"EE {self.edge_exclusion}"
            ],
            colLabels=[
                "N",
                "Mean",
                "Non Unif (%)"
            ],
            cellLoc="center",
            bbox=[
                0.0,
                -0.28,
                1.0,
                0.16
            ]
            
            )

        table.auto_set_font_size(False)
        table.set_fontsize(self.fontsize)
