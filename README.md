# Napson Wafer Analysis

[Standard README](https://github.com/RichardLitt/standard-readme) inspired

A Python toolkit for reading, organising, and visualising wafer sheet-resistance measurements exported from Napson probe systems.

The project converts CSV measurement files into structured Python objects and generates interpolated wafer maps. It is being developed as a modular foundation for wafer characterisation and process analysis.

## Installation and usage

Clone the repository:

```bash
git clone git@github.com:Forex98/napson-measurement-analyser.git
cd napson-measurement-analyser
```

### Requirements

Python with **NumPy**, **SciPy**, and **Matplotlib** is required for the mapping workflow.

Install all dependencies via pip:

```bash
pip install numpy matplotlib scipy
```

Consult the repository for any additional dependencies and supported Python versions.

### Run

1. Place Napson CSV files in the `measurements/` directory (or the directory configured by `MEASUREMENTS_FOLDER`).
2. Review `config.txt`.
3. From the project root, run:

```bash
python main.py
```

`main.py` creates the measurement and results directories if needed, discovers CSV files, processes each measurement, and saves each generated figure as a PDF in `results/` (or the configured `RESULTS_FOLDER`). Output names are based on the source CSV file stems.

The current main script saves PDFs unconditionally; `SAVE_PLOTS` is not yet used as an on/off switch.

## Features

- Discover and read Napson CSV measurement files.
- Extract wafer metadata and individual measurement points.
- Generate interpolated sheet-resistance maps using SciPy.
- Show wafer boundaries, measurement positions, and an edge-exclusion boundary.
- Distinguish included and excluded measurement points with different marker colors.
- Display a colorbar and a table summarizing measurement statistics.
- Configure plotting options and input/output directories through `config.txt`.
- Export a PDF map for each discovered CSV file.

> **Status:** Work in progress. Input-data validation is not yet implemented. Some configuration keys are defined but not yet connected to the processing code.

## Architecture

The processing pipeline is organised into distinct components:

```text
Napson CSV files
       |
       v
  DataLoader        Discover file paths
       |
       v
  CsvReader         Read raw CSV rows
       |
       v
  LineAnalyser      Interpret the measurement format
       |
       +----> MeasurementMetadata
       |
       +----> list[Point]
                    |
                    v
                 WaferMap          Generate interpolated grid
                    |
                    v
              WaferMapPlotter      Render the wafer map
```

### Components

| Component | Responsibility |
| --- | --- |
| `ConfigReader` | Read and convert configuration key-value pairs. |
| `DataLoader` | Find measurement CSV files and return their paths. |
| `CsvReader` | Read CSV files into rows without interpreting measurement meaning. |
| `LineAnalyser` | Separate metadata and measurement rows, then construct domain objects. |
| `MeasurementMetadata` | Store wafer-level information such as diameter, recipe, and resistance statistics supplied by the file. |
| `Point` | Represent one measurement location, including coordinates and measured quantities. |
| `WaferMap` | Extract numerical data, construct an interpolation grid, and apply the wafer mask. |
| `WaferMapPlotter` | Render the interpolated map, colour bar, wafer outline, edge-exclusion outline, and measurement points. |

## Configuration

`ConfigReader` reads a text file containing `KEY = VALUE` entries. It ignores comments and blank lines, normalizes keys to uppercase, and converts common value types, including numbers, booleans, quoted strings, lists, and tuples.

Current example:

```ini
# Wafer map
EDGE_EXCLUSION = 13
GRID_SIZE = 300
METHOD = 'cubic'
COLOR_MAP = 'jet'

# Plot style
FIGSIZE = (10, 8)
FONTSIZE = 14
LINE_WIDTH = 1
LINE_STYLE_1 = '-'
LINE_STYLE_2 = '--'
MARKER = '.'
MARKER_2 = '*'
GRID_TRANSPARENCY = 0.7

# Options
VERBOSE = True
SAVE_PLOTS = True
PLOT_RATIO = True
PLOT_DERIVATIVE = False
METHOD_COMPARISON = True
EXCLUDED_FOLDERS = [plots, docs, latex, html, images]
MEASUREMENTS_FOLDER = 'measurements'
RESULTS_FOLDER = 'results'
```

### Configuration currently used

| Key | Effect |
| --- | --- |
| `MEASUREMENTS_FOLDER` | Input directory selected by `main.py`. |
| `RESULTS_FOLDER` | PDF output directory selected by `main.py`. |
| `FIGSIZE` | Matplotlib figure size. |
| `EDGE_EXCLUSION` | Width of the excluded wafer-edge region, in mm. |
| `FONTSIZE` | Statistics-table font size. |
| `COLOR_MAP` | Matplotlib colormap for the interpolated resistance. |

**Not yet connected:** `WaferMap` currently hard-codes `grid_size = 300` and `method="cubic"`, rather than reading `GRID_SIZE` and `METHOD`. Several other style and boolean settings have not implemented yet by the reviewed modules.


## Wafer-map generation

`WaferMap` extracts the measured `X`, `Y`, and `Ave` values from `Point` objects. It then:

1. Creates a 300 × 300 Cartesian grid spanning the wafer diameter.
2. Interpolates sheet resistance using `scipy.interpolate.griddata(..., method="cubic")`.
3. Masks grid locations outside the circular wafer boundary with `NaN`.

`WaferMapPlotter` displays the resulting grid with Matplotlib's `imshow()`, overlays the measured positions, draws the physical wafer boundary and the edge-exclusion boundary, and adds an individual colorbar labeled `Rsheet (Ohm/sq)`.

### Edge exclusion and statistics

The accepted radius is calculated as:

`accepted_radius = wafer_radius - edge_exclusion`

Points within this radius are shown in black; points outside it are shown in red. All measurement points still contribute to interpolation: edge exclusion affects the displayed point categories and statistics, not the interpolation input.

The statistics table contains two rows:

- **Full:** all measured points.
- **EE:** only points within the accepted radius.

For each row it reports:

- `N`: number of measurement points.
- `Mean`: mean measured sheet resistance.
- `Non Unif (%)`: `100 × standard deviation / mean`.

The last quantity is the **coefficient of variation**, calculated using NumPy's default population standard deviation (`ddof=0`). Its equivalence to the Napson instrument's reported nonuniformity has not yet been verified.


## Example usage

The following illustrates the intended workflow using the current classes:

```python
from pathlib import Path
import matplotlib.pyplot as plt

from modules.dataloader import DataLoader
from modules.reader import CsvReader
from modules.lineanalyser import LineAnalyser
from modules.wafermap import WaferMap
from modules.plotmap import WaferMapPlotter

loader = DataLoader(Path("measurements"))

for file in loader.discover_files():
    reader = CsvReader(file)
    analyser = LineAnalyser(reader.content)

    wafer_map = WaferMap(analyser.metadata, analyser.points)
    plotter = WaferMapPlotter(wafer_map, edge_exclusion=15.0)
    plotter.plot()

plt.show()
```

> Adjust module import paths to match the repository layout. This example assumes `LineAnalyser` exposes `metadata` and `points` after construction.

![By this software](images/wafer_map_software.png)

**Fig. 1** Wafer map generated by this software.

![By the napson](images/wafer_map_napson.png)

**Fig. 2** Wafer map generated by the napson software.

## Project structure

```text
project/
├── measurements/           # Napson CSV input files
├── modules/
│   ├── classes.py          # MeasurementMetadata and Point
│   ├── dataloader.py       # File discovery
│   ├── reader.py           # Raw CSV reading
│   ├── lineanalyser.py     # Measurement parsing
│   ├── wafermap.py         # Grid generation and interpolation
│   └── plotmap.py          # Wafer-map visualisation
├── results/                # Optional output directory
├── main.py
└── README.md
```

## Current status and roadmap

## Scientific limitations

- Cubic interpolation may introduce extrema not present in the measurements.
- `griddata` can leave undefined regions outside the convex hull of measured points.
- Color limits currently follow the interpolated image values automatically; the code calculates `nanmin` and `nanmax` but does not pass them to `imshow()`.
- Invalid or missing measurements are not yet systematically checked before interpolation or statistical calculations.
- Statistics for an empty accepted region can produce undefined values.
- Each map currently uses its own color scale, so side-by-side comparisons require care.

## Roadmap

- [ ] Validate CSV structure, metadata, coordinates, and resistance values.
- [ ] Check edge-exclusion ranges and empty selections.
- [ ] Connect `GRID_SIZE`, `METHOD`, and remaining configuration options.
- [ ] Make `SAVE_PLOTS` control PDF export.
- [ ] Compare linear and cubic interpolation with reference Napson maps.
- [ ] Support shared color normalisation across multiple wafers.
- [ ] Verify the nonuniformity definition against instrument reports.
- [ ] Add automated tests and representative sample data.
- [ ] Improve figure and table layout for publication-quality output.

## Authors

**Alessandro Forese** and **Sébastien Perrin**
