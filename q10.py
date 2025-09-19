
class Matrix:
    def __init__(self, columns, rows):
        if columns <= 0 or rows <= 0:
            raise ValueError("The number of rows and columns is positive")
        
        self.columns = columns
        self.rows = rows
        self.data = [[0 for _ in range(columns)] for _ in range(rows)]

    def __getitem__(self, key):
        c, r = key
        if not (0 <= c < self.columns) or not (0 <= r < self.rows):
            raise IndexError("out of range")
        return self.data[r][c]

    def __setitem__(self, key, value):
        c, r = key
        if not (0 <= c < self.columns) or not (0 <= r < self.rows):
            raise IndexError("out of range")
        self.data[r][c] = value

    def __str__(self):
        return "\n".join(str(row) for row in self.data)


m = Matrix(3, 2)  
m[0, 0] = 5
m[2, 1] = 10
print(m)