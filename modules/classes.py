class MeasurementMetadata:

    """
    @brief Stores metadata extracted from a Napson measurement file.

    This class provides convenient access to the metadata
    section contained in the measurement report.
    """

    def __init__(self, metadata_dict: dict[str, str | float | None]):
        
        """
        @brief Build the metadata object.

        @param metadata_dict Dictionary containing the
        measurement metadata extracted from the file.
        """

        self.metadata_dict = metadata_dict
        self.start_date_time = self.metadata_dict.get('START_DATE_TIME', '')
        self.operator = self.metadata_dict.get('Operateur', '')
        self.test_type = self.metadata_dict.get('Type', '')
        self.recipe_name = self.metadata_dict.get('PATTERN_NAME', '')
        self.diameter = self.metadata_dict.get('DIAMETER')
        self.res_min = self.metadata_dict.get('RES_MIN')
        self.res_max = self.metadata_dict.get('RES_MAX')
        self.res_ave = self.metadata_dict.get('RES_AVE')
        self.res_uniformity = self.metadata_dict.get('RES_UNIFORMITY')

class Point:

    """
    @brief Represents a single measurement point.

    Stores the position and measured electrical
    properties for one wafer location.
    """

    def __init__(self, point: dict[str, float | str | None]):

        """
        @brief Create a measurement point.

        @param point Dictionary containing the point data.
        """

        self.point = point
        self.point_no: float = self.point.get('PointNo')
        self.angle: float = self.point.get('Angle')
        self.distance: float = self.point.get('Distance')
        self.comment: str = self.point.get('Comment')
        self.x: float = self.point.get('X')
        self.y: float = self.point.get('Y')
        self.curr: str = self.point.get('Curr')
        self.volt: str = self.point.get('Volt')
        self.pos: float = self.point.get('Pos')
        self.neg: float = self.point.get('Neg')
        self.ave: float = self.point.get('Ave')
        self.dev: float = self.point.get('Dev')
        self.res_judgment: str = self.point.get('Res Judgment')
        self.thick_judgement: str = self.point.get('Thick Judgment')

