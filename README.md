# Napson Wafer Analysis

[Standard README](https://github.com/RichardLitt/standard-readme) inspired

A Python toolkit for reading, organising, and visualising wafer sheet-resistance measurements exported from Napson probe systems.

The project converts CSV measurement files into structured Python objects and generates interpolated wafer maps. It is being developed as a modular foundation for wafer characterisation and process analysis.

## Install

Clone the repository:

```bash
git clone git@github.com:Forex98/napson-measurement-analyser.git
cd napson-measurement-analyser
```

This project requires Python 3.8+ and standard scientific libraries.

Install all dependencies via pip:

```bash
pip install numpy matplotlib scipy
```

## Features

- Discover CSV measurement files on disk.
- Read CSV content using Python's standard `csv` module.
- Extract measurement metadata and individual measurement points.
- Represent measurements with `MeasurementMetadata` and `Point` objects.
- Interpolate sheet resistance on a two-dimensional grid using SciPy's `griddata` (cubic interpolation).
- Mask the interpolated grid outside the circular wafer boundary.
- Display sheet-resistance maps with Matplotlib, including a colour bar, wafer boundary, edge-exclusion boundary, and measured-point markers.
- Keep file discovery, reading, interpretation, interpolation, and plotting separate.

> **Development status:** This is an evolving scientific tool. Input-data validation is not yet implemented, and interpolated maps should not be treated as additional experimental measurements.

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
| `DataLoader` | Find measurement CSV files and return their paths. |
| `CsvReader` | Read CSV files into rows without interpreting measurement meaning. |
| `LineAnalyser` | Separate metadata and measurement rows, then construct domain objects. |
| `MeasurementMetadata` | Store wafer-level information such as diameter, recipe, and resistance statistics supplied by the file. |
| `Point` | Represent one measurement location, including coordinates and measured quantities. |
| `WaferMap` | Extract numerical data, construct an interpolation grid, and apply the wafer mask. |
| `WaferMapPlotter` | Render the interpolated map, colour bar, wafer outline, edge-exclusion outline, and measurement points. |

## Wafer-map generation

`WaferMap` uses the measurement coordinates (`X`, `Y`) and average sheet resistance (`Ave`) from the Napson CSV data.

1. Create a regular grid spanning the wafer diameter (currently `300 × 300` positions).
2. Estimate sheet resistance on the grid with `scipy.interpolate.griddata(..., method="cubic")`.
3. Mask grid positions outside the wafer radius.
4. Pass the prepared grid to `WaferMapPlotter` for display.

`WaferMapPlotter` displays the interpolated resistance with `imshow()` and adds:

- A colour bar labelled in Ω/sq.
- The physical wafer boundary.
- A dashed edge-exclusion boundary.
- Black markers for measurement points inside the accepted region and red markers for excluded points.

The current edge-exclusion default is **12 mm**. It controls which measured points are marked as included or excluded; it does **not** remove edge measurements from the interpolation.

**Scientific note:** Cubic interpolation can introduce artificial extrema, and regions outside the convex hull of the measured positions may remain undefined. The map is a visual estimate between measured locations, not a denser set of physical measurements.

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

### Implemented

- [x] CSV file discovery and reading
- [x] Metadata and point extraction
- [x] Object-oriented measurement representation
- [x] Sheet-resistance grid generation and cubic interpolation
- [x] Circular wafer masking
- [x] Basic wafer-map plotting and colour bar
- [x] Wafer and edge-exclusion outlines
- [x] Included/excluded measurement-point markers

### Planned

- [ ] Validate CSV structure, required columns, and mandatory metadata
- [ ] Validate numeric values, missing data, and wafer geometry
- [ ] Detect duplicate or inconsistent measurement points
- [ ] Add automated tests and clearer error reporting
- [ ] Make interpolation method, grid size, and plotting options configurable
- [ ] Compare interpolation methods and handle undefined regions explicitly
- [ ] Support consistent colour scales across multiple wafer maps
- [ ] Implement verified wafer-uniformity and statistical calculations
- [ ] Extend visualisation to thickness and other measured quantities
- [ ] Export figures and analysis results

## Design philosophy

Each component has one primary responsibility. Reading and interpreting CSV files are kept separate from numerical interpolation and plotting. This allows the measurement format, interpolation approach, and visual presentation to evolve independently.

## Authors

**Alessandro Forese** and **Sebastién Perrin**
