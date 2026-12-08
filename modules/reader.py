import csv

class CsvReader:
    """
    @brief Reads a CSV measurement file.

    This class is responsible only for loading the CSV file
    into memory. No interpretation of the measurement data
    is performed here.

    The file contents are stored as a list of rows where each
    row is represented as a list of values.

    @note Parsing of metadata and measurement points is delegated
    to the LineAnalyser class.
    """
    def __init__(self, filename: str) -> None:
        """
        @brief Creates a CSV reader and loads the file.
        @param filename Path to the CSV file to read.
        """
        self.filename = filename
        self.content: list[list[str]] = []
        self._read()

    def __str__(self) -> str:

        """
        @brief Returns a readable representation of the file.

        @return String representation of the loaded CSV content.
        """
        return '\n'.join(['\n'.join(row) for row in self.content])

    def contains_word(self, word: str) -> bool:
        """
        @brief Checks whether a word appears in the CSV content.

        @param word Word to search for.
        @return True if the word is present, otherwise False.
        """
        return any(word in row for row in self.content)

    def _read(self) -> None:
        """
        @brief Reads the CSV file into memory.

        The file is parsed using Python's csv module and stored
        in self.content as a list of rows.
        """
        with open(self.filename, mode='r', encoding='utf-8', newline='') as csvfile:
            reader = csv.reader(csvfile, delimiter=',', quoting=csv.QUOTE_NONNUMERIC)
            self.content = list(reader)
