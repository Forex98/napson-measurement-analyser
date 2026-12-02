from point import Point

class CsvReader:
    
    _HEADER_MARKER: str = '\"PointNo\"'
    _POINT_MARKER: str = '\"POINT\"'

    def __init__(self, filename: str):

        self.filename = filename
        self.metadata: dict = {}
        self.points: list[Point] = []
        self.keys: list[str] | None = None       
        self._parse()

    @staticmethod
    def rm_char(string: str) -> str:

        need2rm = '\"\n'

        return string.translate(str.maketrans('','',need2rm))

    @staticmethod
    def dictionary_keys(header: str) -> list[str]:

        return header.split(',')

    @staticmethod
    def float_converter(value: str) -> float | str:

        if value is None:

            return None

        try:
            return float(value)

        except ValueError:
            return value

    def clean_up_values(self, values: list[str]) -> list[str | float]:

        for i, value in enumerate(values):

            value = self.rm_char(value)
            value = self.float_converter(value.strip())
            values[i] = value

        return values

    def process_metadata_line(self, line: str) -> None:

            key, value = line.split(',')
            key = self.rm_char(key)
            value = self.rm_char(value)
            value = self.float_converter(value)
            self.metadata[key] = value

    def process_point_line(self, line: str) -> None:

        values: list[str] = line.split(',')
        values = self.clean_up_values(values)
        dictionary: dict[str, float | str | None] = dict(zip(self.keys, values))
        point = Point(dictionary)
        self.points.append(point)

    def _parse(self) -> None:

        with open(self.filename, 'r') as f:

            line = f.readline()

            while self._HEADER_MARKER not in line:

                self.process_metadata_line(line)
                line = f.readline()
            
            line = self.rm_char(line)
            self.keys = self.dictionary_keys(line)
            line = f.readline()

            while self._POINT_MARKER in line:

                self.process_point_line(line)
                line = f.readline()




