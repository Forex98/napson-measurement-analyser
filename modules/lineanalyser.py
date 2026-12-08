from modules.classes import MeasurementMetadata, Point

class LineAnalyser:
    """
    @brief Converts raw CSV rows into domain objects.

    This class analyses the content produced by CsvReader and
    separates measurement metadata from measurement points.

    The result is a MeasurementMetadata object together with
    a collection of Point objects.
    """
    def __init__(self, content):
        """
        @brief Creates a line analyser.

        @param content Raw CSV content produced by CsvReader.
        """
        self.content = content
        self._parse()

    def _parse(self) -> list[MeasurementMetadata, list[Point]]:
        """
        @brief Parses the CSV content.

        Separates metadata rows from matrix rows and converts
        them into domain objects.

        @return Tuple containing metadata and measurement points.
        """
        metadata_rows = []
        matrix_rows = []
        is_matrix = False

        for i, row in enumerate(self.content):

            if not row:  # Skip empty lines
                continue
            
            n = len(row)

            # Detect where the matrix starts
            if n > 2:
                is_matrix = True
            
            if not is_matrix:
                
                metadata_rows.append(row)
            
            elif is_matrix:

                matrix_rows.append(row)

        metadata = self._build_metadata(metadata_rows)
        points = self._build_points(matrix_rows)
        
        return [metadata, points]

    def _build_metadata(self, rows: list[list[str | float]]) -> MeasurementMetadata:
        """
        @brief Builds a metadata object from raw rows.
        
        @param rows Metadata rows extracted from the CSV file.
        @return MeasurementMetadata instance.
        """
        raw_dict = {row[0]: row[1] for row in rows if len(row) == 2}

        return MeasurementMetadata(raw_dict)

    def _build_points(self, rows: list[list[str | float]]) -> list[Point]:
        """
        @brief Builds Point objects from measurement rows.
        The first row is assumed to contain column names.
        Remaining rows are converted to Point instances.

        @param rows Matrix section of the CSV file.
        @return List of Point objects.
        """

        if not rows:
            return []

        headers = [h.strip() for h in rows[0]]
        data_rows = rows[1:]

        points = []
        for row in data_rows:
            row_dict = dict(zip(headers, row))
            points.append(Point(row_dict))

        return points
