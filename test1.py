import pygame
pygame.init()

#colors
white = (255,255,255)
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)
black = (0,0,0)

# Creating window
gameWindow = pygame.display.set_mode((600, 400))
pygame.display.set_caption("My First Game - Blank")

# Game specific variables
exit_game = False
game_over = False
snake_x = 45
snake_y = 55
snake_size = 20
fps = 30
velocity_x = 4
velocity_y = 4


clock = pygame.time.Clock()

# Creating a game loop
while not exit_game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                velocity_x = 10
                velocity_y = 0

            if event.key == pygame.K_LEFT:
                velocity_x = - 10
                velocity_y = 0

            if event.key == pygame.K_UP:
                velocity_y = - 10
                velocity_x = 0

            if event.key == pygame.K_DOWN:
                velocity_y = 10
                velocity_x = 0

    snake_x = snake_x + velocity_x
    snake_y = snake_y + velocity_y

    gameWindow.fill(white)
    pygame.draw.rect(gameWindow,black,[snake_x, snake_y, snake_size,snake_size])
    pygame.display.update()
    clock.tick(fps)
pygame.quit()
quit()
