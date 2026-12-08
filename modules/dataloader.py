from pathlib import Path

class DataLoader:

    def __init__(self, folderpath: Path):

        self.folderpath = folderpath
        self.file_extension: str = '.csv'

    def discover_files(self) -> list[Path]:

        if not self.folderpath.exists():

            raise FileNotFoundError(f'Error: No folder named {self.folderpath}.')

        files = sorted(list(self.folderpath.rglob(f'*{self.file_extension}')))

        if not files:

            raise FileNotFoundError(f'Error: No files in {self.folderpath.absolute()}.')

        return files
