from pathlib import Path
from modules.dataloader import DataLoader
from modules.reader import CsvReader
from modules.lineanalyser import LineAnalyser
from modules.wafermap import WaferMap
from modules.plotmap import WaferMapPlotter 
from modules.configreader import ConfigReader
import matplotlib.pyplot as plt

def main() -> int:
    

    config = ConfigReader('config.txt')

    base_path = Path('.')
    bad_names = ['__pycache__', '.git', 'results', 'latex', 'html', 'modules']
    measurements_folder: str = config.get('MEASUREMENTS_FOLDER')
    measurements_path = base_path / measurements_folder
    measurements_path.mkdir(parents=True, exist_ok=True)
    results_folder: str = config.get('RESULTS_FOLDER')
    results_path = base_path / results_folder
    results_path.mkdir(parents=True, exist_ok=True)

    print('\nLoading directory...')
    
    data = DataLoader(measurements_path)
    files = data.discover_files()

    
    for file in files:

        csv = CsvReader(file)
        print(csv)
        analyser = LineAnalyser(csv.content)
        metadata, points = analyser._parse()
        wafermap = WaferMap(metadata, points)
        plotter = WaferMapPlotter(wafermap, config)
        fig, ax = plotter.plot()
        figname = results_path / file.stem
        fig.savefig(figname, format='pdf')

    return 0


if __name__ == "__main__":
    
    main()
