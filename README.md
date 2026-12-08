# Napson Wafer Analysis

[![Standard README compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg?style=flat-square)](https://github.com/richardlitt/standard-readme)

A Python toolkit for parsing, organasing, and analysing wafer sheet-resistance measurements exported from Napson probe systems.

The project converts raw CSV measurement files into Python objects that can be used for statistical analysis, wafer mapping, visualisation, and process monitoring.

## Features
* Automatic discovery of measurement files
* CSV parsing using Python's standard csv module
* Extraction of measurement metadata
* Conversion of measurement rows into structured Point objects
* Separation between data loading, parsing, and analysis
* Foundation for wafer-map generation and contour plotting
* Fully type-hinted codebase 

## Project Architecture

At moment, the software is organised using the following approach:
```
CSV File
    │
    ▼
DataLoader
    │
    ▼
CsvReader
    │
    ▼
LineAnalyser
    │
    ├── MeasurementMetadata
    │
    └── Point
```

## DataLoader

Responsible for locating measurement files on disk.

Responsibilities:

* Verify that the measurement directory exists
* Search recursively for CSV files
* Return a list of file paths

## CsvReader

Responsible for reading CSV files.

Responsibilities:

* Open CSV files
* Convert rows into Python lists
* Store raw file contents

The reader does not interpret measurement data.

## LineAnalyser

Responsible for interpreting CSV content.

Responsibilities:

* Separate metadata rows from measurement rows
* Build MeasurementMetadata objects
* Build Point objects

## MeasurementMetadata

Represents wafer information such as:

* Measurement date
* Operator
* Recipe name
* Wafer diameter
* Average sheet resistance
* Uniformity

## Point

Represents a single measurement location on the wafer.

Typical attributes include:

* Point number
* Position (X, Y)
* Angle
* Distance from center
* Voltage
* Current
* Average resistance
* Standard deviation
* Thickness

## Example Usage

Based on the current implementation in main:
```python
from pathlib import Path

from modules.dataloader import DataLoader
from modules.reader import CsvReader
from modules.lineanalyser import LineAnalyser

measurements_path = Path("measurements")

loader = DataLoader(measurements_path)

files = loader.discover_files()

for file in files:

    reader = CsvReader(file)

    analyser = LineAnalyser(reader.content)

    metadata, points = analyser._parse()

    print(metadata.res_ave)
    print(points[0].x)
    print(points[0].y)
    print(points[0].ave)
```

## Folder Structure

```
project/
│
├── measurements/
│   ├── wafer_01.csv
│   ├── wafer_02.csv
│   └── ...
│
├── modules/
│   ├── classes.py
│   ├── dataloader.py
│   ├── lineanalyser.py
│   └── reader.py
│
├── results/
│
└── main.py
```

## Current Status

Implemented:

* CSV discovery
* CSV reading
* Metadata extraction
* Point generation
* Object-oriented data model

Planned:

* Validation of measurement file structure
* Mandatory metadata verification
* Point consistency checking
* Duplicate point detection
* Statistical consistency checks
* Automatic wafer map generation
* Thickness and sheet resistance contour maps

## Design Philosophy 

The project follows a simple separation of concerns:

| Component | Responsibility |
| :--- | :--- |
| DataLoader | Find data files |
| CsvReader | Read files |
| LineAnalyser |	Parse content |
| MeasurementMetadata |Store metadata |
| Point | Store measurement data |

Each class performs one specific task and avoids mixing data loading, parsing, analysis, and visualisation.
