from pathlib import Path
from modules.dataloader import DataLoader
from modules.reader import CsvReader
from modules.lineanalyser import LineAnalyser
from modules.wafermap import WaferMap
from modules.plotmap import WaferMapPlotter 

def main() -> int:
    

    base_path = Path('.')
    bad_names = ['__pycache__', '.git', 'results', 'latex', 'html', 'modules']
    #excluded_folders: list = config.get('EXCLUDED_FOLDERS', [])
    measurements_folder: str = 'measurements'
    measurements_path = base_path / measurements_folder
    measurements_path.mkdir(parents=True, exist_ok=True)

    print('\nLoading directory...')
    
    data = DataLoader(measurements_path)
    files = data.discover_files()
    
    for file in files:

        csv = CsvReader(file)
        print(csv)
        analyser = LineAnalyser(csv.content)
        metadata, points = analyser._parse()
        wafermap = WaferMap(metadata, points)
        plotter = WaferMapPlotter(wafermap)
        fig, ax = plotter.plot()

    return 0


if __name__ == "__main__":
    
    main()
