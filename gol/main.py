import pygame
from simulation import Simulation

pygame.init()
GREY = (29, 29, 29)
WINDOW_WIDTH = 1500
WINDOW_HEIGHT = 1000
CELL_SIZE = 20
FPS = 12

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Game of Life")

clock = pygame.time.Clock()

simulation = Simulation(WINDOW_WIDTH, WINDOW_HEIGHT,  CELL_SIZE)
run_sim = True
generations = 0


while True:

    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                simulation.fill_random()
                generations = 0
            elif event.key == pygame.K_TAB:
                run_sim = False if run_sim else True
            elif event.key == pygame.K_BACKSPACE:
                simulation.clear_grid()
                generations = 0
            elif event.key == pygame.K_SPACE:
                simulation.update()
                generations += 1
            elif event.key == pygame.K_g:
                print(generations)

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            mouse_pos_col, mouse_pos_row = mouse_pos[0] // CELL_SIZE, mouse_pos[1] // CELL_SIZE
            simulation.flip_cell(mouse_pos_row, mouse_pos_col)

    # Updating State
    if run_sim:
        simulation.update()
        generations += 1

    # Drawing
    window.fill(GREY)
    simulation.draw(window)

    pygame.display.update()
    clock.tick(FPS)