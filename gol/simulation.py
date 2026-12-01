from grid import Grid

class Simulation:
    def __init__(self, width:int, height:int, cell_size:int):
        self.grid = Grid(width, height, cell_size)
        self.temp_grid = Grid(width, height, cell_size)
        self.rows = height // cell_size
        self.columns = width // cell_size
        self.grid.fill_random()

    def draw(self, window):
        self.grid.draw(window)

    def count_live_neighbors(self, grid, row, column):
        live_neighbors = 0

        neighbor_offsets = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for row_offset, col_offset in neighbor_offsets:
            search_row = row + row_offset
            search_col = column + col_offset
            if search_row < 0 or search_col < 0:
                continue
            elif search_row >= self.grid.rows or search_col >= self.grid.columns:
                continue

            if self.grid.get_cell(search_row, search_col) == 1:
                live_neighbors += 1

        return live_neighbors

    def update(self):
        for row in range(self.rows):
            for col in range(self.columns):
                live_neighbors = self.count_live_neighbors(self.grid, row, col)
                cell_value = self.grid.get_cell(row, col)

                if cell_value == 1:
                    if live_neighbors > 3 or live_neighbors < 2:
                        self.temp_grid.assign_cell(row, col, 0)
                    else:
                        self.temp_grid.assign_cell(row, col, 1)
                else:
                    if live_neighbors == 3:
                        self.temp_grid.assign_cell(row, col, 1)
                    else:
                        self.temp_grid.assign_cell(row, col, 0)

        for row in range(self.rows):
            for col in range(self.columns):
                self.grid.assign_cell(row, col, self.temp_grid.get_cell(row, col))

    def fill_random(self):
        self.grid.fill_random()

    def flip_cell(self, row:int, col:int):
        if self.grid.get_cell(row, col) == 1:
            self.grid.assign_cell(row, col, 0)
        else:
            self.grid.assign_cell(row, col, 1)

    def clear_grid(self):
        self.grid.clear_grid()