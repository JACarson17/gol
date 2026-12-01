import pygame, random

class Grid:
    def __init__(self, width: int, height:int, cell_size:int):
        self.rows = height // cell_size
        self.columns = width // cell_size
        self.cell_size = cell_size
        self.cells = [[0 for _ in range(self.columns)] for _ in range(self.rows)]

    def draw(self, window):
        for row in range(self.rows):
            for col in range(self.columns):
                color = (0, 255, 0) if self.cells[row][col] else (55, 55, 55)
                pygame.draw.rect(window, color, (col * self.cell_size, row * self.cell_size, self.cell_size -1, self.cell_size -1))

    def get_cell(self, row:int, column:int):
        return self.cells[row][column]

    def assign_cell(self, row:int, column:int, value:int):
        self.cells[row][column] = value

    def fill_random(self):
        for row in range(self.rows):
            for col in range(self.columns):
                self.assign_cell(row, col, random.choice([1, 0, 0, 0]))

    def clear_grid(self):
        for row in range(self.rows):
            for col in range(self.columns):
                self.assign_cell(row, col, 0)