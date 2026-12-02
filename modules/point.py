
class Point:

    def __init__(self, point: dict[str, float | str | None]):
        
        self.point = point
        self.point_no: float = point['PointNo']
        self.angle: float = point['Angle']
        self.distance: float = point['Distance']
        self.comment: str = point['Comment']
        self.x: float = point['X']
        self.y: float = point['Y']
        self.curr: str = point['Curr']
        self.volt: str = point['Volt']
        self.pos: float = point['Pos']
        self.neg: float = point['Neg']
        self.ave: float = point['Ave']
        self.dev: float = point['Dev']
        self.res_judgment: str = point['Res Judgment']
        self.thick_judgement: str = point['Thick Judgment']
      
