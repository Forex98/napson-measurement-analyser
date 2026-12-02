from reader import CsvReader

filename = '/mnt/c/Users/alessandro.forese/Documents/rta-19-11-26/slot-21-19-11-26.csv'

reader = CsvReader(filename)

print(reader.points[1])


class Analysis:

    def __init__(self, points: list[dict]):

        self.points = points
        	
        self.x_list: None | list[float] = None
        self.y_list: None | list[float] = None
        self.res_avg_list: None | list[float] = None

    def get_data(self) -> tuple:

        for point in self.points:

            x = point['X']
        
        
            print(x)

data = Analysis(reader.points)
data.get_data()
